# Phase 7 USS Farragut pilot

USS Farragut is a colorless artifact deck led by **U.S.S. Farragut, Bold Explorer**. This pilot uses DeckedOutTeam's public list as displayed on December 1, 2026, with a November 26 update date on the source page. The Forge deck preserves each card name and quantity and uses the printings Forge resolves by name. The 100 cards include the commander, 38 lands, and 17 copies of the basic land Wastes. [Moxfield source](https://moxfield.com/decks/ip-iEGt58UaxqgzGcgHkxA) · [Forge deck](../decks/phase-7/uss-farragut.dck)

## Import and bracket review

The project validator accepted the deck against the checksum-verified Forge 2.0.16 release. It checks deck size, commander eligibility, card support, color identity, singleton legality, and the pinned Commander format. The snapshot SHA-256 is `75eae10ad3acbce9bfa98199700e044e7a1f9ad26a718f11057370266981ec31`. [Pinned release](https://github.com/Card-Forge/forge/releases/tag/forge-2.0.16)

Moxfield labels the list **Bracket 2**. No cards matched the October 2025 Game Changers list or the February 2026 additions. Crucible of Worlds can recur Ghost Quarter or Demolition Field. Using that interaction to repeatedly destroy lands is worth discussing with a Bracket 2 pod. The simulations use the existing Green Ramp, Red Aggro, and Azorius Control fixtures as a benchmark. [Bracket guidance and Game Changers](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-october-21-2025) · [Game Changers update](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-february-9-2026)

## Hosted smoke game

The smoke game on seed 42 finished on GitHub-hosted Ubuntu 24.04 with Forge 2.0.16 and Temurin 17.0.21+9. Red Aggro won. Farragut made four land plays in its first four own turns and had no recorded commander cast. The terminal result, seats, seed, and deck hashes matched the reports. The generated archive branch's Markdown matched the uploaded dashboard byte for byte. [Smoke run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46727549998) · [Smoke report and logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46727549998/artifacts/15532145938)

## Ten-game baseline

All ten games on seeds 42–51 completed on the same runner configuration. Farragut led the pod at **5–5**. Azorius Control won three of Farragut's five losses. Farragut cast its commander in nine games, with a median first cast on game turn 26. The median was four land plays in the first four own turns and 50 combat damage taken. The smoke game is a separate trial. [Archived dashboard](../reports/runs/46728062502/attempt-1/summary.md) · [Actions run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46728062502) · [Raw logs and reports](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46728062502/artifacts/15531857293)

Both hosted tests ran on rehearsal commit `994d33a` from feature commit `9b131c7`. The rehearsal workflow routed its Markdown archives to the feature branch. The audit reconciled all eleven terminal outcomes against Forge stdout, CSV, and JSON and verified the deck hashes at the tested commit. The archived baseline Markdown matches the uploaded file byte for byte.

## Two-game log review

Seeds 44 and 45 illustrate a win and a loss with similar first-cast timing and four early land plays each. Turn numbers below are Forge's game turns. The line numbers refer to stdout in the batch artifact. [Download the reviewed logs](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46728062502/artifacts/15531857293)

| Seed | Winner | First Farragut cast | Farragut combat damage taken | Log |
| ---: | --- | ---: | ---: | --- |
| 44 | USS Farragut | 21 | 19 | `batch/game-0003/simulation.stdout.log` |
| 45 | Azorius Control | 20 | 59 | `batch/game-0004/simulation.stdout.log` |

- **Seed 44 · Artifacts turned landfall into a lethal board.** Farragut resolved on turn 21. On turn 29, playing Unexplored Territory let it deploy Tri-Sentinel, which damaged three opposing creatures and then attacked Red Aggro. Ultron copied Dauntless Scrapbot that turn, and three Station activations added eight charge counters to Farragut. On turn 36, another landfall deployed Myr Battlesphere and Ultron copied it, producing eight Myr between the two. Farragut and its attackers dealt 38 combat damage to the last opponent, Azorius Control, on turn 41. See lines 402–423, 667–720, 922–937, and 1210–1270.
- **Seed 45 · Azorius rebuilt from a board wipe.** Farragut resolved on turn 20 and used landfall to deploy H.E.R.B.I.E. Scout Unit on turn 24. Farragut later gained seven charge counters in one Station activation. On turn 54, Farragut and Krang took Azorius from 49 to 32 life. Azorius exiled Krang with Crush Contraband and destroyed Farragut and several other creatures with Fell the Mighty on turn 55. Azorius's Field of Souls triggered for its losses. Six Spirit tokens dealt the final 18 combat damage to Farragut on turn 59. See lines 437–456, 566–583, 1082–1102, 1658–1733, and 1924–1953.

The logs expose commander casts, Station resolutions, entry triggers that corroborate some landfall deployments, and combat damage. A landfall resolution by itself leaves the optional creature choice unknown. These are two examples from a single benchmark pod, and the Phase 6 A/A runs showed that outcomes can change across repeated seeds. [Phase 6 repeatability evidence](../reports/runs/46505621240/attempt-1/recommendation.md#hosted-aa-repeatability)
