# F6A-P2 — final acceptance

Date: 2026-12-02. Decision: GO for tested local configuration; production recovery acceptance deferred to F6C.

| Test | Result |
|---|---|
| Cold backup and restart | PASS 2/2 |
| Independent SHA256 verification | PASS 2/2 |
| Isolated restore | PASS 2/2 |
| Existing volume rejection, exit 1 | PASS 2/2 |
| SQLite integrity | PASS 5/5 |
| Restored API readiness | PASS 2/2 |
| Session, messages, diagnostic case equality | PASS 3/3 |
| Restored vector retrieval | PASS |
| Data volume isolation and live API health | PASS |

RAG loaded 15/135/33 chunks in support/portfolio/Service Desk collections; startup synchronization reported zero updated documents for each. Pipeline initialization took approximately 0.9 s from process-start log (not full cold-start time). Targeted KB-007 retrieval returned two chunks, 607 characters, 7 embedding tokens, zero generation tokens, 2657.44 ms client elapsed. Service Desk WAL integrity succeeded on writable isolated volume after read-only failure. All five SQLite files passed integrity_check.

## Open limitations

- D57: RAG Compose mounts Service Desk profiles, generation, knowledge-base and prompts. Independent deployment is not yet demonstrated. Resolve in F6A-P2.1; do not copy business-specific dependencies into the core.
- Backups contain data volumes only; matching source materials, configuration, secrets and image versions must be preserved separately. Encryption, rotation, off-host copies and production cutover remain pending.
- Restore duration, peak resources, full cold start and Linux load not measured. See RESOURCE_PASSPORT.md.
- No application code changes in P2; previous regression baseline 347 tests, not rerun in this acceptance.
- Test cleanup and Git publication follow this report; not claimed completed here.
