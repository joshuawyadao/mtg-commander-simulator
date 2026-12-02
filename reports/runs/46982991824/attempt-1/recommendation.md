# USS Farragut recovery trial

**Keep Erratic Portal in the reference list.** Both versions went 5–5 on seeds 52–61. Scrap Trawler returned three cards in one game after targeted destruction, with the earliest replay outside the two-turn window after that game's first wipe. The trial did not show faster post-wipe recovery attributable to Trawler, so the conditional 62–71 retest was skipped.

## Matched batches

A is the original `uss-farragut` list. B replaces one **Erratic Portal** with one **Scrap Trawler**. All 20 games completed on GitHub-hosted Ubuntu using Forge 2.0.16 and Temurin 17.0.21+9. Both versions played in seat 3 against the same Green Ramp, Red Aggro, and Azorius Control deck hashes at rehearsal commit `45c27bb` from implementation commit `aadd56b`. The audit reconciled the 20 Forge outcomes with the CSV and JSON and reproduced the archived dashboard byte for byte. [A/B dashboard](summary.md) · [Baseline logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980872480/artifacts/15658488092) · [Variant logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980876045/artifacts/15661346121) · [Comparison run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46982991824)

B recorded commander casts in 9 of 10 games versus 6 of 10 for A. Among the five pairs with a cast in both, B's first-cast median was turn 34 versus turn 24 for A. Median early land plays were four for both lists. Median combat damage taken across the full games was 28 for B and 34 for A. [Paired scorecard](summary.md#scorecard)

## Recovery after a wipe

The review uses the first resolved multi-permanent effect that sent an identified Farragut artifact from the battlefield to the graveyard. This includes lethal damage and sacrifice effects. Each damage count starts after the wipe's resolution and ends after Farragut's second subsequent turn or the available play if it ended earlier. Turn numbers are Forge's game turns. The log line is the wipe resolution in that seed's `batch/game-NNNN/simulation.stdout.log`.

| Seed | A · First wipe | A · Damage | B · First wipe | B · Damage |
| ---: | --- | ---: | --- | ---: |
| 52 | The Echoverse Fulcrum, turn 41 · line 1267 | 5* | Kirtar's Wrath, turn 48 · line 1396 | 0 |
| 53 | Cleansing Nova, turn 36 · line 942 | 6 | Kirtar's Wrath, turn 35 · line 887 | 0 |
| 54 | Fell the Mighty, turn 33 · line 753 | 0 | The Echoverse Fulcrum, turn 56 · line 1507 | 0 |
| 55 | — | — | Fell the Mighty, turn 40 · line 1195 | 2 |
| 56 | Starstorm, turn 19 · line 432 | 0 | — | — |
| 57 | Blasphemous Act, turn 30 · line 705 | 5 | — | — |
| 58 | Time Wipe, turn 26 · line 616 | 0 | Fell the Mighty, turn 22 · line 455 | 0 |
| 59 | — | — | Silklash Spider, turn 42 · line 1262 | 29* |
| 60 | Cleansing Nova, turn 18 · line 414 | 0 | Cleansing Nova, turn 18 · line 411 | 0 |
| 61 | Fell the Mighty, turn 33 · line 861 | 4 | — | — |

*Farragut had one subsequent turn before the game ended or it was eliminated. The dash indicates no observed qualifying wipe in that game.

A had qualifying wipes in **8 of 10** games and B in **7 of 10**. Five seed pairs had wipes in both versions, and four of those had full two-turn windows in both. Damage matched in three of the four full pairs. The fourth was seed 53, where the lists faced different wipe effects and Trawler returned no cards within the window.

The early rebuilds varied between seeds. On 52, A cast Anticausal Vestige later in the wipe turn and won before its second subsequent turn. B cast Ultima, Farragut, and Hithlain Rope on its next turn. On 54, B cast Scampering Surveyor later in the wipe turn and Vibranium Dynamo on its next turn. A made land-related plays through its second turn. On 58, A cast Scampering Surveyor on its next turn and Solemn Simulacrum on its second. B cast PuPu UFO on its next turn. All of Trawler's recorded triggers were on seed 53.

### Seed 53 · Recovery and later recursion

- **A.** Cleansing Nova destroyed the commander, Liquimetal Torque, Erratic Portal, and Walking Atlas on turn 36. Duplicant returned when Banishing Light was destroyed, and Farragut cast PuPu UFO on its next turn. Erratic Portal had bounced Windborn Muse the turn before the wipe. Azorius Control won. See A's `batch/game-0002/simulation.stdout.log` at lines 904–909, 923–945, and 967–982.
- **B.** Kirtar's Wrath destroyed Sandstone Oracle, PuPu UFO, and Duplicant on turn 35. Farragut cast Ulamog's Dreadsire on its next turn and Scrap Trawler on its second, turn 42. After that window, Hoard-Smelter Dragon destroyed Cityscape Leveler and the commander on turn 45. Trawler returned PuPu UFO and Sandstone Oracle, both lost in the wipe. Farragut replayed them on turns 46 and 50. Trawler's death from another activation returned Hithlain Rope, which was also replayed. Red Aggro won. See B's `batch/game-0002/simulation.stdout.log` at lines 864–887, 950–1143, 1201–1228, 1260–1295, 1387–1435, and 1676–1681.

On seed 60, both lists saw Cleansing Nova's creature mode on turn 18. A added Scaretiller on its first subsequent turn, cast Farragut on its second, and won. B used land-search abilities and logged no creature cast through its second subsequent turn. Green Ramp won. See the two `batch/game-0009/simulation.stdout.log` files at A's lines 395–414, 469–490, and 570–604, and B's lines 392–411, 466–472, and 563–585.

The useful Trawler plays were real. They came from one seed and followed targeted removal after the recovery window. The matched batches leave the original list as the reference for the next comparison. [Phase 8 loss review](../../46783543541/attempt-1/review.md)
