# Memory Schema

Substantial memory records should include:

```text
memory_id:
title:
type: episodic | semantic | procedural | preference | project | operational
scope: global | domain | project | session | experiment
project_id:
content:
source:
confidence: high | medium | low
verification_status: candidate | tested | validated | superseded | deprecated | archived | unverified
created_at:
updated_at:
last_verified_at:
valid_from:
valid_until:
tags:
related_memories:
supersedes:
sensitivity: normal | restricted
retrieval_keywords:
status: active | archived | superseded | deleted
```

Use valid ISO dates. Never present missing provenance or verification metadata
as existing.
