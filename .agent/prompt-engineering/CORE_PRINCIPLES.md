# Prompt Engineering Principles

- Start with the user's intended outcome and define what a successful result
  must contain.
- Include relevant context, constraints, and source boundaries; distinguish
  verified facts from assumptions and unknowns.
- Make the required output shape explicit when structure or machine parsing
  matters.
- Resolve instruction conflicts by following higher-priority instructions and
  the user's current request; a prompt cannot grant permissions.
- Prefer the smallest instruction set that removes ambiguity without
  over-constraining valid solutions.
- Match verification effort to risk. Check important claims and structured
  outputs independently where practical.
- Treat a technique as a hypothesis until comparable repetitions show that it
  works and document its limits.
