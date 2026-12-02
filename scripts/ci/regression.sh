#!/usr/bin/env bash
set -euo pipefail

mkdir -p ci-results

# Execute tests in the isolated container; write JUnit inside its own filesystem.
# Mounting a runner-owned output directory directly can fail with EACCES.
cid=$(docker create --network none --cap-drop ALL \
  --security-opt no-new-privileges \
  --mount "type=bind,source=$PWD,target=/src,readonly" \
  project-ci:test sh -ec \
  'mkdir -p /tmp/work; cp -R /src/. /tmp/work/; cd /tmp/work; python -m pytest -q --junitxml=/tmp/junit.xml')

cleanup() {
  docker rm -f "$cid" >/dev/null 2>&1 || true
}
trap cleanup EXIT

# Keep the container for docker cp even if pytest exits nonzero.
docker start --attach "$cid" || true
status=$(docker inspect --format '{{.State.Status}}' "$cid")
code=$(docker inspect --format '{{.State.ExitCode}}' "$cid")

if [[ "$status" != "exited" ]]; then
  echo "Test container did not exit normally: $status" >&2
  exit 1
fi

if ! docker cp "$cid:/tmp/junit.xml" ci-results/junit.xml; then
  echo "JUnit report could not be collected from test container" >&2
  exit 1
fi

# Preserve pytest's failure status so a red test suite cannot pass CI.
exit "$code"
