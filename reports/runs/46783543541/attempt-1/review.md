# USS Farragut repeatability and Azorius loss review

**Test Scrap Trawler in place of Erratic Portal in a later A/B experiment.** The fresh games show a repeatable case where Farragut lost several artifacts at once and struggled to stabilize. The test should measure recovery from destructive wipes while tracking the value lost from Portal's bounce ability.

## Hosted repeatability

Both GitHub-hosted Ubuntu batches used the same USS Farragut snapshot in seat 3 against Green Ramp, Red Aggro, and Azorius Control on seeds 52–61. All 20 games completed, and Farragut went **5–5 in each batch**. Pod winners, commander cast occurrence, early land plays, and combat damage taken matched in all 10 pairs. First-cast timing matched in all six pairs where Farragut cast its commander. [Archived dashboard](summary.md) · [Workflow run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46783543541) · [Report artifact](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46783543541/artifacts/15558888320)

The audit reconciled the winners, seats, and seeds with Forge stdout, CSV, and JSON. It verified the four deck hashes and reproduced the hosted report byte for byte from the two batch artifacts. Agreement describes these ten matched seeds and the metrics in the dashboard. [Batch A logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46783543541/artifacts/15558996566) · [Batch B logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46783543541/artifacts/15558557955)

## What happened in the Azorius losses

Azorius won seeds 53 and 61 in both batches. I reviewed all four loss logs and grouped them by seed because the relevant sweep, recovery, and finishing sequences repeated across both runs. Turn numbers are Forge game turns. The listed lines apply to the corresponding stdout files in both artifacts.

| Seed | Setback | Farragut's response and finish | Log evidence |
| ---: | --- | --- | --- |
| 53 | On turn 36, Cleansing Nova destroyed Farragut, Liquimetal Torque, Erratic Portal, and Walking Atlas. | Duplicant returned when Nova destroyed Banishing Light. Farragut cast PuPu UFO and later Silver Surfer. Azorius countered All Is Dust and dealt the final 11 combat damage on turn 44. | `batch/game-0002/simulation.stdout.log` at 415, 923–945, 967–982, 1087–1103, 1177–1225 |
| 61 | On turn 33, Fell the Mighty destroyed Archive Arbiter. Banishing Light then exiled Farragut. | Farragut played Ultima and recast its commander on turn 44. On turn 52, Nebelgast Herald tapped the commander and Azorius dealt 40 combat damage for the win. | `batch/game-0010/simulation.stdout.log` at 846–869, 1190–1226, 1548–1594 |

The pilot's seed 45 also showed Farragut losing its board before Azorius closed in the air. There are examples of successful recovery too. On seed 60, Azorius used Cleansing Nova's creature mode to destroy Ultron and Scampering Surveyor. Farragut played Scaretiller on its next turn, cast the commander on turn 25, and eventually won. See batch A's `batch/game-0009/simulation.stdout.log` at 395–414, 469–490, 570–602, and 1092–1123. [Pilot log review](../../../../docs/Phase-7-Farragut-Review.md#two-game-log-review) · [Batch A logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46783543541/artifacts/15558996566)

## What to test

Seed 53 gives a concrete reason to test recovery when a wipe removes mana and blockers together. Scrap Trawler can return cheaper artifacts to hand when it or another artifact you control goes from the battlefield to the graveyard. Erratic Portal bounced Windborn Muse on turn 35 of that game (lines 904–909). On matched seeds, record which artifacts return and when the deck next deploys a recovered mana source or blocker. Track combat damage taken before the end of Farragut's second turn after the wipe. Seed 61 shows why targeted exile and flying pressure also belong in the log review. [Scrap Trawler card](https://media.wizards.com/2021/stx/en_OIgDf5rLFb.png)
