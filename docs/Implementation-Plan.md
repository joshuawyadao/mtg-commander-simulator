# Plan

Make the hosted Commander repeatability check reusable and use two independent USS Farragut batches to investigate how it loses to Azorius Control.

## Scope

- In: A/A lineup and starting-seed inputs, the hosted Farragut check on seeds 52–61, a Git-tracked repeatability dashboard, and a review of board-wipe recovery in the available Azorius losses.
- Out: Decklist edits, balance changes, and new gameplay telemetry.

## Action items

- [ ] Add lineup and starting-seed inputs to Commander verification with existing Meren defaults and a fixed ten-game batch in each matrix leg.
- [ ] Keep the A/A dashboard focused on available telemetry for the selected commander. Test non-Meren and existing Meren reports.
- [ ] Document dispatch defaults and run targeted tests, the full Python suite, workflow checks, and diff validation.
- [ ] Run and verify both ten-game Farragut batches on seeds 52–61. Cross-check outcomes, deck hashes, and telemetry against the raw logs.
- [ ] Archive the hosted A/A Markdown and verify the committed copy against the artifact.
- [ ] Review the Azorius losses for board wipes, Farragut's subsequent plays, and the paths to elimination. Record whether a recovery-focused A/B test is warranted.
- [ ] Open the PR with the evidence and complete review and required CI.

## Open questions

None.
