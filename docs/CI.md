# F6A-P3.1 — CI

Workflow `.github/workflows/ci.yml` runs on push, pull request and manual dispatch. Runtime image is built using the existing Dockerfile (Python 3.14.4); a separate test image adds test dependencies. Tests and runtime smoke execute with Docker network `none` (loopback remains available). No production credentials or volumes are used. RAG smoke uses a synthetic local provider; it does not evaluate answer quality. Service Desk smoke uses local diagnostics. JUnit XML is retained for 14 days.

Local Linux/Git Bash: `docker build -t project-ci:runtime .`, `docker build -f scripts/ci/Dockerfile.test -t project-ci:test .`, `bash scripts/ci/regression.sh`. Run the smoke command from the workflow. Use a clean checkout, not a directory with local secrets.

Dependencies retain existing version ranges; reproducible locks and release digests are not established by this stage. CI does not publish images or deploy VPS. Acceptance: full regression, successful runtime build and smoke in both repositories.

F6A-P3.1 repair: pytest writes JUnit XML at `/tmp/junit.xml` inside the test container. The host retrieves it using `docker cp` before container removal, avoiding write-permission conflicts on bind mounts. The test container exit code controls the workflow result even when a report is generated. Missing reports fail artifact upload. `checkout@v5` and `upload-artifact@v6` use Node.js 24.
