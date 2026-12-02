#!/usr/bin/env bash
set -euo pipefail
archive=$(realpath "${1:?Specify archive}")
volume=${2:?Specify new restore volume}
[[ "$volume" =~ ^rag-assistant_restore_[a-zA-Z0-9_-]+$ ]] || { echo 'Invalid isolated volume name'; exit 1; }
[[ $(basename "$archive") == rag-assistant-*.tar.gz ]] || exit 1
(cd "$(dirname "$archive")"; sha256sum -c "$(basename "$archive").sha256")
if docker volume inspect "$volume" >/dev/null 2>&1; then echo 'Volume already exists'; exit 1; fi
docker image inspect python:3.14.4-slim >/dev/null
docker volume create "$volume" >/dev/null
# Python data filter rejects traversal, unsafe links and special files.
docker run --rm -i --network none -v "$volume:/data" python:3.14.4-slim python -c 'import sys,tarfile,os
with tarfile.open(fileobj=sys.stdin.buffer,mode="r|gz") as t:
    for m in t:
        if not (m.isfile() or m.isdir()): raise ValueError("Unsupported archive member")
        t.extract(m,"/data",filter="data")
for root,dirs,files in os.walk("/data"):
    for name in dirs+files: os.chown(os.path.join(root,name),10001,10001)
os.chown("/data",10001,10001)' < "$archive"
echo "Restored isolated volume: $volume"
