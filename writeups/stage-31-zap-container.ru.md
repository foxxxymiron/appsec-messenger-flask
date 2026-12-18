# Stage 31: DAST — OWASP ZAP в Docker-контейнере

## Challenge Description
Цель этого этапа — развернуть OWASP ZAP как контейнерный сервис рядом с Flask-мессенджером и PostgreSQL, настроить сетевую связность и запустить базовое сканирование по имени сервиса (`app:5000`), а не через `localhost`.

## Vulnerability Analysis / Context
Запуск ZAP внутри Docker-контейнера — стандартный подход для интеграции DAST в CI/CD-пайплайны. В отличие от GUI-сканирования со Stage 30, здесь ZAP находится в той же сети Docker, что и приложение, и обращается к нему по имени сервиса. Конфигурация и отчёты сохраняются через смонтированный том (`./zap-reports:/zap/wrk`). Это демонстрация инфраструктурной оркестрации DAST, а не ручного сканирования.

## Exploitation Steps / Implementation
1. **Конфигурация Compose:** В `docker-compose.yml` добавлен сервис `zap` на образе `ghcr.io/zaproxy/zaproxy:stable`, с портом `8080` и томом `./zap-reports:/zap/wrk`. Демон ZAP настроен параметрами `-config api.disablekey=true`, `-config api.addrs.addr.name=.*` и `-config api.addrs.addr.regex=true` для доступа к API в изолированной учебной среде.
2. **Запуск контейнеров:** Выполнено `docker compose up -d zap`. Все три контейнера (`db`, `app`, `zap`) запущены.
3. **Проверка API:** Доступность API ZAP подтверждена командой `curl http://127.0.0.1:8080/JSON/core/view/version/` — получен ответ `{"version":"2.17.1"}`.
4. **Базовое сканирование:** Выполнено `zap-baseline.py -t http://app:5000 -r zap-report.html --autooff -P 8080`. Флаг `--autooff` использован для обхода проблемы Automation Framework с `/home/zap/zap_out.json`, а `-P 8080` подключил скрипт к работающему демону ZAP.
5. **Генерация отчёта:** HTML-отчёт сохранён в `zap-reports/zap-report.html`.

## Evidence
**1. Все контейнеры запущены (db, app, zap):**
![ZAP Container Up](../static/screenshots/owasp-zap/05-zap-container-up.png)

**2. Сводка базового сканирования (WARN-NEW: 6, PASS: 55, FAIL: 0):**
![ZAP Baseline Summary](../static/screenshots/owasp-zap/06-zap-baseline-summary.png)

**3. Сводка HTML-отчёта (Medium: 5, Low: 4, Informational: 1):**
![ZAP HTML Report](../static/screenshots/owasp-zap/07-zap-html-report.png)

## Mitigation / Secure Configuration
Базовое сканирование выдало 6 предупреждений (WARN-NEW) и 55 успешных проверок (PASS), критических находок (FAIL) нет. Ключевые предупреждения:
- **Отсутствует X-Content-Type-Options** — добавить `X-Content-Type-Options: nosniff` в `add_security_headers`.
- **Неполный CSP** — определить `default-src`, `script-src`, `style-src`, `form-action`, `base-uri`.
- **Утечка версии сервера** — скрыть или обобщить заголовок `Server` в продакшене.
- **Debug-сообщения / Application Error Disclosure (500 на `/login`)** — ZAP вызвал 500 ошибку; приложение должно корректно обрабатывать некорректные запросы и не раскрывать traceback.
- **Отсутствие CSRF-токенов** — помечено как False Positive (форма регистрации не требует CSRF; `/change-password` и `/logout` уже защищены).

**Главный вывод:** Контейнеризация ZAP позволяет повторяемо и автоматически запускать DAST-сканирование по приложению через сеть Docker. Флаги `--autooff` и явное указание порта (`-P 8080`) потребовались для обхода известных особенностей ZAP в Docker. Сканирование подтверждает, что приложение имеет хорошую базовую защиту (55 PASS), но остаются проблемы конфигурационного уровня (заголовки, CSP, обработка ошибок).