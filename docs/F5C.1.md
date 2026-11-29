# F5C.1 — access control

Protected mode is enabled by a nonempty credential file path. Missing or invalid configured file fails startup. Empty path preserves local legacy mode; never expose that mode publicly. Store only SHA-256 digests of randomly generated 256-bit tokens in the file, outside Git. Restart to revoke or change grants. HTTPS required before external access. No SSO, password login, distributed rate limiter or token expiry in this MVP.

RAG_CLIENTS_FILE: JSON array of objects with id, sha256, query, retrieve, generate. Each grant is a list of exact profile names; omitted grants deny. X-API-Key authenticates all three endpoints in protected mode; legacy shared keys do not grant access. Rate limits use client identity. Health remains public.
