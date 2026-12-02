# Plan

Make the hosted Commander repeatability check reusable and use two independent USS Farragut batches to investigate how it loses to Azorius Control.

## Scope

- In: A/A lineup and starting-seed inputs, the hosted Farragut check on seeds 52–61, a Git-tracked repeatability dashboard, and a review of board-wipe recovery in the available Azorius losses.
- Out: Decklist edits, balance changes, and new gameplay telemetry.

## Action items

- [x] Add lineup and starting-seed inputs to Commander verification with existing Meren defaults and a fixed ten-game batch in each matrix leg.
- [x] Keep the A/A dashboard focused on available telemetry for the selected commander. Test non-Meren and existing Meren reports.
- [x] Document dispatch defaults and run targeted tests, the full Python suite, workflow checks, and diff validation.
- [x] Verify both ten-game Farragut batches on seeds 52–61 against the original logs and deck hashes. [Hosted run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46783543541)
- [x] Archive the hosted A/A Markdown and verify the committed copy against the artifact. [Dashboard](../reports/runs/46783543541/attempt-1/summary.md)
- [x] Review the Azorius losses and record a recovery-focused candidate for a later A/B test. [Log review](../reports/runs/46783543541/attempt-1/review.md)

GitHub tracks the feature PR's required CI and review.

## Open questions

None.
