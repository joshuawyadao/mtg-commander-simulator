# Commander simulation dashboard

## Goal deck · Golgari Graveyard Recursion

Meren of Clan Nel Toth · Seat 3 · Graveyard recursion

| Win rate | Wins | Losses | Draws | Completed games |
| ---: | ---: | ---: | ---: | ---: |
| **20.0%** | **2** | 8 | 0 | 10 |

### Pros and cons

| Pros | Cons |
| --- | --- |
| Recorded **2** wins in this batch. | **Azorius Control** won **6 of 8** games the goal deck lost. |

### How the deck played

Telemetry from **10 of 10** completed games with the goal deck.

| Metric | Result | Games measured |
| --- | ---: | ---: |
| Commander cast | **10 of 10** games | 10 |
| First commander cast | **Turn 15.5 (median)** | 10 casts |
| Land plays in first 4 own turns | **4 plays (median)** | 10 with 4 turns |
| Combat damage taken | **41.5 damage** (median) | 10 |

### Meren recursion

Observed in **10 of 10** completed games with Meren.

| Logged target evidence | Result |
| --- | ---: |
| Games with targeted triggers | **10 of 10** observed |
| First targeted trigger (Forge game turn) | **Turn 20.5 (median)** across 10 games |
| Targets | **58** |
| Matched resolutions | **58** |
| Confirmed battlefield returns | **26** |
| Resolved, destination unknown | **32** |
| Resolution unconfirmed | **0** |

Forge's logs can leave the return destination unknown, including returns to hand.

#### Log examples

| Game · seed | Turn | Target | Observed result | Raw stdout lines |
| --- | ---: | --- | --- | --- |
| 1 · 52 | 51 | Sakura-Tribe Elder | Returned to battlefield | [stdout](game-0001/simulation.stdout.log) · L1576, L1577, L1578 |
| 2 · 53 | 10 | Sakura-Tribe Elder | Resolved, destination unknown | [stdout](game-0002/simulation.stdout.log) · L208, L209 |
| 3 · 54 | 24 | Timeless Witness | Resolved, destination unknown | [stdout](game-0003/simulation.stdout.log) · L572, L573 |

The workflow run under **Run settings and deck versions** provides the downloadable stdout.

### Game-by-game

🟥 `01 L` · 🟥 `02 L` · 🟩 `03 W` · 🟩 `04 W` · 🟥 `05 L` · 🟥 `06 L` · 🟥 `07 L` · 🟥 `08 L` · 🟥 `09 L` · 🟥 `10 L`

W win · L loss

## Batch health

| Completed / requested | Attempted | Draws | Timeouts | Failures | Wall time |
| ---: | ---: | ---: | ---: | ---: | ---: |
| **10 / 10** | 10 | 0 | 0 | 0 | 741.265 s |

## Deck standings

| Deck | Win rate | Wins | Losses | Draws | Completed |
| --- | --- | ---: | ---: | ---: | ---: |
| Azorius Control | `██████░░░░` 60.0% | 6 | 4 | 0 | 10 |
| Green Ramp | `██░░░░░░░░` 20.0% | 2 | 8 | 0 | 10 |
| **Golgari Graveyard Recursion** | `██░░░░░░░░` 20.0% | 2 | 8 | 0 | 10 |
| Red Aggro | `░░░░░░░░░░` 0.0% | 0 | 10 | 0 | 10 |

Win rate is wins divided by completed games.

<details>
<summary>Run settings and deck versions</summary>

- Started at: 2026-11-30T20:10:30.848992+00:00
- Run ID: 46503108096
- Attempt: 1
- Workflow URL: https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503108096
- Source commit: 938e5c5e6b7584ee72c18c4059e83fc3fa0d909f
- Lineup: graveyard-recursion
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
| 3 | Golgari Graveyard Recursion | Meren of Clan Nel Toth | Graveyard recursion | Forge default | `087865b6a6ae0474294818b01586400bccf5dae7c10289f4dfe0aacbf46baf2a` |
| 4 | Azorius Control | Isperia, Supreme Judge | Control | Forge default | `5dbc7cafb6ea042ff94448d6c4ada903b9d0c7854f6b9a716055657a3f1cc73c` |

</details>

<details>
<summary>Goal deck telemetry by game</summary>

| Game | Result | First commander cast | Land plays / own turns | Combat damage taken |
| ---: | --- | --- | ---: | ---: |
| 1 | loss | Turn 19 | 3 / 4 (of first 4) | 40 |
| 2 | loss | Turn 10 | 4 / 4 (of first 4) | 43 |
| 3 | win | Turn 12 | 4 / 4 (of first 4) | 16 |
| 4 | win | Turn 35 | 2 / 4 (of first 4) | 15 |
| 5 | loss | Turn 16 | 4 / 4 (of first 4) | 56 |
| 6 | loss | Turn 15 | 4 / 4 (of first 4) | 30 |
| 7 | loss | Turn 9 | 4 / 4 (of first 4) | 60 |
| 8 | loss | Turn 20 | 4 / 4 (of first 4) | 37 |
| 9 | loss | Turn 9 | 4 / 4 (of first 4) | 68 |
| 10 | loss | Turn 16 | 4 / 4 (of first 4) | 53 |

</details>

<details>
<summary>Game results and logs</summary>

| Game | Seats | Seed | Status | Winner | Runtime (s) | Reason | Logs |
| ---: | --- | ---: | --- | --- | ---: | --- | --- |
| 1 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 52 | won | Azorius Control | 181.261 | — | [stdout](game-0001/simulation.stdout.log), [stderr](game-0001/simulation.stderr.log), [peak&#95;rss](game-0001/simulation.peak-rss-kib.txt) |
| 2 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 53 | won | Azorius Control | 29.914 | — | [stdout](game-0002/simulation.stdout.log), [stderr](game-0002/simulation.stderr.log), [peak&#95;rss](game-0002/simulation.peak-rss-kib.txt) |
| 3 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 54 | won | Golgari Graveyard Recursion | 103.747 | — | [stdout](game-0003/simulation.stdout.log), [stderr](game-0003/simulation.stderr.log), [peak&#95;rss](game-0003/simulation.peak-rss-kib.txt) |
| 4 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 55 | won | Golgari Graveyard Recursion | 31.848 | — | [stdout](game-0004/simulation.stdout.log), [stderr](game-0004/simulation.stderr.log), [peak&#95;rss](game-0004/simulation.peak-rss-kib.txt) |
| 5 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 56 | won | Azorius Control | 42.294 | — | [stdout](game-0005/simulation.stdout.log), [stderr](game-0005/simulation.stderr.log), [peak&#95;rss](game-0005/simulation.peak-rss-kib.txt) |
| 6 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 57 | won | Azorius Control | 27.269 | — | [stdout](game-0006/simulation.stdout.log), [stderr](game-0006/simulation.stderr.log), [peak&#95;rss](game-0006/simulation.peak-rss-kib.txt) |
| 7 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 58 | won | Green Ramp | 54.112 | — | [stdout](game-0007/simulation.stdout.log), [stderr](game-0007/simulation.stderr.log), [peak&#95;rss](game-0007/simulation.peak-rss-kib.txt) |
| 8 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 59 | won | Azorius Control | 153.002 | — | [stdout](game-0008/simulation.stdout.log), [stderr](game-0008/simulation.stderr.log), [peak&#95;rss](game-0008/simulation.peak-rss-kib.txt) |
| 9 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 60 | won | Green Ramp | 56.144 | — | [stdout](game-0009/simulation.stdout.log), [stderr](game-0009/simulation.stderr.log), [peak&#95;rss](game-0009/simulation.peak-rss-kib.txt) |
| 10 | Green Ramp, Red Aggro, Golgari Graveyard Recursion, Azorius Control | 61 | won | Azorius Control | 55.911 | — | [stdout](game-0010/simulation.stdout.log), [stderr](game-0010/simulation.stderr.log), [peak&#95;rss](game-0010/simulation.peak-rss-kib.txt) |

</details>
