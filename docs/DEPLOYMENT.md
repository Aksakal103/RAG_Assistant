# Docker deployment — F6A-P1

Python 3.14.4, Linux amd64, non-root UID 10001. Local port 9991; no public exposure. Fresh named volume; existing databases are not migrated in this stage.

Copy `.env.docker.example` to `.env.docker`, fill private values locally. Use absolute host paths (Windows: forward slashes). Credential JSON files must be readable by UID 10001 inside the container, but not public on the host. On Linux use suitable owner/group permissions. RAG requires the Service Desk source tree for read-only external profiles and KB. The two projects share only the external Docker network.

Create the network once: `docker network create glazounov-ai`.

Run from project root:

```sh
docker compose --env-file .env.docker config --quiet
docker compose --env-file .env.docker build
docker compose --env-file .env.docker up -d
docker compose --env-file .env.docker ps
```

Start RAG first and wait for readiness. Stop independently with `docker compose --env-file .env.docker stop`. Do not use `down -v`. Health check: `http://127.0.0.1:9991/health/ready`. Service Desk health is liveness only.

P1 is a local candidate, not production acceptance. Dependency lock, resource measurements, persistence tests, backup/restore, registry publishing and HTTPS remain subsequent work. No secrets in Git or images. Docker env values are visible to Docker administrators.
