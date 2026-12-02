# MTG Commander Simulation Framework

A framework for running four-player Magic: The Gathering Commander games with Forge AI. Stage B verified a ten-game batch on GitHub-hosted Ubuntu and produced downloadable reports and logs. [Stage B hosted verification](docs/Stage-B-Verification.md)

Stage A passed on GitHub-hosted Ubuntu with Forge 2.0.16 and Temurin 17. Azorius Control won the four-player game with seed 42. [Hosted verification and evidence](docs/Stage-A-Feasibility.md#hosted-verification)

- [Project specification v0.1](PROJECT_SPEC.md)
- [Stage A feasibility review and smoke test plan](docs/Stage-A-Feasibility.md)
- [Stage C hosted verification](docs/Stage-C-Verification.md)
- [Phase 2 lineup verification](docs/Phase-2-Verification.md)
- [Phase 3 telemetry verification](docs/Phase-3-Verification.md)
- [Phase 4 Meren comparison verification](docs/Phase-4-Verification.md)
- [Phase 5 Meren strategy review](docs/Phase-5-Meren-Review.md)
- [Phase 6 Meren retest evidence](reports/runs/46505621240/attempt-1/recommendation.md)
- [Phase 7 USS Farragut pilot and log review](docs/Phase-7-Farragut-Review.md)
- [Phase 8 USS Farragut repeatability and Azorius loss review](reports/runs/46783543541/attempt-1/review.md)
- [Phase 9 USS Farragut Scrap Trawler trial](reports/runs/46982991824/attempt-1/recommendation.md)
- [Simulation run reports](reports/runs/README.md)

## Run a hosted Commander batch

1. Open **Actions → Commander batch simulation → Run workflow** in GitHub. Select **main**, choose a lineup, and enter a whole number from **1 to 10**. The defaults are `baseline` and 10 games. For **Goal deck seat**, choose `auto` or select a seat from **1 to 4**. Enter a nonnegative whole number for the starting seed or leave it at **42**. Each game increments the seed by one. The last seed must fit in a signed 64-bit integer (up to `9223372036854775807`).
2. Open the run and download its `commander-batch-<run-id>-attempt-<attempt>` artifact. Start with `batch/summary.md`. The artifact also contains the CSV, JSON, and raw logs.
3. Follow **Open the archive pull request** in the Actions run summary. Open the PR, review the report, and wait for **CI Verify** before merging. The merged copy lives at `reports/runs/<run-id>/attempt-<attempt>/summary.md` on `main`.
4. Use **Re-run all jobs** to repeat a batch. Download any artifact you want to keep before rerunning. The rerun uploads a new artifact and prepares its own summary branch.

The lineups use Green Ramp, Red Aggro, and Azorius Control in seats one, two, and four.

| Lineup | Seat three |
| --- | --- |
| `baseline` | Orzhov Midrange |
| `graveyard-recursion` | Golgari Graveyard Recursion, led by Meren of Clan Nel Toth |
| `spellslinger` | Mono-Blue Spellslinger, led by Talrand, Sky Summoner |
| `meren-extra-swamp` | Meren A/B version B, with one extra Swamp |
| `uss-farragut` | Colorless artifacts, led by U.S.S. Farragut, Bold Explorer |
| `uss-farragut-scrap-trawler` | USS Farragut A/B version B, with Scrap Trawler in place of Erratic Portal |

With `auto`, the dashboard highlights the deck in seat three for each alternate preset. The baseline opens with batch health and deck standings. Pick a seat to show that deck's win rate, record, pros and cons, and game-by-game results first. The takeaways show whether the deck led the lineup in wins and who won most often in its losses. They use completed games that included the goal deck. Expand **Game results and logs** to see who won each game and open its diagnostics.

**How the deck played** summarizes three metrics for the selected deck from completed games with usable Forge logs. Commander timing uses the game's turn number for the first logged cast. Early land plays count lands the deck played during its own first four turns. The batch median uses games where the deck reached its fourth turn. Combat damage taken counts damage Forge logged as combat damage to that player. Game-level details show the turns observed, games with no recorded cast, and unavailable data.

When Meren is the selected goal, **Meren recursion** reports logged end-step targets, the median first target turn, and matched resolutions. A battlefield return needs immediate evidence for the same card instance. Other resolved destinations remain unknown. The examples point to numbered lines in each game's stdout inside the simulation artifact.

For a failure, check the artifact's `run.txt` for rejected inputs, `forge-setup.log` for installation errors, or the batch summary and its log links for deck validation and gameplay failures. The archive job prepares a report branch whenever a summary exists, including after a failed game.

## Compare two deck versions

Dispatch both batches from the same revision with the same game count, goal seat, and starting seed. Enter `52` for both ten-game batches to cover seeds 52–61.

| Deck | Version A | Version B | Swap in B |
| --- | --- | --- | --- |
| Meren | `graveyard-recursion` | `meren-extra-swamp` | Rise from the Grave → Swamp |
| USS Farragut | `uss-farragut` | `uss-farragut-scrap-trawler` | Erratic Portal → Scrap Trawler |

Open **Actions → Compare Commander deck versions → Run workflow**, select **main**, and enter the two simulation run IDs and attempt numbers. Find the Markdown in the comparison artifact or use **Open the archive pull request** in the run summary. For local reports, use the same comparator on the two downloaded JSON files.

```bash
python3 -B -m scripts.compare_reports \
  --version-a version-a/batch/results.json \
  --version-b version-b/batch/results.json \
  --output comparison/summary.md
```

The comparison checks seat, opponent deck hashes, AI profiles, run settings, and seeds. Each metric shows the number of eligible matched pairs. First-cast timing requires an observed cast in both games, and early land plays require four own turns in both games. Missing, failed, and timed-out attempts are visible in the seed table. Use ten-game comparisons to identify patterns to retest.

## Verify repeatability with an A/A test

1. In **Actions → Commander verification → Run workflow**, select `repeatability` under **Hosted check to run**. Choose a lineup and starting seed. The defaults are `graveyard-recursion` and `52`. Two independent Ubuntu jobs each play ten games from the selected seed and highlight seat 3, including when you choose the baseline lineup.
2. Open the run summary or download the `forge-aa-<run-id>-attempt-<attempt>-report` artifact. The report shows pod winner agreement, goal-deck telemetry agreement, and the outcomes for each seed. The `-a` and `-b` artifacts contain each batch's JSON, CSV, and raw Forge logs.
3. Use **Re-run all jobs** for a fresh pair. The report excludes unavailable observations from the relevant agreement counts and shows failures and timeouts by seed. Differences between completed games measure repeatability.

Use this check to measure variation before interpreting a card swap or changing Forge, Java, or the game launcher. The fast **CI Verify** suite also compares a fixed report with itself to check zero differences and preserve missing metrics.

## Run the Stage A smoke test

1. In **Actions → Commander verification → Run workflow**, select `smoke` under **Hosted check to run**.
2. Open the run and download its `stage-a-evidence-<run-id>-attempt-<attempt>` artifact. Start with `evidence.json` for the four decks, seed, winner or failure reason, timing, and peak memory. The artifact also includes the Java version, setup diagnostics, and separate stdout and stderr logs for fixture validation and gameplay.

On failure, check `forge-setup.log` for download, checksum, or extraction errors. Check `fixture-validation.stderr.log` for unresolved cards or deck legality issues, and `simulation.stderr.log` and `simulation.stdout.log` for engine errors and timeouts. A draw is recorded and the smoke check requires a winner to pass.

The fast **CI Verify** job runs on pushes to `main` and every pull request targeting `main`, including docs-only changes. Use `bash -n scripts/setup_forge.sh` and `python3 -B -m unittest discover -s tests -v` for the same checks locally. Forge installation and gameplay run only through **Run workflow**.

## Run the batch CLI locally

On Ubuntu with Python 3.10+, Java 17, and GNU `/usr/bin/time`, run these commands from the repository root. The setup script verifies the pinned Forge archive.

```bash
work_dir=$(mktemp -d)
bash scripts/setup_forge.sh "$work_dir/forge"
python3 -B -m scripts.stage_b \
  --forge-dir "$work_dir/forge" --output-dir "$work_dir/batch" \
  --games 10 --seed 42 --lineup baseline
```

Use `--decks` with four paths for a custom lineup, and add `--goal-seat 1` through `--goal-seat 4` to highlight a deck in the dashboard. Each deck needs a distinct name, one commander, and 99 main-deck cards in Forge-native format. The CLI validates a snapshot of the decks and records their SHA-256 hashes. Seating follows input order, and each game increments the seed by one. The default Forge clock is 600 seconds, with a separate 720-second process deadline. Set them with `--game-clock-seconds` and `--process-deadline-seconds`.

- **`summary.md`** opens with the dashboard. Expand the details for run settings, deck versions, and raw log links.
- **`results.json`** contains structured results. Each game's `telemetry` is a list of records identified by seat, or `null` when unavailable. Within a telemetry record, a `null` first cast means Forge logged no matching cast. `meren_recursion` records observed Meren events by seat, with a `null` value when gameplay evidence is unavailable. **`results.csv`** has one row per attempt, with JSON-encoded seats and log paths.
- **`game-0001/`**, **`game-0002/`**, and later folders hold each game's stdout, stderr, and available peak memory measurements. Batch-level Java and deck-validation logs sit beside the reports.

Wins and genuine draws count as completed games. Timeouts and failures stay out of deck win rates. The CLI writes reports and exits with status 1 for a setup error, timeout, or failed game. Check the batch error and setup logs for preflight failures, and the per-game reason and logs for gameplay failures. Use a fresh output directory for each run.
