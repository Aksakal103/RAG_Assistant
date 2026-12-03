# Обновление и откат из GHCR

План для согласованного окна, не команда немедленного обновления VPS. Сначала выполнить MIGRATION.md, если действующий RAG ещё использует исходники SD вместо пакетов. Проверить реальные имена Compose-проектов, mounts, сеть, права UID 10001, текущие образы и конфигурацию. Остановить входящий трафик на время переключения. Сделать cold backup обоих volumes, конфигурации, credentials и пакетов, проверить SHA256 и восстановление отдельно. Сохранить старые образы локально под rollback-тегами, не удалять их. Не выводить секреты.

В каталоге проекта создать отдельный `compose.delivery.yaml` (не заменяет базовый compose):

```yaml
services:
  rag-assistant:
    image: ghcr.io/glazounov-ai/rag-assistant@sha256:7dd6a7be56fde6baf94634e8223717c0031344f5eebb8287766729d334c966dd
```

Сохранить предыдущую конфигурацию override. Установить PROJECT равным фактическому имени существующего Compose-проекта. Пример Linux shell после проверки конфигурации и подготовки пакетов:

```sh
: "${PROJECT:?Set existing Compose project name}"
docker compose -p "$PROJECT" --env-file .env.docker -f compose.yaml -f compose.delivery.yaml config --quiet
docker pull 'ghcr.io/glazounov-ai/rag-assistant@sha256:7dd6a7be56fde6baf94634e8223717c0031344f5eebb8287766729d334c966dd'
docker compose -p "$PROJECT" --env-file .env.docker -f compose.yaml -f compose.delivery.yaml up -d --no-build --pull never --force-recreate rag-assistant
docker compose -p "$PROJECT" --env-file .env.docker -f compose.yaml -f compose.delivery.yaml ps
```

RAG запускать первым, дождаться readiness 200 на 9991; SD — после RAG, проверить health 9992, авторизованный identity, запрет чужой сессии, историю/diagnostic-case, KB-007 retrieve и межсервисный generate. Проверить D59 новой сессией. Сверить mounts и image digest; не допускать трафик при ошибке. Проверить SHA256 пакета перед установкой; при изменении пакета согласовать обновление grants и конфигурации, не заменять каталог вслепую.

Откат: остановить новый сервис, восстановить предыдущие compose/env/package mounts и override со старым сохранённым образом; выполнить up -d --no-build --pull never с тем же именем проекта и прежними volumes. При несовместимых данных восстановить backup в новый volume, проверить и явно подключить. Не использовать down -v, prune или перезапись рабочего volume. Повторить проверки и зафиксировать инцидент. P3.3 проверен локально без изменения схемы; инструкция Compose на VPS ещё не испытана. Откат не гарантирует сохранение записей после backup при несовместимой схеме.
