
## Block 4 log (verification infrastructure)
- Added `tests/canonical-integrity-{manifest,links,constants,data}.test.mjs`, `tests/fixtures/{canonical-manifest,constants-register}.json`, `tools/integrity/{generate_manifest.py,mutation_harness.py,mutations.json}`.
- F-008: kit availability is now derived from catalogue codes per kit era (missing archetype, no code, or unavailable in era all fail); non-vacuity test proves the check can fail. The older `unavailableInEra`-only step in `automated-assurance.yml` is left in place (additive).
- Mutation results (disposable copy, tree reset to HEAD each time, change asserted): 12 of 12 real mutations caught; control (blank line) not caught; control with absent text reported NOT APPLIED.
- Limits: the gates detect deletion, truncation, heading loss, constant drift and broken references. They do not prove the rules are complete or balanced.
