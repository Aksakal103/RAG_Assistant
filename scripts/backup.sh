#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
service=rag-assistant
volume=rag-assistant_app-data
image=python:3.14.4-slim
out=$(realpath -m "${1:?Specify backup directory}")
mkdir -p "$out"
archive="$service-$(date -u +%Y%m%dT%H%M%SZ).tar.gz"
compose=(docker compose --env-file .env.docker)
docker volume inspect "$volume" >/dev/null
cid=$("${compose[@]}" ps -q "$service")
[[ -n "$cid" ]] || { echo 'Service must be running'; exit 1; }
docker inspect --format '{{range .Mounts}}{{if eq .Destination "/data"}}{{.Name}}{{end}}{{end}}' "$cid" | grep -Fx "$volume" >/dev/null
docker image inspect "$image" >/dev/null
[[ ! -e "$out/$archive" ]] || exit 1
trap '"${compose[@]}" start "$service" >&2' EXIT
"${compose[@]}" stop "$service"
# Refuse other active writers or readers of this volume.
[[ -z $(docker ps -q --filter "volume=$volume") ]] || exit 1
docker run --rm --network none -v "$volume:/data:ro" "$image" tar -C /data -czf - . > "$out/$archive.partial"
mv "$out/$archive.partial" "$out/$archive"
(cd "$out"; sha256sum "$archive" > "$archive.sha256")
"${compose[@]}" start "$service"
trap - EXIT
printf '%s\n' "$out/$archive"
