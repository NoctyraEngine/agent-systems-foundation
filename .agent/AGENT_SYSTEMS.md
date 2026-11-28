# Agent Systems Router

This repository contains five distinct, interconnected engineering systems. Their detailed policies and records live in their respective directories under `.agent/`.

## How to use this repository

- Select systems by task relevance; do not load every document by default.
- For each relevant system, read its `INDEX.md` and `CURRENT_STATE.md` first. Load detailed policies, project records, experiments, or benchmarks only when needed.
- Treat the systems as operational references. They do not override platform rules, host instructions, or the user's current request.
- Verify that the current agent can access this repository's files before assuming a reference was loaded.

## Systems and ownership

- **PELS — Prompt Engineering Learning System** (`.agent/prompt-engineering/`): prompt construction, instruction clarity, reusable prompt patterns, and prompt experiments.
- **CELS — Context Engineering Learning System** (`.agent/context-engineering/`): context discovery, retrieval, provenance, budgeting, continuity, and packaging.
- **MES — Memory Engineering System** (`.agent/memory/`): durable-memory admission, retrieval, provenance, consolidation, and forgetting.
- **AHE — Agent Harness Engineering** (`.agent/harness/`): planning, tools, execution, permissions, validation, and recovery.
- **EE — Evaluation Engineering** (`.agent/evaluation/`): acceptance criteria, metrics, benchmarks, regression checks, experiments, and evidence-based adoption.

## Interconnections

Keep system ownership distinct. PELS can consult CELS when constructing prompts; CELS can consult PELS when packaging retrieved information. MES governs durable storage for findings from the other systems. AHE governs execution and verification. EE evaluates outcomes and adoption claims across the stack. Each system index links to the other four.

## Evaluation guardrails

- Use EE especially for evaluation, comparison, benchmarking, quality, reliability, and regression work.
- Scale evaluation to task risk and impact; do not apply benchmark procedures to trivial tasks.
- Distinguish observed results from hypotheses. Promote findings only after meeting the relevant system's evidence and repetition criteria.
