# Backup and restore — F6A-P2

Run on Linux with Bash, Docker Compose, GNU coreutils and curl. Run from project root. Do not run deployment or backup operations concurrently. Backup stops only rag-assistant; dependent requests may fail during the stop. Restart and check health afterwards.

```sh
bash scripts/backup.sh /secure/backups/rag-assistant
bash scripts/healthcheck.sh
bash scripts/restore.sh /secure/backups/rag-assistant/ARCHIVE.tar.gz rag-assistant_restore_test01
```

Backup includes the complete named data volume, not host configuration, credentials, source tree or images. Preserve those separately using encrypted restricted storage and record matching Git commits/image digests. SHA256 detects corruption, not malicious replacement. Copy backups off-host securely. No automated retention or encryption in this package. Never expose backup directories publicly.

Restore creates a new volume only; it refuses existing volumes. Failed extraction may leave a partial isolated volume; inspect and remove only that volume before retrying. Do not use an untrusted archive. To test the restored data, launch an isolated application with a separate Compose project/network and port, matching configuration and restored volume. Do not attach it to the live service network. Compare database integrity and application results before considering a production switch. Production cutover is deferred to F6C.

Windows: scripts require a Linux shell with Docker access (e.g. WSL with Docker Desktop integration); native PowerShell does not execute Bash. Git Bash with Docker access was tested on Windows with MSYS_NO_PATHCONV=1 and MSYS2_ARG_CONV_EXCL=*; restrict backup access using Windows ACLs. Linux VPS acceptance remains pending.

## Acceptance (2026-12-02)

Cold backup, independent SHA256 verification, isolated restore, overwrite rejection (exit 1), SQLite integrity and application-level recovery passed on Docker Desktop. Service Desk WAL integrity was checked with the isolated volume writable; read-only mount failed. Keep matching configuration, credentials and source materials separately. Do not run restore concurrently against the same target name.

## F6A-P2.1 — integration configuration

In addition to /data, preserve installed package directories, original package archives, client/user credential files, .env.docker and matching image/commit identifiers in restricted encrypted off-host storage. The Windows test archived packages and clients.json, restored 27 files with matching SHA256, verified both manifests and launched RAG with restored mounts and existing test volume. Portfolio, retrieve and generate returned HTTP200. Full clean Linux recovery remains F6C. Do not treat hashes as authentication or store credentials in Git. Restore secrets separately; verify permissions for UID 10001. See MIGRATION.md.
