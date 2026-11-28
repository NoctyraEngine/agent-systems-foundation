# PELS Practice Exercises

## Exercise 1 — Debugging

- Objective: Diagnose a concrete implementation defect or confirm that none exists.
- Baseline prompt: Gather the symptom, search likely entry points, inspect execution, verify against a focused check.
- Required evidence: failing or passing command output, exact file and symbol references, and a regression check.
- Status: executed once; evidence incomplete and not validated.
- Result summary: Notes report `py_compile`, skill validation, and 4 unit tests passed. Raw output and test names were not retained; no score is assigned.

## Exercise 2 — Research

- Objective: Answer a factual question using source-bounded evidence.
- Baseline prompt: Define the question, inspect primary sources, separate verified facts from inference, and cite constraints.
- Required evidence: source names or URLs, access date, supported conclusions, and unresolved gaps.
- Status: executed once; evidence incomplete and not validated.
- Result summary: Notes report checking OpenCode, GitHub Copilot, and Hermes documentation. Source URLs and access records were not retained; no score is assigned.

## Exercise 3 — Structured Output

- Objective: Generate a fixed JSON or table contract from observed evidence.
- Baseline prompt: Define fields and types, gather evidence, emit only the contract, then parse and validate independently.
- Required evidence: parseable output and an independent field/type check.
- Status: executed once; evidence incomplete and not validated.
- Result summary: Notes describe a JSON result, but the object and an independent parse result were not retained; no score is assigned.
