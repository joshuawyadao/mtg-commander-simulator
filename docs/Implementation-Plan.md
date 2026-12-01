# Plan

Validate the selected USS Farragut list and use the existing Commander workflows to establish its first hosted baseline.

## Scope

- In: The [public USS Farragut list](https://moxfield.com/decks/ip-iEGt58UaxqgzGcgHkxA), legality and Bracket 2 review, a hosted smoke game and ten-game batch, the archived dashboard, two hand-reviewed logs, and the feature PR.
- Out: Card substitutions, custom strategy metrics, and changes to the benchmark opponents.

## Action items

- [ ] Verify the exported commander and 99 main-deck cards against the converted Forge file and record the snapshot source.
- [ ] Validate card resolution and Commander legality in pinned Forge. Review Bracket 2 fit against Wizards' current guidance and document any discrepancies.
- [ ] Add the Farragut preset to the batch runner and Actions selector. Default the goal to seat 3 against the existing ramp, aggro, and control decks. Update the README and project spec.
- [ ] Extend preset coverage in `tests/test_stage_b.py` and run the unit suite, workflow shell syntax, and diff checks.
- [ ] Run one hosted smoke game on seed 42. Confirm the expected deck hashes, seat assignments, and terminal result before dispatching the ten-game batch on seeds 42–51.
- [ ] Verify all ten outcomes against Forge logs, confirm the Git-tracked dashboard matches the uploaded Markdown, and archive it.
- [ ] Hand-review two batch logs for Farragut's casting, artifact development, and combat or other finishes. Record numbered evidence and any limits on interpreting the logs.
- [ ] Push the verified branch, open the PR, and complete review and required CI.

## Open questions

None.
