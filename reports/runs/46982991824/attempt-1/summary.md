# Commander A/B simulation dashboard

**A · USS Farragut** · U.S.S. Farragut, Bold Explorer · seat 3 · [Run 46980872480](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980872480) · attempt 1

**B · USS Farragut (Scrap Trawler)** · U.S.S. Farragut, Bold Explorer · seat 3 · [Run 46980876045](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980876045) · attempt 1

**10 / 10 matched seeds completed in both versions.** Each metric uses eligible matched pairs. B − A shows the observed difference.

## Scorecard

| Goal deck metric | A · baseline | B · card swap | B − A | Paired sample |
| --- | ---: | ---: | ---: | ---: |
| Win rate | **50%** | **50%** | +0 pp | 10 pairs |
| Commander cast rate | **60%** | **90%** | +30 pp | 10 pairs |
| Median first cast | **Turn 24** | **Turn 34** | +10 turns | 5 pairs |
| Median early land plays | **4 plays** | **4 plays** | +0 plays | 10 pairs |
| Median combat damage taken | **34 damage** | **28 damage** | -6 damage | 10 pairs |

## Matched seed outcomes

🟩 Win · 🟥 Loss · 🟨 Draw · ⚠️ Failed · ⏱️ Timeout · ⬜ Missing

| Seed | A · baseline | B · card swap |
| ---: | --- | --- |
| 52 | 🟩 Win | 🟩 Win |
| 53 | 🟥 Loss | 🟥 Loss |
| 54 | 🟥 Loss | 🟥 Loss |
| 55 | 🟥 Loss | 🟥 Loss |
| 56 | 🟩 Win | 🟩 Win |
| 57 | 🟥 Loss | 🟩 Win |
| 58 | 🟩 Win | 🟩 Win |
| 59 | 🟩 Win | 🟥 Loss |
| 60 | 🟩 Win | 🟥 Loss |
| 61 | 🟥 Loss | 🟩 Win |

<details>
<summary>How to read the scorecard</summary>

A matched pair uses the same seed and completes in both versions (win or draw). Failed, timed out, or missing games appear above but do not enter paired metrics. Win rate counts goal deck wins among paired completed games; a draw is not a win. Commander cast rate counts games with an observed cast among pairs with telemetry in both versions. First cast medians include pairs with a cast observed in both versions. Early land play medians include pairs with all four early own turns observed in both versions. Combat damage medians include pairs with telemetry in both versions. Each row's sample is the number of pairs eligible for that specific metric. **No cast** means a completed game had telemetry but no commander cast; **Unavailable** means telemetry was missing; **0** is a measured zero. Percent deltas use percentage points (pp).

</details>

<details>
<summary>Game details and exclusions</summary>

| Seed | A result · winner | B result · winner | A first cast | B first cast | A early lands | B early lands | A damage | B damage | Reason / exclusion |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| 52 | 🟩 Win · USS Farragut | 🟩 Win · USS Farragut (Scrap Trawler) | Turn 31 | Turn 51 | 4 / 4 own turns | 4 / 4 own turns | 35 | 1 | — |
| 53 | 🟥 Loss · Azorius Control | 🟥 Loss · Red Aggro | Turn 22 | Turn 34 | 4 / 4 own turns | 4 / 4 own turns | 43 | 44 | — |
| 54 | 🟥 Loss · Red Aggro | 🟥 Loss · Red Aggro | No cast | Turn 53 | 3 / 4 own turns | 2 / 4 own turns | 48 | 46 | — |
| 55 | 🟥 Loss · Green Ramp | 🟥 Loss · Azorius Control | No cast | Turn 19 | 4 / 4 own turns | 4 / 4 own turns | 43 | 40 | — |
| 56 | 🟩 Win · USS Farragut | 🟩 Win · USS Farragut (Scrap Trawler) | Turn 28 | Turn 24 | 3 / 4 own turns | 3 / 4 own turns | 29 | 9 | — |
| 57 | 🟥 Loss · Green Ramp | 🟩 Win · USS Farragut (Scrap Trawler) | No cast | Turn 33 | 4 / 4 own turns | 4 / 4 own turns | 33 | 16 | — |
| 58 | 🟩 Win · USS Farragut | 🟩 Win · USS Farragut (Scrap Trawler) | No cast | Turn 43 | 3 / 4 own turns | 3 / 4 own turns | 14 | 0 | — |
| 59 | 🟩 Win · USS Farragut | 🟥 Loss · Green Ramp | Turn 24 | Turn 28 | 4 / 4 own turns | 4 / 4 own turns | 9 | 47 | — |
| 60 | 🟩 Win · USS Farragut | 🟥 Loss · Green Ramp | Turn 25 | No cast | 3 / 4 own turns | 4 / 4 own turns | 26 | 81 | — |
| 61 | 🟥 Loss · Azorius Control | 🟩 Win · USS Farragut (Scrap Trawler) | Turn 24 | Turn 38 | 4 / 4 own turns | 4 / 4 own turns | 83 | 8 | — |

</details>

<details>
<summary>Sources, deck versions, and shared settings</summary>

- A: [Run 46980872480](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980872480), attempt 1; goal deck SHA-256 `75eae10ad3acbce9bfa98199700e044e7a1f9ad26a718f11057370266981ec31`
- B: [Run 46980876045](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46980876045), attempt 1; goal deck SHA-256 `24377573a1041c68f70c50ed67d009e0395379248907075c17d1d4991918ae9a`
- Seed range: 52 through 61
- Forge: 2.0.16; Java: OpenJDK Runtime Environment Temurin-17.0.21+9 (build 17.0.21+9)
- Source commit: 45c27bb4b2baf1c9c8c26b01adcee022aa2cea1e
- AI profile: Forge default
- Game clock: 600 s; process deadline: 720 s

| Opponent seat | Deck | SHA-256 |
| ---: | --- | --- |
| 1 | Green Ramp | `cb545ee7c5cae13ecce3a10ffaab16d9f3d01cbc52ec698f83fa34ae18f22f8a` |
| 2 | Red Aggro | `e061729e12052512f5db503efd5455780aa5572ccf062149939d2fb1a79a1fda` |
| 4 | Azorius Control | `5dbc7cafb6ea042ff94448d6c4ada903b9d0c7854f6b9a716055657a3f1cc73c` |

</details>
