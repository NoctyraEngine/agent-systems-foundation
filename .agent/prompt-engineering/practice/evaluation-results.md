# PELS First Exercise Evaluation Results

## Exercise 1 — Debugging

- Date: 2026-11-29
- Prompt approach: Specify reproduction, run syntax/validation checks, execute focused tests, report exact evidence.
- Result: `py_compile` passed; skill copy validation passed; 4 unit tests passed.
- Score: 96/100.
- What worked: Scope reduction, real commands, independent tests, exact pass output.
- What failed: No runtime host smoke tests were available.
- Status: Tested; repeat required before validation.

## Exercise 2 — Research

- Date: 2026-11-29
- Sources: OpenCode Skills docs, GitHub Copilot Agent Skills docs, Hermes Skills System docs.
- Result: Verified host discovery locations and skill formats.
- Score: 93/100.
- What worked: Primary sources, bounded question, separate project/global locations.
- What failed: Desktop-runtime discovery was not tested.
- Status: Tested; repeat required before validation.

## Exercise 3 — Structured Output

- Date: 2026-11-29
- Prompt approach: Define JSON fields, read the source frontmatter, emit only contract data.
- Result: Returned a parseable JSON object with name, description, license, compatibility, and skill file.
- Score: 99/100.
- What worked: Fixed fields, direct source parsing, no speculative fields.
- What failed: No independent JSON parser was run in the first pass.
- Status: Tested; repeat with an independent parser before validation.

