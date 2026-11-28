# Candidate Prompt Techniques

No techniques are initially promoted. Add entries only from real experiments,
with status, intended use, evidence, test conditions, limitations, and
confidence.

## Evidence-first verification

- Status: TESTED
- Intended use: Debugging and code verification.
- Observed benefit: Identified pass/fail results without unsupported success claims.
- Evidence: PELS-2026-11-29-DEBUG.
- Test conditions: Windows PowerShell, Python 3.10 launcher, current repository.
- Limitations: One exercise; host smoke tests unavailable.
- Confidence: Medium.
- Repeat required: Yes.

## Source-bounded research matrix

- Status: TESTED
- Intended use: Cross-host compatibility research.
- Observed benefit: Kept conclusions tied to primary documentation and
  separate verified facts from runtime limitations.
- Evidence: PELS-2026-11-29-RESEARCH.
- Test conditions: Three primary host documentation pages on 2026-11-29.
- Limitations: Desktop runtime discovery remains unverified.
- Confidence: Medium.
- Repeat required: Yes.

## Fixed-field structured extraction

- Status: TESTED
- Intended use: Frontmatter and machine-readable result generation.
- Observed benefit: Produced a limited JSON contract without speculative fields.
- Evidence: PELS-2026-11-29-STRUCTURED.
- Test conditions: Python parsing of the local `SKILL.md` frontmatter.
- Limitations: Independent JSON parsing passed; repeated fixtures are pending.
- Confidence: Medium.
- Repeat required: Yes.

