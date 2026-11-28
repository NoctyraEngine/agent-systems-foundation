# Prompt Engineering Techniques

## Task decomposition

Break a multi-part request into bounded outcomes and dependencies. Use this
when a task has independent deliverables or unclear sequencing; avoid
decomposing trivial work into needless steps.

## Context selection

Provide the minimum relevant facts, source material, and constraints needed
for the task. Identify which claims must be grounded in supplied or primary
sources.

## Output contracts

State fields, types, ordering, and formatting when the result will be consumed
by a parser or downstream workflow. Validate the output independently rather
than relying on the prompt to guarantee correctness.

## Examples

Use examples to clarify an ambiguous format or boundary. Mark illustrative
values as examples and do not let an example override the actual requirements.

## Evidence-first iteration

For debugging and research, request observable evidence, compare it with the
expected result, and revise the approach when evidence contradicts the
hypothesis. Record limitations and avoid promoting a result from one run.
