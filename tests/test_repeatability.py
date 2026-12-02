"""Regression checks for hosted A/A inputs and reported agreement."""

from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.verify_repeatability import build_repeatability, main, render_repeatability
from test_comparison_data import game, result, telemetry


class RepeatabilityTests(unittest.TestCase):
    def test_counts_exact_winners_and_eligible_goal_telemetry(self):
        a, b = result(), result()
        a["games"] = [
            game(a, 1, winner="Aggro", seen=telemetry(3, 4, 4, 0)),
            game(a, 2, winner="Control", seen=telemetry(None, 0, 4, 8)),
            game(a, 3, status="draw", seen=None),
            game(a, 4, status="timeout", reason="Forge clock"),
        ]
        b["games"] = [
            game(b, 1, winner="Control", seen=telemetry(3, 4, 4, 0)),
            game(b, 2, winner="Control", seen=telemetry(None, 0, 4, 9)),
            game(b, 3, status="draw", seen=None),
            game(b, 5, status="failed", reason="Deck load"),
        ]
        measured = build_repeatability(a, b)
        self.assertEqual(measured["comparison"]["paired_completed"], 3)
        self.assertEqual(measured["metrics"]["pod winner or draw"], {"agree": 2, "eligible": 3})
        self.assertEqual(measured["metrics"]["commander cast occurrence"],
                         {"agree": 2, "eligible": 2})
        self.assertEqual(measured["metrics"]["first commander cast turn"],
                         {"agree": 1, "eligible": 1})
        self.assertEqual(measured["metrics"]["early land plays"],
                         {"agree": 2, "eligible": 2})
        self.assertEqual(measured["metrics"]["combat damage taken"],
                         {"agree": 1, "eligible": 2})
        report = render_repeatability(measured)
        self.assertIn("Goal deck wins in those pairs: A 0 / 3, B 0 / 3.", report)
        self.assertIn("| 42 | loss · Aggro | loss · Control | different |", report)
        self.assertIn("| 45 | timeout · Forge clock | missing | excluded |", report)
        self.assertIn("| 46 | missing | failed · Deck load | excluded |", report)
        self.assertIn("0 / 0", report)

    def test_rejects_changed_goal_deck_or_revision(self):
        a, b = result(), result()
        b["decks"][2]["sha256"] = "f" * 64
        with self.assertRaisesRegex(ValueError, "Goal deck sha256"):
            build_repeatability(a, b)
        b = deepcopy(a)
        b["decks"][2]["name"] = "Meren B"
        with self.assertRaisesRegex(ValueError, "Goal deck name"):
            build_repeatability(a, b)
        b = deepcopy(a)
        b["run"]["source_commit"] = "other"
        with self.assertRaisesRegex(ValueError, "source_commit"):
            build_repeatability(a, b)

    def test_meren_recursion_counts_zero_returns_and_missing_coverage(self):
        a, b = result(), result()
        a["games"] = [game(a, 1, seen=telemetry(3, 4, 4, 0)),
                      game(a, 2, seen=telemetry(4, 4, 4, 0))]
        b["games"] = deepcopy(a["games"])
        a["games"][0]["meren_recursion"] = [{"seat": 3, "events": [
            {"turn": 8, "destination": None}, {"turn": 12, "destination": "battlefield"}]}]
        b["games"][0]["meren_recursion"] = [{"seat": 3, "events": [
            {"turn": 8, "destination": None}, {"turn": 14, "destination": "battlefield"}]}]
        a["games"][1]["meren_recursion"] = [{"seat": 3, "events": []}]
        b["games"][1]["meren_recursion"] = [{"seat": 3, "events": []}]

        measured = build_repeatability(a, b)
        self.assertEqual(measured["metrics"]["first Meren target turn"],
                         {"agree": 1, "eligible": 1})
        self.assertEqual(measured["metrics"]["confirmed Meren battlefield returns"],
                         {"agree": 2, "eligible": 2})
        report = render_repeatability(measured)
        self.assertIn("| 43 | win · Meren A | win · Meren A | agree | 4 / 4 | "
                      "4 / 4 own turns; 4 / 4 own turns | 0 / 0 | No target / No target | 0 / 0 |", report)

    def test_cli_writes_divergence_and_rejects_same_source(self):
        a, b = result(), result()
        a["games"] = [game(a, 1, seen=telemetry(3, 4, 4, 0))]
        b["games"] = [game(b, 1, winner="Aggro", seen=telemetry(5, 3, 4, 5))]
        with tempfile.TemporaryDirectory() as folder:
            source_a = Path(folder) / "a.json"
            source_b = Path(folder) / "b.json"
            output = Path(folder) / "summary.md"
            source_a.write_text(json.dumps(a))
            source_b.write_text(json.dumps(b))
            self.assertEqual(main(["--batch-a", str(source_a), "--batch-b", str(source_b),
                                   "--output", str(output)]), 0)
            self.assertIn("| pod winner or draw | 0 | 1 |", output.read_text())
            self.assertEqual(main(["--batch-a", str(source_a), "--batch-b", str(source_a),
                                   "--output", str(output)]), 1)

    def test_farragut_report_shows_generic_telemetry_and_opponent_versions(self):
        a = result()
        a["decks"][2].update(name="USS Farragut", commander="U.S.S. Farragut, Bold Explorer")
        b = deepcopy(a)
        a["games"] = [game(a, 1, winner="USS Farragut", seen=telemetry(21, 4, 4, 19))]
        b["games"] = [game(b, 1, winner="Control", seen=telemetry(20, 4, 4, 59))]

        report = render_repeatability(build_repeatability(a, b))

        self.assertIn("**USS Farragut** · U.S.S. Farragut, Bold Explorer · seat 3", report)
        self.assertIn("| pod winner or draw | 0 | 1 |", report)
        self.assertIn("| first commander cast turn | 0 | 1 |", report)
        self.assertIn("| 42 | win · USS Farragut | loss · Control | different | 21 / 20 | "
                      "4 / 4 own turns; 4 / 4 own turns | 19 / 59 |", report)
        self.assertIn(f"| 4 | Control | `{'4' * 64}` |", report)
        self.assertNotIn("Meren", report)
        self.assertNotIn("Confirmed returns", report)


if __name__ == "__main__":
    unittest.main()
