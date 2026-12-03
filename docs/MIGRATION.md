# Миграция VPS: F6A-P1 → F6A-P2.1

План, не команда на немедленное обновление. Выполнять после согласования окна обслуживания. Фактические пути, текущие commits, имена volumes и образы определить на VPS; не предполагать их по локальной машине. Не менять Service Desk business logic, сеть, порты или существующие volumes.

## Подготовка

1. Зафиксировать git rev-parse HEAD обоих репозиториев, git status -sb, docker compose ps, docker inspect mounts и image ID. Сохранить старый образ под отдельным rollback-тегом. Не удалять старое дерево Service Desk.
2. Сделать cold backup обоих volumes штатными scripts/backup.sh, проверить SHA256 и health после рестарта. Сохранить вне Git старые compose, .env.docker, credential JSON, внешние профили/KB/prompts/generation и архив пакета. Защитить и скопировать off-host. Не выводить env или ключи в журнал.
3. В отдельном checkout согласованных commits экспортировать пакет из Service Desk: `python scripts/build_rag_package.py /secure/staging/it-service-desk-1.0.0.zip`. В RAG checkout с Python 3.14.4 установить `python assistant_api/integration_packages.py install /secure/staging/it-service-desk-1.0.0.zip --directory /secure/staging/packages`, затем `python assistant_api/integration_packages.py verify /secure/staging/packages/it-service-desk`. Проверить хеш архива и доступ UID 10001 к файлам и родительским каталогам. Не использовать тестовый clients.json.
4. В копии RAG .env.docker задать абсолютный RAG_PACKAGES_HOST_DIR, сохранить OPENAI_API_KEY и RAG_CLIENTS_HOST_FILE. Удалить устаревший SERVICE_DESK_SOURCE_DIR, исключить повторную загрузку через RAG_PROFILES_DIR/RAG_GENERATION_PROFILES_DIR. Проверить grants всех клиентов; отсутствующие профили недопустимы. Сохранить прежние настройки лимитов.
5. Собрать новый образ до остановки рабочего сервиса. Проверить `docker compose --env-file .env.docker config --quiet`. Изолированный тест на другой сети/портах/volume с копией конфигурации: readiness, support/portfolio, retrieve KB-007, generate, запреты доступа. Не подключать копию к рабочей сети.

## Переключение

В окно обслуживания остановить RAG и при необходимости приостановить входящий трафик Service Desk. Использовать прежнее имя Compose-проекта и существующий app-data volume. Проверить mounts до допуска трафика. Из нового checkout выполнить `docker compose --project-name <existing-project> --env-file .env.docker up -d --no-build --force-recreate`. Дождаться readiness 200, проверить health SD, portfolio count, retrieve KB-007, generate EMAIL/OUTLOOK_START, авторизацию, реальную сессию SD и сохранность исторических данных. Проверить request IDs и логи. Не использовать down -v. При ошибке не продолжать переключение.

## Откат

Остановить новый RAG; восстановить старые compose/env, старый image tag и исходные read-only mounts, прежнее имя проекта и сеть. Запустить старую версию без пересборки. Если данные изменились несовместимо, восстановить cold backup в новый volume и явно подключить его после проверки; не перезаписывать исходный volume. Проверить readiness и SD. Сохранить журналы и причину отката. Не удалять резервные копии до F6C.

## F6A CLOSE
После перехода на package layout использовать [IMAGE_UPDATE_ROLLBACK.md](IMAGE_UPDATE_ROLLBACK.md). P3.3 локально PASS; реальная миграция VPS по этому плану ещё не подтверждена.
