# Plan

Test whether replacing Erratic Portal with Scrap Trawler helps USS Farragut rebuild after a destructive wipe.

## Scope

- In: A one-card Farragut variant, hosted matched-seed batches on 52–61, a conditional 62–71 retest, and an archived comparison and recommendation.
- Out: Adopting a permanent deck change, changing the benchmark pod, and adding automated wipe telemetry.

## Action items

- [ ] Add the version B fixture and selectors while keeping the original Farragut fixture as A. Verify the exact card difference in tests.
- [ ] Document the comparison preset and verify the CLI, workflow dispatch choices, and local unit suite.
- [ ] Play ten games per version on seeds 52–61 in GitHub Actions with both lists in seat 3 and the same opponents and engine. Reconcile outcomes and telemetry with the source artifacts.
- [ ] Review destructive wipes in the gameplay logs. Compare artifacts recovered and replayed, mana sources and blockers restored, and damage through Farragut's second subsequent turn. Report eligible samples, including wipes that occurred in only one version.
- [ ] Run the same test on seeds 62–71 if the initial logs show improved recovery for B. Use the same assessment for those runs.
- [ ] Archive the verified hosted dashboard and a log-backed recommendation. Open the feature PR and complete review and required CI.

## Open questions

None.
