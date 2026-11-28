# PELS Practice Exercises

## Exercise 1 — Debugging

- Objective: Diagnose a concrete implementation defect or confirm that none exists.
- Baseline prompt: Gather the symptom, search likely entry points, inspect execution, verify against a focused check.
- Required evidence: failing or passing command output, exact file and symbol references, and a regression check.
- Status: completed 2026-11-29.
- Result: 96/100. `py_compile`, skill validation, and 4 unit tests passed.

## Exercise 2 — Research

- Objective: Answer a factual question using source-bounded evidence.
- Baseline prompt: Define the question, inspect primary sources, separate verified facts from inference, and cite constraints.
- Required evidence: source names or URLs, access date, supported conclusions, and unresolved gaps.
- Status: completed 2026-11-29.
- Result: 93/100. Verified OpenCode, GitHub Copilot, and Hermes primary skill documentation.

## Exercise 3 — Structured Output

- Objective: Generate a fixed JSON or table contract from observed evidence.
- Baseline prompt: Define fields and types, gather evidence, emit only the contract, then parse and validate independently.
- Required evidence: parseable output and an independent field/type check.
- Status: completed 2026-11-29.
- Result: 99/100. Produced parseable JSON with name, description, license, compatibility, and file path fields.

