#!/usr/bin/env bash
set -euo pipefail
image="ghcr.io/${GITHUB_REPOSITORY_OWNER,,}/rag-assistant"
sha_tag="sha-${GITHUB_SHA}"
mkdir -p ci-results/delivery
if [[ "$GITHUB_REF" == refs/tags/* ]]; then
  version="${GITHUB_REF#refs/tags/}"
  [[ "$version" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo 'Invalid release tag'; exit 1; }
fi
trap 'docker logout ghcr.io >/dev/null 2>&1 || true' EXIT
printf '%s' "$GHCR_TOKEN" | docker login ghcr.io -u "$GITHUB_ACTOR" --password-stdin
unset GHCR_TOKEN
publish() {
  local tag="$1" log digest
  log=$(docker push "$image:$tag" 2>&1) || { printf '%s\n' "$log"; return 1; }
  printf '%s\n' "$log" >&2
  digest=$(printf '%s\n' "$log" | sed -nE 's/.*digest: (sha256:[0-9a-f]{64}).*/\1/p' | tail -1)
  [[ "$digest" =~ ^sha256:[0-9a-f]{64}$ ]] || return 1
  printf '%s' "$digest"
}
docker tag project-ci:runtime "$image:$sha_tag"
digest=$(publish "$sha_tag")
printf '%s\n' "$image:$sha_tag" "$image@$digest" > ci-results/delivery/image.txt
if [[ -n "${version:-}" ]]; then
  docker tag project-ci:runtime "$image:$version"
  release_digest=$(publish "$version")
  [[ "$release_digest" == "$digest" ]]
  printf '%s\n' "$image:$version" >> ci-results/delivery/image.txt
fi
cat ci-results/delivery/image.txt
