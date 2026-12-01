# Commander simulation dashboard

## Goal deck · USS Farragut

U.S.S. Farragut, Bold Explorer · Seat 3 · Colorless artifacts

| Win rate | Wins | Losses | Draws | Completed games |
| ---: | ---: | ---: | ---: | ---: |
| **50.0%** | **5** | 5 | 0 | 10 |

### Pros and cons

| Pros | Cons |
| --- | --- |
| Led the lineup with **5** wins. | **Azorius Control** won **3 of 5** games the goal deck lost. |

### How the deck played

Telemetry from **10 of 10** completed games with the goal deck.

| Metric | Result | Games measured |
| --- | ---: | ---: |
| Commander cast | **9 of 10** games | 10 |
| First commander cast | **Turn 26 (median)** | 9 casts |
| Land plays in first 4 own turns | **4 plays (median)** | 10 with 4 turns |
| Combat damage taken | **50 damage** (median) | 10 |

### Game-by-game

🟥 `01 L` · 🟩 `02 W` · 🟩 `03 W` · 🟥 `04 L` · 🟥 `05 L` · 🟥 `06 L` · 🟩 `07 W` · 🟩 `08 W` · 🟩 `09 W` · 🟥 `10 L`

W win · L loss

## Batch health

| Completed / requested | Attempted | Draws | Timeouts | Failures | Wall time |
| ---: | ---: | ---: | ---: | ---: | ---: |
| **10 / 10** | 10 | 0 | 0 | 0 | 504.368 s |

## Deck standings

| Deck | Win rate | Wins | Losses | Draws | Completed |
| --- | --- | ---: | ---: | ---: | ---: |
| **USS Farragut** | `█████░░░░░` 50.0% | 5 | 5 | 0 | 10 |
| Azorius Control | `███░░░░░░░` 30.0% | 3 | 7 | 0 | 10 |
| Green Ramp | `█░░░░░░░░░` 10.0% | 1 | 9 | 0 | 10 |
| Red Aggro | `█░░░░░░░░░` 10.0% | 1 | 9 | 0 | 10 |

Win rate is wins divided by completed games.

<details>
<summary>Run settings and deck versions</summary>

- Started at: 2026-12-01T19:36:14.121196+00:00
- Run ID: 46728062502
- Attempt: 1
- Workflow URL: https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46728062502
- Source commit: 994d33a71e9b71df7a45c444f0ad9c213851ac23
- Lineup: uss-farragut
- Goal seat: 3
- Forge version: 2.0.16
- Java version: OpenJDK Runtime Environment Temurin-17.0.21+9 (build 17.0.21+9)
- Base seed: 42
- Forge game clock: 600 seconds
- Process deadline: 720 seconds
- Setup logs: [java-version stdout](java-version.stdout.log), [java-version stderr](java-version.stderr.log), [java-version peak&#95;rss](java-version.peak-rss-kib.txt), [fixture-validation stdout](fixture-validation.stdout.log), [fixture-validation stderr](fixture-validation.stderr.log), [fixture-validation peak&#95;rss](fixture-validation.peak-rss-kib.txt)

| Seat | Deck | Commander | Archetype | AI profile | Version (SHA-256) |
| --- | --- | --- | --- | --- | --- |
| 1 | Green Ramp | Ezuri, Renegade Leader | Ramp | Forge default | `cb545ee7c5cae13ecce3a10ffaab16d9f3d01cbc52ec698f83fa34ae18f22f8a` |
| 2 | Red Aggro | Krenko, Mob Boss | Aggro | Forge default | `e061729e12052512f5db503efd5455780aa5572ccf062149939d2fb1a79a1fda` |
| 3 | USS Farragut | U.S.S. Farragut, Bold Explorer | Colorless artifacts | Forge default | `75eae10ad3acbce9bfa98199700e044e7a1f9ad26a718f11057370266981ec31` |
| 4 | Azorius Control | Isperia, Supreme Judge | Control | Forge default | `5dbc7cafb6ea042ff94448d6c4ada903b9d0c7854f6b9a716055657a3f1cc73c` |

</details>

<details>
<summary>Goal deck telemetry by game</summary>

| Game | Result | First commander cast | Land plays / own turns | Combat damage taken |
| ---: | --- | --- | ---: | ---: |
| 1 | loss | No cast | 4 / 4 (of first 4) | 53 |
| 2 | win | Turn 36 | 4 / 4 (of first 4) | 47 |
| 3 | win | Turn 21 | 4 / 4 (of first 4) | 19 |
| 4 | loss | Turn 20 | 4 / 4 (of first 4) | 59 |
| 5 | loss | Turn 30 | 4 / 4 (of first 4) | 59 |
| 6 | loss | Turn 29 | 4 / 4 (of first 4) | 89 |
| 7 | win | Turn 26 | 3 / 4 (of first 4) | 26 |
| 8 | win | Turn 21 | 4 / 4 (of first 4) | 0 |
| 9 | win | Turn 23 | 4 / 4 (of first 4) | 14 |
| 10 | loss | Turn 26 | 3 / 4 (of first 4) | 57 |

</details>

<details>
<summary>Game results and logs</summary>

| Game | Seats | Seed | Status | Winner | Runtime (s) | Reason | Logs |
| ---: | --- | ---: | --- | --- | ---: | --- | --- |
| 1 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 42 | won | Red Aggro | 75.526 | — | [stdout](game-0001/simulation.stdout.log), [stderr](game-0001/simulation.stderr.log), [peak&#95;rss](game-0001/simulation.peak-rss-kib.txt) |
| 2 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 43 | won | USS Farragut | 36.029 | — | [stdout](game-0002/simulation.stdout.log), [stderr](game-0002/simulation.stderr.log), [peak&#95;rss](game-0002/simulation.peak-rss-kib.txt) |
| 3 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 44 | won | USS Farragut | 32.27 | — | [stdout](game-0003/simulation.stdout.log), [stderr](game-0003/simulation.stderr.log), [peak&#95;rss](game-0003/simulation.peak-rss-kib.txt) |
| 4 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 45 | won | Azorius Control | 40.986 | — | [stdout](game-0004/simulation.stdout.log), [stderr](game-0004/simulation.stderr.log), [peak&#95;rss](game-0004/simulation.peak-rss-kib.txt) |
| 5 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 46 | won | Azorius Control | 38.345 | — | [stdout](game-0005/simulation.stdout.log), [stderr](game-0005/simulation.stderr.log), [peak&#95;rss](game-0005/simulation.peak-rss-kib.txt) |
| 6 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 47 | won | Green Ramp | 41.001 | — | [stdout](game-0006/simulation.stdout.log), [stderr](game-0006/simulation.stderr.log), [peak&#95;rss](game-0006/simulation.peak-rss-kib.txt) |
| 7 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 48 | won | USS Farragut | 46.498 | — | [stdout](game-0007/simulation.stdout.log), [stderr](game-0007/simulation.stderr.log), [peak&#95;rss](game-0007/simulation.peak-rss-kib.txt) |
| 8 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 49 | won | USS Farragut | 50.575 | — | [stdout](game-0008/simulation.stdout.log), [stderr](game-0008/simulation.stderr.log), [peak&#95;rss](game-0008/simulation.peak-rss-kib.txt) |
| 9 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 50 | won | USS Farragut | 72.679 | — | [stdout](game-0009/simulation.stdout.log), [stderr](game-0009/simulation.stderr.log), [peak&#95;rss](game-0009/simulation.peak-rss-kib.txt) |
| 10 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 51 | won | Azorius Control | 63.044 | — | [stdout](game-0010/simulation.stdout.log), [stderr](game-0010/simulation.stderr.log), [peak&#95;rss](game-0010/simulation.peak-rss-kib.txt) |

</details>
