# Commander A/B simulation dashboard

**A · Golgari Graveyard Recursion** · Meren of Clan Nel Toth · seat 3 · [Run 46503108096](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503108096) · attempt 1

**B · Golgari Graveyard Recursion (extra Swamp)** · Meren of Clan Nel Toth · seat 3 · [Run 46503116098](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503116098) · attempt 1

**10 / 10 matched seeds completed in both versions.** Each metric uses eligible matched pairs. B − A shows the observed difference.

## Scorecard

| Goal deck metric | A · baseline | B · card swap | B − A | Paired sample |
| --- | ---: | ---: | ---: | ---: |
| Win rate | **20%** | **30%** | +10 pp | 10 pairs |
| Commander cast rate | **100%** | **100%** | +0 pp | 10 pairs |
| Median first cast | **Turn 15.5** | **Turn 14** | -1.5 turns | 10 pairs |
| Median early land plays | **4 plays** | **4 plays** | +0 plays | 10 pairs |
| Median combat damage taken | **41.5 damage** | **41.5 damage** | +0 damage | 10 pairs |

## Matched seed outcomes

🟩 Win · 🟥 Loss · 🟨 Draw · ⚠️ Failed · ⏱️ Timeout · ⬜ Missing

| Seed | A · baseline | B · card swap |
| ---: | --- | --- |
| 52 | 🟥 Loss | 🟩 Win |
| 53 | 🟥 Loss | 🟥 Loss |
| 54 | 🟩 Win | 🟥 Loss |
| 55 | 🟩 Win | 🟥 Loss |
| 56 | 🟥 Loss | 🟩 Win |
| 57 | 🟥 Loss | 🟥 Loss |
| 58 | 🟥 Loss | 🟥 Loss |
| 59 | 🟥 Loss | 🟩 Win |
| 60 | 🟥 Loss | 🟥 Loss |
| 61 | 🟥 Loss | 🟥 Loss |

<details>
<summary>How to read the scorecard</summary>

A matched pair uses the same seed and completes in both versions (win or draw). Failed, timed out, or missing games appear above but do not enter paired metrics. Win rate counts goal deck wins among paired completed games; a draw is not a win. Commander cast rate counts games with an observed cast among pairs with telemetry in both versions. First cast medians include pairs with a cast observed in both versions. Early land play medians include pairs with all four early own turns observed in both versions. Combat damage medians include pairs with telemetry in both versions. Each row's sample is the number of pairs eligible for that specific metric. **No cast** means a completed game had telemetry but no commander cast; **Unavailable** means telemetry was missing; **0** is a measured zero. Percent deltas use percentage points (pp).

</details>

<details>
<summary>Game details and exclusions</summary>

| Seed | A result · winner | B result · winner | A first cast | B first cast | A early lands | B early lands | A damage | B damage | Reason / exclusion |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| 52 | 🟥 Loss · Azorius Control | 🟩 Win · Golgari Graveyard Recursion (extra Swamp) | Turn 19 | Turn 23 | 3 / 4 own turns | 3 / 4 own turns | 40 | 29 | — |
| 53 | 🟥 Loss · Azorius Control | 🟥 Loss · Azorius Control | Turn 10 | Turn 10 | 4 / 4 own turns | 4 / 4 own turns | 43 | 51 | — |
| 54 | 🟩 Win · Golgari Graveyard Recursion | 🟥 Loss · Azorius Control | Turn 12 | Turn 12 | 4 / 4 own turns | 4 / 4 own turns | 16 | 42 | — |
| 55 | 🟩 Win · Golgari Graveyard Recursion | 🟥 Loss · Green Ramp | Turn 35 | Turn 19 | 2 / 4 own turns | 2 / 4 own turns | 15 | 61 | — |
| 56 | 🟥 Loss · Azorius Control | 🟩 Win · Golgari Graveyard Recursion (extra Swamp) | Turn 16 | Turn 12 | 4 / 4 own turns | 4 / 4 own turns | 56 | 29 | — |
| 57 | 🟥 Loss · Azorius Control | 🟥 Loss · Red Aggro | Turn 15 | Turn 11 | 4 / 4 own turns | 4 / 4 own turns | 30 | 0 | — |
| 58 | 🟥 Loss · Green Ramp | 🟥 Loss · Red Aggro | Turn 9 | Turn 9 | 4 / 4 own turns | 4 / 4 own turns | 60 | 41 | — |
| 59 | 🟥 Loss · Azorius Control | 🟩 Win · Golgari Graveyard Recursion (extra Swamp) | Turn 20 | Turn 32 | 4 / 4 own turns | 3 / 4 own turns | 37 | 0 | — |
| 60 | 🟥 Loss · Green Ramp | 🟥 Loss · Green Ramp | Turn 9 | Turn 25 | 4 / 4 own turns | 4 / 4 own turns | 68 | 182 | — |
| 61 | 🟥 Loss · Azorius Control | 🟥 Loss · Green Ramp | Turn 16 | Turn 16 | 4 / 4 own turns | 3 / 4 own turns | 53 | 50 | — |

</details>

<details>
<summary>Sources, deck versions, and shared settings</summary>

- A: [Run 46503108096](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503108096), attempt 1; goal deck SHA-256 `087865b6a6ae0474294818b01586400bccf5dae7c10289f4dfe0aacbf46baf2a`
- B: [Run 46503116098](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46503116098), attempt 1; goal deck SHA-256 `d731932ba16f6ef4799f59b4857c6e187720ed28bb0d83446199ecf433008bd1`
- Seed range: 52 through 61
- Forge: 2.0.16; Java: OpenJDK Runtime Environment Temurin-17.0.21+9 (build 17.0.21+9)
- Source commit: 938e5c5e6b7584ee72c18c4059e83fc3fa0d909f
- AI profile: Forge default
- Game clock: 600 s; process deadline: 720 s

| Opponent seat | Deck | SHA-256 |
| ---: | --- | --- |
| 1 | Green Ramp | `cb545ee7c5cae13ecce3a10ffaab16d9f3d01cbc52ec698f83fa34ae18f22f8a` |
| 2 | Red Aggro | `e061729e12052512f5db503efd5455780aa5572ccf062149939d2fb1a79a1fda` |
| 4 | Azorius Control | `5dbc7cafb6ea042ff94448d6c4ada903b9d0c7854f6b9a716055657a3f1cc73c` |

</details>
