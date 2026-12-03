# Docker deployment — F6A-P2.1

Python 3.14.4, Linux amd64, non-root UID 10001. Local port 9991; no public exposure. Preserve existing named volumes during upgrades; see MIGRATION.md.

Copy `.env.docker.example` to `.env.docker`, fill private values locally. Use absolute host paths (Windows: forward slashes). Credential JSON files must be readable by UID 10001 inside the container, but not public on the host. On Linux use suitable owner/group permissions. RAG uses optional versioned integration packages, not the Service Desk source tree. The two projects share only the external Docker network.

Create the network once: `docker network create glazounov-ai`.

Run from project root:

```sh
docker compose --env-file .env.docker config --quiet
docker compose --env-file .env.docker build
docker compose --env-file .env.docker up -d
docker compose --env-file .env.docker ps
```

Start RAG first and wait for readiness. Stop independently with `docker compose --env-file .env.docker stop`. Do not use `down -v`. Health check: `http://127.0.0.1:9991/health/ready`. Service Desk health is liveness only.

Local persistence, backup/restore and package integration passed. Linux migration, registry publishing, HTTPS and full operational acceptance remain pending. No secrets in Git or images. Docker env values are visible to Docker administrators.

## F6A CLOSE
Registry publishing и локальная проверка обновления/отката завершены. Для поставки по digest см. [IMAGE_UPDATE_ROLLBACK.md](IMAGE_UPDATE_ROLLBACK.md), [F6A_FINAL_REPORT.md](F6A_FINAL_REPORT.md). Linux migration и HTTPS остаются pending.
