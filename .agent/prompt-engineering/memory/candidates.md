# Candidate Prompt Techniques

No techniques are initially promoted. Add entries only from real experiments,
with status, intended use, evidence, test conditions, limitations, and
confidence.

## Evidence-first verification

- Status: INCOMPLETE; one-run summary only
- Intended use: Debugging and code verification.
- Reported benefit: Identified pass/fail results without unsupported success claims.
- Evidence: PELS-2026-11-29-DEBUG.
- Test conditions: Windows PowerShell, Python 3.10 launcher, current repository.
- Limitations: One-exercise summary only; raw command output and test names
  were not retained, and host smoke tests were unavailable.
- Confidence: Low.
- Repeat required: Yes.

## Source-bounded research matrix

- Status: INCOMPLETE; one-run summary only
- Intended use: Cross-host compatibility research.
- Reported benefit: Kept conclusions tied to primary documentation and
  separate verified facts from runtime limitations.
- Evidence: PELS-2026-11-29-RESEARCH.
- Test conditions: Three primary host documentation pages on 2026-11-29.
- Limitations: Source URLs and access dates were not retained; desktop runtime
  discovery remains unverified.
- Confidence: Low.
- Repeat required: Yes.

## Fixed-field structured extraction

- Status: INCOMPLETE; one-run summary only
- Intended use: Frontmatter and machine-readable result generation.
- Reported benefit: Produced a limited JSON contract without speculative fields.
- Evidence: PELS-2026-11-29-STRUCTURED.
- Test conditions: Python parsing of the local `SKILL.md` frontmatter.
- Limitations: The first-pass output was not retained and independent JSON
  parsing was not recorded; repeat with independent parsing before promotion.
- Confidence: Low.
- Repeat required: Yes.
