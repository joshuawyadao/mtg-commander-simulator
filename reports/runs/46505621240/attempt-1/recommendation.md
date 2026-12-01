# Meren deck retest evidence

**Deck decision open.** The initial analysis favored retaining Rise from the Grave in the reference list. The extra Swamp lowered the median first cast and won one extra game in each cohort. On the fresh seeds, Meren's first target came later at the median and the logs confirmed fewer battlefield returns. The hosted A/A check below found a one-win swing between batches of the same list.

## Fresh retest · seeds 52–61

A is `graveyard-recursion`. B is `meren-extra-swamp`, which replaces one **Rise from the Grave** with one **Swamp**. Both lists used Meren of Clan Nel Toth in seat 3 against the same Green Ramp, Red Aggro, and Azorius Control decks. All 10 matched pairs finished on GitHub-hosted Ubuntu with Forge 2.0.16, Temurin 17.0.21+9, and Forge's default AI. Each scorecard row covers all 10 pairs. [A/B dashboard](summary.md)

| Metric | A · Rise from the Grave | B · extra Swamp |
| --- | ---: | ---: |
| Wins | 2 / 10 | 3 / 10 |
| Games with a logged Meren cast | 10 / 10 | 10 / 10 |
| Median first cast | Turn 15.5 | Turn 14 |
| Median land plays in the first four own turns | 4 | 4 |
| Median combat damage taken | 41.5 | 41.5 |
| Median first Meren target | Turn 20.5 | Turn 24 |
| Logged Meren targets and matched resolutions | 58 | 35 |
| Confirmed battlefield returns | 26 (2.6 per game) | 10 (1.0 per game) |
| Games with a confirmed return | 8 / 10 | 4 / 10 |
| Resolved targets with unknown destination | 32 | 25 |

B cast earlier in three pairs, later in three, and tied in four. It won seeds 52, 56, and 59, and A won seeds 54 and 55. Both lists logged a Meren target in every game. Turn numbers are Forge game turns.

**What Rise from the Grave did.** On seed 54 both lists first cast Meren on turn 12. A used Rise from the Grave on turn 52 to return Bogardan Hellkite, whose entry trigger killed Krenko, Mob Boss and Broadside Bombardiers. Meren separately returned Izoni, Thousand-Eyed that end step. A won and logged five confirmed Meren returns. B lost with two resolved Meren targets, both with unknown destinations. See `batch/game-0003/simulation.stdout.log` at lines 1506–1524 for A and 1324–1325, 1390, and 1403 for B. [Version A logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503108096/artifacts/15420796119) · [Version B logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503116098/artifacts/15420425830)

## How the result compares with seeds 42–51

| Metric | A · Rise from the Grave | B · extra Swamp |
| --- | ---: | ---: |
| Wins | 5 / 10 | 6 / 10 |
| Median first cast | Turn 17.5 | Turn 15.5 |
| Median first Meren target | Turn 29.5 | Turn 21 |
| Confirmed battlefield returns | 23 | 25 |

The earlier cohort gave B a faster first target and two additional confirmed returns. The fresh cohort reversed both of those results. Across the two cohorts A won 7 of 20 games and B won 9 of 20. The recursion rows for seeds 42–51 were calculated from the original Forge logs using the same parser as the fresh runs. [Earlier A/B dashboard](../../45465940103/attempt-1/summary.md)

The samples cover one seat and one set of AI opponents. Games of different lengths provide different opportunities for recursion. A confirmed return requires evidence about the same card instance, and unknown destinations leave the full return count uncertain. Use these results to guide a human deck choice. If testing the swap again, use fresh matched seeds and check whether faster casts come with earlier first targets and comparable confirmed returns before adopting it.

## Hosted A/A repeatability

Two independent Ubuntu jobs ran the original list in seat 3 on seeds 52–61 with the same opponents, deck hashes, settings, and source revision `2134a29`. Both batches completed all ten games. Meren won **3 of 10** in batch A and **2 of 10** in batch B. Seed 54 switched from Meren to Red Aggro. Seed 59 switched from Azorius Control to Green Ramp. [Hosted A/A run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46507357879) · [A/A report](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46507357879/artifacts/15422625949)

| Observation | Exact agreement |
| --- | ---: |
| Pod winner | 8 / 10 |
| Commander cast occurrence, first cast turn, early land plays, and first Meren target turn | 10 / 10 each |
| Combat damage taken and confirmed battlefield returns | 8 / 10 each |

The A/A win-count difference was the same size as the extra Swamp's one-win lead in each A/B cohort. Treat the win count as one input to the deck decision alongside the timing and recursion evidence. The audit matched all 20 outcomes across raw Forge logs, CSV, and JSON, and reproduced the published A/A report from the two batch artifacts. [Batch A](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46507357879/artifacts/15421582580) · [Batch B](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46507357879/artifacts/15422900768)

## Evidence

- [Original list run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503108096) · [Extra-Swamp run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503116098) · [Comparison and archive run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46505621240), all attempt 1.
- The two runs used the same rehearsal commit `938e5c5` from implementation commit `33767b4`. The rehearsal workflows routed the reports to the feature branch.
- The audit matched the 20 terminal Forge results to the CSV and JSON, verified the seat and fixture hashes, and checked the reported Meren observations and return evidence against stdout.
