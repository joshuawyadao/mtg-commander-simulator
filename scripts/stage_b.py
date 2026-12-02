"""Run a batch of four-player Forge Commander games and write reports."""

import argparse
from dataclasses import asdict
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import time

from . import stage_a as forge
from .batch_report import write_reports
from .game_telemetry import parse_telemetry
from .meren_recursion import parse_meren_recursion


MAX_SEED = 2**63 - 1
MAX_CLOCK = 2**31 - 1
BASELINE_DECKS = tuple(Path("decks/stage-a", name) for name in forge.FIXTURES)
RECURSION_DECK = Path("decks/phase-2/graveyard-recursion.dck")
RECURSION_EXTRA_SWAMP_DECK = Path("decks/phase-4/meren-extra-swamp.dck")
SPELLSLINGER_DECK = Path("decks/phase-2/spellslinger.dck")
FARRAGUT_DECK = Path("decks/phase-7/uss-farragut.dck")
FARRAGUT_SCRAP_TRAWLER_DECK = Path("decks/phase-9/uss-farragut-scrap-trawler.dck")
LINEUPS = {
    "baseline": BASELINE_DECKS,
    # Each alternate replaces midrange in seat three.
    "graveyard-recursion": (*BASELINE_DECKS[:2], RECURSION_DECK, BASELINE_DECKS[3]),
    "meren-extra-swamp": (*BASELINE_DECKS[:2], RECURSION_EXTRA_SWAMP_DECK, BASELINE_DECKS[3]),
    "spellslinger": (*BASELINE_DECKS[:2], SPELLSLINGER_DECK, BASELINE_DECKS[3]),
    "uss-farragut": (*BASELINE_DECKS[:2], FARRAGUT_DECK, BASELINE_DECKS[3]),
    "uss-farragut-scrap-trawler": (*BASELINE_DECKS[:2], FARRAGUT_SCRAP_TRAWLER_DECK, BASELINE_DECKS[3]),
}
GOAL_SEAT_BY_LINEUP = {
    "graveyard-recursion": 3,
    "meren-extra-swamp": 3,
    "spellslinger": 3,
    "uss-farragut": 3,
    "uss-farragut-scrap-trawler": 3,
}
FIXTURE_ARCHETYPES = {
    forge.ROOT / "decks/stage-a/ramp.dck": "Ramp",
    forge.ROOT / "decks/stage-a/aggro.dck": "Aggro",
    forge.ROOT / "decks/stage-a/midrange.dck": "Midrange",
    forge.ROOT / "decks/stage-a/control.dck": "Control",
    forge.ROOT / RECURSION_DECK: "Graveyard recursion",
    forge.ROOT / RECURSION_EXTRA_SWAMP_DECK: "Graveyard recursion",
    forge.ROOT / SPELLSLINGER_DECK: "Spellslinger",
    forge.ROOT / FARRAGUT_DECK: "Colorless artifacts",
    forge.ROOT / FARRAGUT_SCRAP_TRAWLER_DECK: "Colorless artifacts",
}
LOG_SUFFIXES = {
    "stdout": "stdout.log",
    "stderr": "stderr.log",
    "peak_rss": "peak-rss-kib.txt",
}


def validate_seed_schedule(starting_seed: int | str, games: int) -> int:
    """Return the first seed when every scheduled game fits signed 64-bit range."""
    error = "all game seeds must be nonnegative signed 64-bit integers"
    if isinstance(starting_seed, str):
        if re.fullmatch(r"[0-9]+", starting_seed) is None:
            raise ValueError(error)
        try:
            starting_seed = int(starting_seed)
        except ValueError as exc:
            raise ValueError(error) from exc
    if (isinstance(starting_seed, bool) or not isinstance(starting_seed, int)
            or games < 1 or starting_seed < 0 or starting_seed + games - 1 > MAX_SEED):
        raise ValueError(error)
    return starting_seed


def log_paths(output_dir, log_dir, name):
    paths = {}
    for key, suffix in LOG_SUFFIXES.items():
        path = log_dir / f"{name}.{suffix}"
        if path.is_file():
            paths[key] = path.relative_to(output_dir).as_posix()
    return paths


def read_java_version(forge_dir, output_dir):
    process = forge.run_logged(["java", "-version"], forge_dir, output_dir, "java-version", 30)
    if process.timed_out:
        raise ValueError("Java version check exceeded its deadline")
    if process.returncode:
        raise ValueError(f"Java version check exited with status {process.returncode}")
    lines = []
    for stream in ("stderr", "stdout"):
        lines.extend(forge.read_log(output_dir / f"java-version.{stream}.log").splitlines())
    version = next((line for line in lines if line.startswith(('openjdk version "', 'java version "'))), None)
    if version is None:
        raise ValueError("Java did not report its version")
    return next((line for line in lines if "Runtime Environment" in line), version)


def prepare_decks(original_paths, work_dir, jar, output_dir, *, deck_root):
    deck_dir = work_dir / "decks"
    deck_dir.mkdir()
    staged_paths = []
    for seat, path in enumerate(original_paths, start=1):
        # Forge resolves basenames within one directory. Give each staged copy its own name.
        staged = deck_dir / f"seat-{seat}.dck"
        shutil.copyfile(deck_root / path, staged)
        staged_paths.append(staged)

    preflight_home = work_dir / "preflight-home"
    preflight_home.mkdir()
    validation = forge.validate_fixtures(forge.headless_java(preflight_home), jar, staged_paths, output_dir)
    fixtures = forge.verified_fixtures(validation, output_dir, staged_paths)
    decks = []
    for seat, (fixture, original) in enumerate(zip(fixtures, original_paths, strict=True), start=1):
        decks.append({
            **fixture,
            "file": str(original),
            "seat": seat,
            "archetype": FIXTURE_ARCHETYPES.get((deck_root / original).resolve()),
            "ai_profile": "Forge default",
        })
    return staged_paths, decks


def play_game(game, seed, decks, jar, paths, work_dir, output_dir, game_clock, process_deadline):
    name = f"game-{game:04d}"
    game_dir = output_dir / name
    home = work_dir / name
    start = time.monotonic()
    process = None
    telemetry = None
    meren_recursion = None
    deck_names = [deck["name"] for deck in decks]
    try:
        game_dir.mkdir()
        home.mkdir()
        command = forge.commander_command(forge.headless_java(home), jar, paths, seed, game_clock)
        process = forge.run_logged(command, jar.parent, game_dir, "simulation", process_deadline)
        stdout = forge.read_log(game_dir / "simulation.stdout.log")
        stderr = forge.read_log(game_dir / "simulation.stderr.log")
        result = forge.parse_game(stdout, stderr, process, deck_names, seed)
        if result.status in {"won", "draw"}:
            telemetry = parse_telemetry(stdout, decks)
            if telemetry is not None:
                meren_recursion = parse_meren_recursion(stdout, decks)
    except OSError as exc:
        result = forge.GameResult("failed", reason=str(exc))
    return {
        "game": game,
        "seed": seed,
        "seats": deck_names,
        **asdict(result),
        "telemetry": telemetry,
        "meren_recursion": meren_recursion,
        "wall_seconds": process.wall_seconds if process else round(time.monotonic() - start, 3),
        "returncode": process.returncode if process else None,
        "peak_rss_kib": process.peak_rss_kib if process else None,
        "logs": log_paths(output_dir, game_dir, "simulation"),
    }


def run_batch(args, output_dir):
    start = time.monotonic()
    server = os.environ.get("GITHUB_SERVER_URL")
    repository = os.environ.get("GITHUB_REPOSITORY")
    run_id = os.environ.get("GITHUB_RUN_ID")
    run = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "lineup": args.lineup,
        "goal_seat": args.goal_seat,
        "requested_games": args.games,
        "base_seed": args.seed,
        "game_clock_seconds": args.game_clock_seconds,
        "process_deadline_seconds": args.process_deadline_seconds,
        "forge_version": None,
        "java_version": None,
        "source_commit": os.environ.get("GITHUB_SHA"),
        "run_id": run_id,
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "workflow_url": f"{server}/{repository}/actions/runs/{run_id}" if server and repository and run_id else None,
        "batch_error": None,
    }
    decks = []
    games = []
    try:
        jar = forge.find_forge_jar(args.forge_dir.resolve())
        run["forge_version"] = forge.forge_version(jar)
        run["java_version"] = read_java_version(jar.parent, output_dir)
        with tempfile.TemporaryDirectory(prefix="forge-stage-b-") as temp:
            work_dir = Path(temp)
            paths, decks = prepare_decks(args.decks, work_dir, jar, output_dir, deck_root=args.deck_root)
            for game in range(1, args.games + 1):
                result = play_game(
                    game, args.seed + game - 1, decks, jar, paths, work_dir, output_dir,
                    args.game_clock_seconds, args.process_deadline_seconds,
                )
                games.append(result)
                print(f"Game {game}/{args.games}: {result['status']}", flush=True)
    except (OSError, ValueError) as exc:
        run["batch_error"] = str(exc)
        print(f"Batch failed: {exc}", file=sys.stderr)

    run["wall_seconds"] = round(time.monotonic() - start, 3)
    run["logs"] = {
        f"{name} {key}": path
        for name in ("java-version", "fixture-validation")
        for key, path in log_paths(output_dir, output_dir, name).items()
    }
    write_reports(output_dir, run, decks, games)
    return 1 if run["batch_error"] or any(game["status"] in {"failed", "timeout"} for game in games) else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forge-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path, help="new directory for reports and logs")
    deck_selection = parser.add_mutually_exclusive_group(required=True)
    deck_selection.add_argument("--decks", nargs=4, type=Path, metavar="DECK")
    deck_selection.add_argument("--lineup", choices=LINEUPS, help="checked-in lineup preset")
    parser.add_argument("--games", type=int, default=10)
    parser.add_argument("--goal-seat", type=int, choices=range(1, 5), metavar="SEAT",
                        help="seat (1 to 4) to highlight as the goal deck")
    parser.add_argument("--seed", type=int, default=42, help="seed for the first game")
    parser.add_argument("--game-clock-seconds", type=int, default=forge.GAME_CLOCK_SECONDS)
    parser.add_argument("--process-deadline-seconds", type=int, default=forge.PROCESS_DEADLINE_SECONDS)
    args = parser.parse_args(argv)
    if args.games < 1:
        parser.error("--games must be positive")
    try:
        args.seed = validate_seed_schedule(args.seed, args.games)
    except ValueError as exc:
        parser.error(str(exc))
    if not 0 < args.game_clock_seconds < args.process_deadline_seconds <= MAX_CLOCK:
        parser.error("deadlines must be positive, with the process deadline above the game clock")
    if args.lineup is not None:
        args.decks = LINEUPS[args.lineup]
    if args.goal_seat is None:
        args.goal_seat = GOAL_SEAT_BY_LINEUP.get(args.lineup)
    args.deck_root = forge.ROOT if args.lineup is not None else Path.cwd()
    try:
        for path in args.decks:
            if path.suffix.lower() != ".dck" or not (args.deck_root / path).is_file():
                parser.error(f"expected an existing Forge .dck file: {path}")
        output_dir = args.output_dir.resolve()
        output_dir.mkdir(parents=True)
    except OSError as exc:
        parser.error(str(exc))
    try:
        return run_batch(args, output_dir)
    except OSError as exc:
        print(f"Could not write batch reports: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
