#!/usr/bin/env bash
set -euo pipefail
mkdir -p ci-results
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
  --mount "type=bind,source=$PWD,target=/src,readonly" \
  --mount "type=bind,source=$PWD/ci-results,target=/results" \
  project-ci:test sh -ec 'mkdir /tmp/work; cp -R /src/. /tmp/work/; cd /tmp/work; python -m pytest -q --junitxml=/results/junit.xml'
