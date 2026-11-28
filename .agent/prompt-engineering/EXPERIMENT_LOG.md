# Prompt Engineering Experiment Log

Entries are append-only. Promotions to validated memory require repeated
evidence and known limitations.

## PELS-2026-11-29-DEBUG

- Status: TESTED
- Task: Verify repository skill synchronization and scripts.
- Modification: Candidate prompt required syntax compilation, copy validation,
  focused unit tests, and exact output.
- Result: `py_compile` passed; all skill copies were valid; 4 tests passed.
- Score: 96/100.
- Limitations: No host application smoke test was available.

## PELS-2026-11-29-RESEARCH

- Status: TESTED
- Task: Verify Copilot, OpenCode, and Hermes skill discovery contracts.
- Sources: Primary host documentation pages listed in the PELS exercise
  evaluation file.
- Result: Project and global discovery locations were identified for all three
  hosts.
- Score: 93/100.
- Limitations: Runtime discovery in each desktop was not tested.

## PELS-2026-11-29-STRUCTURED

- Status: TESTED
- Task: Extract skill frontmatter into a JSON object.
- Modification: Fixed fields and direct source parsing were required.
- Result: A parseable JSON object was produced for name, description, license,
  compatibility, and skill file.
- Score: 99/100.
- Limitations: Independent parser verification must be added before promotion.

