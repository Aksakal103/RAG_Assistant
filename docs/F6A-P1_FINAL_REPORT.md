# F6A-P1 — Container deployment foundation

## Status

- Technical acceptance: GO
- Acceptance date: 2026-12-01
- Environment: Windows, Docker Desktop, Linux containers
- Python: 3.14.4

## Architecture

- Independent Docker Compose projects
- Shared external network: glazounov-ai
- RAG Assistant: localhost:9991
- AI IT Service Desk: localhost:9992
- Non-root containers: UID/GID 10001
- Persistent named volumes
- Read-only external configuration mounts
- Credentials excluded from Git
- Railway removed from active deployment configuration

## Acceptance results

| Check | Result |
|---|---|
| Docker image builds | PASS |
| Python version | PASS |
| Dependency validation | PASS |
| Health and readiness | PASS |
| Non-root execution | PASS |
| Inter-container DNS | PASS |
| Inter-container authentication | PASS |
| Unauthorized access rejection | PASS |
| User session isolation | PASS |
| Session persistence | PASS |
| Message history persistence | PASS |
| Diagnostic case persistence | PASS |
| Container recreation | PASS |
| ChromaDB retrieval after recreation | PASS |
| Continuous container operation, 15 hours | PASS |

## Regression

- RAG Assistant: 112/112
- AI IT Service Desk: 235/235
- Total: 347/347
- Integration tests T01-T10: 10/10

## Retrieval verification

- Endpoint: POST /retrieve
- Source: KB-007.md
- HTTP status: 200
- Matched chunks: 2
- Context characters: 607
- Truncated: false
- Strategy: targeted
- Embedding latency: 2538.8 ms
- Retrieval latency: 2726.5 ms
- HTTP latency: 2808.8 ms
- Input tokens: 0
- Output tokens: 0
- Embedding tokens: 7

## Limitations

- Retrieval after recreation is confirmed.
- Absence of startup reindexing has not been verified.
- Backup and restore acceptance remains pending.
- Linux VPS performance remains unverified.
- F5 scalability limitations remain applicable.
- Local regression does not replace VPS acceptance.

## Next stages

- F6A-P2: backup, restore and resource passports.
- F6A-P3: versioned images, CI/CD and migration documentation.
- F6B: Linux performance and database comparison.
- F6C: operational acceptance and release preparation.
