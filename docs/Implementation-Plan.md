# Plan

Expose a starting seed in manual Commander batches and use it to retest the Meren swap on a fresh set of matched seeds.

## Scope

- In: Starting-seed input and validation, hosted runs of both existing Meren presets on seeds 52–61, the checked comparison archive, and a Markdown recommendation.
- Out: Decklist edits, new optimization automation, and changes to prior archives.

## Action items

- [x] Add and document the hosted starting-seed input with the existing default and seed range.
- [x] Test the batch runner's seed boundaries and forwarded starting seed. Validate the workflow before hosted trials.
- [x] Verify both Meren presets on seeds 52–61 against their raw outcomes, deck hashes, and common settings.
- [x] Generate the comparison on GitHub Actions and confirm the archived Markdown matches its artifact.
- [x] Archive a recommendation with the swap, matching samples, gameplay and recursion evidence, tradeoffs, and a human decision point. [Phase 6 evidence](../reports/runs/46505621240/attempt-1/recommendation.md)

GitHub tracks the feature PR's required CI and review.

## Open questions

None.
