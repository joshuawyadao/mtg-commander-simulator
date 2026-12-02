"""Measure agreement between two independent runs of the same Commander lineup."""

import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

from .batch_report import _markdown as _md
from .compare_reports import _source
from .comparison_data import COMPLETED, build_comparison
from .game_telemetry import EARLY_TURN_LIMIT
from .meren_recursion import MEREN


def _recursion(game, seat):
    records = game.get("meren_recursion")
    if records is None:
        return None
    if not isinstance(records, list):
        raise ValueError("Meren recursion must be a list or null")
    selected = [record for record in records if isinstance(record, dict) and record.get("seat") == seat]
    if len(selected) > 1:
        raise ValueError("Duplicate Meren recursion record for goal seat")
    if not selected:
        return None
    events = selected[0].get("events")
    if not isinstance(events, list):
        raise ValueError("Meren recursion events must be a list")
    if any(not isinstance(event, dict) or type(event.get("turn")) is not int
           or event["turn"] <= 0 or "destination" not in event
           or event["destination"] not in ("battlefield", None)
           for event in events):
        raise ValueError("Invalid Meren recursion event")
    return {
        "first_target_turn": min((event["turn"] for event in events), default=None),
        "confirmed_returns": sum(event["destination"] == "battlefield" for event in events),
    }


def _agreement(values):
    eligible = [(a, b) for a, b in values if a is not None and b is not None]
    return {"agree": sum(a == b for a, b in eligible), "eligible": len(eligible)}


def build_repeatability(batch_a, batch_b):
    comparison = build_comparison(batch_a, batch_b)
    seat = comparison["goal_seat"]
    for field in ("name", "sha256"):
        if comparison["decks"]["a"][seat][field] != comparison["decks"]["b"][seat][field]:
            raise ValueError(f"Goal deck {field} differs between A/A runs")
    if comparison["runs"]["a"]["source_commit"] is None:
        raise ValueError("A/A runs require a recorded source commit")

    games_by_seed = [{game["seed"]: game for game in batch["games"]} for batch in (batch_a, batch_b)]
    rows = []
    for pair in comparison["pairs"]:
        sides = [pair["a"], pair["b"]]
        completed = all(side["outcome"] in COMPLETED for side in sides)
        recursion = []
        for games, side in zip(games_by_seed, sides):
            game = games.get(pair["seed"])
            recursion.append(_recursion(game, seat) if game is not None
                             and side["outcome"] in COMPLETED else None)
        rows.append({
            **pair,
            "completed": completed,
            "winner_agrees": (sides[0]["winner"] == sides[1]["winner"]
                              and sides[0]["outcome"] == sides[1]["outcome"]) if completed else None,
            "recursion": recursion,
        })

    completed_rows = [row for row in rows if row["completed"]]
    telemetry = [(row["a"]["telemetry"], row["b"]["telemetry"]) for row in completed_rows
                 if row["a"]["telemetry"] is not None and row["b"]["telemetry"] is not None]
    cast_turns = [(a["first_commander_cast_turn"], b["first_commander_cast_turn"]) for a, b in telemetry]
    metrics = {
        "pod winner or draw": {"agree": sum(row["winner_agrees"] for row in completed_rows),
                               "eligible": len(completed_rows)},
        "commander cast occurrence": _agreement((a is not None, b is not None) for a, b in cast_turns),
        "first commander cast turn": _agreement(cast_turns),
        "early land plays": _agreement((a["early_land_plays"], b["early_land_plays"]) for a, b in telemetry
                                       if a["early_turns_observed"] == b["early_turns_observed"] == EARLY_TURN_LIMIT),
        "combat damage taken": _agreement((a["combat_damage_taken"], b["combat_damage_taken"]) for a, b in telemetry),
    }
    if comparison["decks"]["a"][seat]["commander"] == MEREN:
        recursion_pairs = [row["recursion"] for row in completed_rows if None not in row["recursion"]]
        for field, label in (("first_target_turn", "first Meren target turn"),
                             ("confirmed_returns", "confirmed Meren battlefield returns")):
            metrics[label] = _agreement((a[field], b[field]) for a, b in recursion_pairs)
    return {"comparison": comparison, "rows": rows, "metrics": metrics}


def _value(value):
    return "Unavailable" if value is None else str(value)


def _result(side):
    outcome = side["outcome"]
    if outcome == "loss" or outcome == "win":
        return f"{outcome} · {_md(side['winner'])}"
    return f"{outcome} · {_md(side.get('reason'))}" if side.get("reason") else outcome


def render_repeatability(result):
    comparison = result["comparison"]
    runs = comparison["runs"]
    decks = comparison["decks"]["a"]
    goal_seat = comparison["goal_seat"]
    deck = decks[goal_seat]
    include_meren = deck["commander"] == MEREN
    rows = result["rows"]
    lines = [
        "# Commander A/A repeatability", "",
        f"**{_md(deck['name'])}** · {_md(deck['commander'])} · seat {goal_seat}", "",
        f"**{comparison['paired_completed']} of {len(rows)} scheduled seeds completed in both runs.**",
        f"Goal deck wins in those pairs: "
        f"A {sum(row['a']['outcome'] == 'win' for row in rows if row['completed'])} / "
        f"{comparison['paired_completed']}, "
        f"B {sum(row['b']['outcome'] == 'win' for row in rows if row['completed'])} / "
        f"{comparison['paired_completed']}.",
        "",
        "## Agreement", "",
        "| Observation | Exact agreement | Eligible pairs |", "| --- | ---: | ---: |",
    ]
    for name, metric in result["metrics"].items():
        lines.append(f"| {name} | {_value(metric['agree'])} | {metric['eligible']} |")
    eligibility = (
        "A pair is eligible for pod outcome agreement when both games finish. "
        "Telemetry comparisons require usable records in both games. "
        "Cast timing requires a cast in both games, and early lands require four own turns in both. "
    )
    columns = ["Seed", "Run A", "Run B", "Pod outcome", "First cast A / B", "Early lands A / B", "Damage A / B"]
    if include_meren:
        eligibility += "Meren target timing requires an observed target in both games. "
        columns.extend(["Meren target A / B", "Confirmed returns A / B"])
    lines.extend([
        "", eligibility + "A measured zero remains eligible. Missing, failed, and timed-out games remain visible below.",
        "", "## Each scheduled seed", "",
        "| " + " | ".join(columns) + " |",
        "| ---: " + "| --- " * (len(columns) - 1) + "|",
    ])
    for row in rows:
        a, b = row["a"], row["b"]
        left, right = a["telemetry"], b["telemetry"]
        recursion_a, recursion_b = row["recursion"]
        def pair(x, y):
            return f"{_value(x)} / {_value(y)}"

        cast_a = ("Unavailable" if left is None else "No cast" if left["first_commander_cast_turn"] is None
                  else str(left["first_commander_cast_turn"]))
        cast_b = ("Unavailable" if right is None else "No cast" if right["first_commander_cast_turn"] is None
                  else str(right["first_commander_cast_turn"]))
        first_cast = f"{cast_a} / {cast_b}"
        lands_a = (f"{left['early_land_plays']} / {left['early_turns_observed']} own turns"
                   if left is not None else "Unavailable")
        lands_b = (f"{right['early_land_plays']} / {right['early_turns_observed']} own turns"
                   if right is not None else "Unavailable")
        early_lands = f"{lands_a}; {lands_b}"
        damage = pair(left.get("combat_damage_taken") if left else None,
                      right.get("combat_damage_taken") if right else None)
        pod = "agree" if row["winner_agrees"] else "different" if row["completed"] else "excluded"
        cells = [str(row["seed"]), _result(a), _result(b), pod, first_cast, early_lands, damage]
        if include_meren:
            target_a = ("Unavailable" if recursion_a is None else "No target" if
                        recursion_a["first_target_turn"] is None else str(recursion_a["first_target_turn"]))
            target_b = ("Unavailable" if recursion_b is None else "No target" if
                        recursion_b["first_target_turn"] is None else str(recursion_b["first_target_turn"]))
            returns = pair(recursion_a["confirmed_returns"] if recursion_a else None,
                           recursion_b["confirmed_returns"] if recursion_b else None)
            cells.extend([f"{target_a} / {target_b}", returns])
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend([
        "", "## Run identity", "",
        f"- Run A: {_source(runs['a'])}, attempt {_md(runs['a'].get('run_attempt'))}",
        f"- Run B: {_source(runs['b'])}, attempt {_md(runs['b'].get('run_attempt'))}",
        f"- Run A setup error: {_md(runs['a'].get('batch_error'))}",
        f"- Run B setup error: {_md(runs['b'].get('batch_error'))}",
        f"- Deck SHA-256: `{_md(deck['sha256'])}`",
        f"- Source commit: `{_md(runs['a']['source_commit'])}`",
        f"- Forge: {_md(runs['a']['forge_version'])}; Java: {_md(runs['a']['java_version'])}",
        f"- AI profile: {_md(deck['ai_profile'])}; seed range: {rows[0]['seed']}–{rows[-1]['seed']}",
        f"- Game clock: {runs['a']['game_clock_seconds']} s; "
        f"process deadline: {runs['a']['process_deadline_seconds']} s",
        "", "| Opponent seat | Deck | SHA-256 |", "| ---: | --- | --- |",
    ])
    for seat, opponent in sorted(decks.items()):
        if seat != goal_seat:
            lines.append(f"| {seat} | {_md(opponent['name'])} | `{_md(opponent['sha256'])}` |")
    return "\n".join([*lines, ""])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-a", type=Path, required=True)
    parser.add_argument("--batch-b", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.batch_a.resolve() == args.batch_b.resolve():
            raise ValueError("A/A requires two distinct result files")
        if args.output.resolve() in (args.batch_a.resolve(), args.batch_b.resolve()):
            raise ValueError("The report path must differ from both source files")
        a = json.loads(args.batch_a.read_text(encoding="utf-8"))
        b = json.loads(args.batch_b.read_text(encoding="utf-8"))
        report = render_repeatability(build_repeatability(a, b))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=args.output.parent,
                                             prefix=f".{args.output.name}.", delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(report)
            os.replace(temporary, args.output)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    except (OSError, ValueError) as error:
        print(f"A/A verification failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
