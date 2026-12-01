# Plan

Verify the Commander comparison pipeline with an exact self-comparison in CI and measure Forge repeatability with two independent hosted batches before interpreting the Meren swap.

## Scope

- In: A/A regression coverage, a manual hosted verification mode, a seed-by-seed repeatability report, and a hosted trial of the original Meren list on seeds 52–61.
- Out: Decklist changes, new A/B batches, and a final deck recommendation.

## Action items

- [x] Add a fixed-report self-comparison to the fast CI tests and cover the hosted report's agreement, exclusions, and identical-deck validation.
- [x] Add a manual verification mode that runs two independent Forge batches from one revision and uploads both batches and their paired report.
- [x] Document the workflow in the README and defer the interpretation in the prior Meren recommendation until repeatability has been measured.
- [x] Run the targeted tests, full `unittest` suite, shell syntax, and workflow validation.
- [x] Push the implementation and run both hosted batches using the original Meren deck in seat 3 and seeds 52–61. [Hosted A/A run](https://github.com/joshuawyadao/mtg-commander-simulator/actions/runs/46507357879)
- [x] Check the hosted report against its inputs and record the observed agreement with the Meren evidence. [Retest evidence](../reports/runs/46505621240/attempt-1/recommendation.md#hosted-aa-repeatability)

## Open questions

None.
