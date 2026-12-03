# Resource passport — rag-assistant

Measured 2026-12-01–02, Windows Docker Desktop, Linux containers, Docker Engine 29.4.1, Python 3.14.4, image tag `rag-assistant:f6a-p1`, UID/GID 10001, port 9991. Docker memory limit displayed: 7.675 GiB (shared engine capacity, not a per-service allocation).

| Metric | Measurement |
|---|---|
| Image size (inspect .Size) | 178875745 bytes |
| Working / restored volume (du -sk) | 4572 / 4572 KiB |
| Backup archive | 1171957 bytes |
| Idle RAM / CPU (single restored-container snapshot) | 122.7 MiB / 0.13% |
| Backup operation duration | 40.3176548 s |
| Stop command duration | 1.1634674 s |
| Restore duration | Not recorded |
| Full cold start to readiness | Not measured |
| Peak RAM / CPU | Pending F6B |

Backup duration includes script overhead and restart, not measured downtime. Host CPU/RAM and exact image ID not recorded in this run. Linux VPS measurements pending F6B.

## P3.3 — опубликованные образы
RAG inspect .Size 179902916 bytes (171.57 MiB). Это отдельное измерение, не размер docker image ls. Пиковые ресурсы, полный cold start, Linux latency и restore duration остаются неизмеренными. Не переносить idle-метрики старых образов на новые без измерений.
