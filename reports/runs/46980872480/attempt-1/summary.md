# Commander simulation dashboard

## Goal deck · USS Farragut

U.S.S. Farragut, Bold Explorer · Seat 3 · Colorless artifacts

| Win rate | Wins | Losses | Draws | Completed games |
| ---: | ---: | ---: | ---: | ---: |
| **50.0%** | **5** | 5 | 0 | 10 |

### Pros and cons

| Pros | Cons |
| --- | --- |
| Led the lineup with **5** wins. | **Azorius Control, Green Ramp** tied for the most wins in goal-deck losses (**2 each**). |

### How the deck played

Telemetry from **10 of 10** completed games with the goal deck.

| Metric | Result | Games measured |
| --- | ---: | ---: |
| Commander cast | **6 of 10** games | 10 |
| First commander cast | **Turn 24.5 (median)** | 6 casts |
| Land plays in first 4 own turns | **4 plays (median)** | 10 with 4 turns |
| Combat damage taken | **34 damage** (median) | 10 |

### Game-by-game

🟩 `01 W` · 🟥 `02 L` · 🟥 `03 L` · 🟥 `04 L` · 🟩 `05 W` · 🟥 `06 L` · 🟩 `07 W` · 🟩 `08 W` · 🟩 `09 W` · 🟥 `10 L`

W win · L loss

## Batch health

| Completed / requested | Attempted | Draws | Timeouts | Failures | Wall time |
| ---: | ---: | ---: | ---: | ---: | ---: |
| **10 / 10** | 10 | 0 | 0 | 0 | 379.595 s |

## Deck standings

| Deck | Win rate | Wins | Losses | Draws | Completed |
| --- | --- | ---: | ---: | ---: | ---: |
| **USS Farragut** | `█████░░░░░` 50.0% | 5 | 5 | 0 | 10 |
| Green Ramp | `██░░░░░░░░` 20.0% | 2 | 8 | 0 | 10 |
| Azorius Control | `██░░░░░░░░` 20.0% | 2 | 8 | 0 | 10 |
| Red Aggro | `█░░░░░░░░░` 10.0% | 1 | 9 | 0 | 10 |

Win rate is wins divided by completed games.

<details>
<summary>Run settings and deck versions</summary>

- Started at: 2026-12-02T22:03:41.892910+00:00
- Run ID: 46980872480
- Attempt: 1
- Workflow URL: https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980872480
- Source commit: 45c27bb4b2baf1c9c8c26b01adcee022aa2cea1e
- Lineup: uss-farragut
- Goal seat: 3
- Forge version: 2.0.16
- Java version: OpenJDK Runtime Environment Temurin-17.0.21+9 (build 17.0.21+9)
- Base seed: 52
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
| 1 | win | Turn 31 | 4 / 4 (of first 4) | 35 |
| 2 | loss | Turn 22 | 4 / 4 (of first 4) | 43 |
| 3 | loss | No cast | 3 / 4 (of first 4) | 48 |
| 4 | loss | No cast | 4 / 4 (of first 4) | 43 |
| 5 | win | Turn 28 | 3 / 4 (of first 4) | 29 |
| 6 | loss | No cast | 4 / 4 (of first 4) | 33 |
| 7 | win | No cast | 3 / 4 (of first 4) | 14 |
| 8 | win | Turn 24 | 4 / 4 (of first 4) | 9 |
| 9 | win | Turn 25 | 3 / 4 (of first 4) | 26 |
| 10 | loss | Turn 24 | 4 / 4 (of first 4) | 83 |

</details>

<details>
<summary>Game results and logs</summary>

| Game | Seats | Seed | Status | Winner | Runtime (s) | Reason | Logs |
| ---: | --- | ---: | --- | --- | ---: | --- | --- |
| 1 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 52 | won | USS Farragut | 41.729 | — | [stdout](game-0001/simulation.stdout.log), [stderr](game-0001/simulation.stderr.log), [peak&#95;rss](game-0001/simulation.peak-rss-kib.txt) |
| 2 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 53 | won | Azorius Control | 24.111 | — | [stdout](game-0002/simulation.stdout.log), [stderr](game-0002/simulation.stderr.log), [peak&#95;rss](game-0002/simulation.peak-rss-kib.txt) |
| 3 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 54 | won | Red Aggro | 48.823 | — | [stdout](game-0003/simulation.stdout.log), [stderr](game-0003/simulation.stderr.log), [peak&#95;rss](game-0003/simulation.peak-rss-kib.txt) |
| 4 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 55 | won | Green Ramp | 23.684 | — | [stdout](game-0004/simulation.stdout.log), [stderr](game-0004/simulation.stderr.log), [peak&#95;rss](game-0004/simulation.peak-rss-kib.txt) |
| 5 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 56 | won | USS Farragut | 76.179 | — | [stdout](game-0005/simulation.stdout.log), [stderr](game-0005/simulation.stderr.log), [peak&#95;rss](game-0005/simulation.peak-rss-kib.txt) |
| 6 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 57 | won | Green Ramp | 28.961 | — | [stdout](game-0006/simulation.stdout.log), [stderr](game-0006/simulation.stderr.log), [peak&#95;rss](game-0006/simulation.peak-rss-kib.txt) |
| 7 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 58 | won | USS Farragut | 33.841 | — | [stdout](game-0007/simulation.stdout.log), [stderr](game-0007/simulation.stderr.log), [peak&#95;rss](game-0007/simulation.peak-rss-kib.txt) |
| 8 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 59 | won | USS Farragut | 36.936 | — | [stdout](game-0008/simulation.stdout.log), [stderr](game-0008/simulation.stderr.log), [peak&#95;rss](game-0008/simulation.peak-rss-kib.txt) |
| 9 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 60 | won | USS Farragut | 21.459 | — | [stdout](game-0009/simulation.stdout.log), [stderr](game-0009/simulation.stderr.log), [peak&#95;rss](game-0009/simulation.peak-rss-kib.txt) |
| 10 | Green Ramp, Red Aggro, USS Farragut, Azorius Control | 61 | won | Azorius Control | 38.426 | — | [stdout](game-0010/simulation.stdout.log), [stderr](game-0010/simulation.stderr.log), [peak&#95;rss](game-0010/simulation.peak-rss-kib.txt) |

</details>
