# Stage 37: SCA — Знакомство с Trivy

## Challenge Description
Цель этого этапа — познакомиться с Software Composition Analysis (SCA) с помощью Trivy. В отличие от SAST (который анализирует твой собственный код) и DAST (который анализирует работающее приложение), SCA анализирует сторонние зависимости и базовые образы контейнеров на наличие известных CVE. Задача — установить Trivy, просканировать зависимости проекта (`requirements.txt`) и Docker-образ (`foxxxymiron/appsec-messenger:latest`), а затем выполнить триаж и приоритизацию находок.

## Vulnerability Analysis / Context
SCA — это отдельный слой в цепочке инструментов AppSec. Он отвечает на вопрос: «Есть ли известные CVE в сторонних библиотеках или пакетах базового образа, которые я использую?» Это отличается от SAST (который ищет логические ошибки в твоём коде) и DAST (который ищет проблемы в поведении приложения).

Trivy — это CLI-сканер, который поддерживает:
- **Контейнерные образы** — сканирует пакеты ОС (Alpine) и языковые пакеты (Python).
- **Файловую систему** — сканирует манифесты зависимостей (`requirements.txt`).
- **IaC** — проверяет `Dockerfile`, `docker-compose.yml`, Terraform, Kubernetes.
- **Секреты** — находит жёстко закодированные учётные данные.

Важный нюанс: сканирование `requirements.txt` в Trivy обнаруживает только **прямые зависимости**, если файл не сгенерирован через `pip freeze` (который включает транзитивные зависимости) . Это объясняет, почему сканирование `requirements.txt` вернуло 0 находок, а сканирование образа нашло 20 уязвимостей в Python-пакетах (транзитивные зависимости внутри образа).

## Exploitation Steps / Implementation
1. **Установка:** Скачан бинарник Trivy v0.77.0 и добавлен в PATH.
2. **Сканирование зависимостей:** Выполнено `trivy fs --scanners vuln requirements.txt`. Результат: **0 уязвимостей** (прямые зависимости чистые).
3. **Сканирование образа:** Выполнено `trivy image foxxxymiron/appsec-messenger:latest`. Результат: **Alpine 3.24.2 — 86 находок** (HIGH: 38, MEDIUM: 33, LOW: 14, CRITICAL: 0); **Python-пакеты — 20 находок** (CRITICAL: 1, HIGH: 7, MEDIUM: 9, LOW: 3); **Секреты — 3 находки** (примеры JWT в docstring'ах `sqlmap` — ложные срабатывания).
4. **Экспорт отчётов:** Отчёты сохранены в `trivy-reports/trivy-fs-report.txt` и `trivy-reports/trivy-image-report.txt`.

## Evidence
**1. Сканирование зависимостей (`requirements.txt`) — 0 уязвимостей:**
![Trivy FS Report](../static/screenshots/trivy/01-trivy-fs-report.png)

**2. Сводка сканирования образа (Alpine 86, Python 20, Secrets 3):**
![Trivy Image Summary](../static/screenshots/trivy/02-trivy-image-summary.png)

**3. CRITICAL и HIGH находки (certifi, krb5, openssl, busybox, urllib3):**
![Trivy Critical High](../static/screenshots/trivy/03-trivy-image-critical-high.png)

## Alert Triage
**Приоритизация на основе серьёзности, эксплуатируемости и достижимости:**

1. **CRITICAL (1): `certifi` CVE-2026-144304** — некорректная проверка сертификатов (корневой CA emSign включён после отзыва промежуточного). CVSS v3.1: 7.4, CVSS v4.0: 9.1. Эта уязвимость **достижима** через `requests`/`urllib3` (используется для проверки TLS). **Исправление:** обновить `certifi` до `2026.10.18` или выше .

2. **HIGH (38 в Alpine + 7 в Python):**
   - `krb5-libs` — множественные DoS CVE, исправления в `1.22.3-r0` / `1.22.4-r0`.
   - `libcrypto3` / `libssl3` (OpenSSL) — QUIC/CMS DoS CVE, исправления в `3.5.10-r0`.
   - `busybox` — heap overflow, исправления в `1.37.0-r35`.
   - `musl` — CVE-2026-107891 (выполнение кода через integer overflow), исправление в `1.2.6-r3`.
   - `sqlite-libs` — множественные CVE, исправления в `3.54.1-r0`.
   - `zlib` — CVE-2026-85091 (heap overflow), исправление в `1.3.2-r1`.
   - `urllib3` — CVE-2026-97687 (перехват TLS через прокси), исправление в `2.8.0` .
   - `wheel`, `setuptools`, `jaraco.context`, `msgpack` — исправления доступны.

3. **MEDIUM / LOW:** множество находок с доступными исправлениями; приоритет — после CRITICAL/HIGH.

4. **Секреты (3): JWT-токены в `sqlmap/lib/utils/jwt.py`** — это **примеры в docstring'ах**, а не живые учётные данные. Подтверждено как ложное срабатывание (аналогично описанному в обсуждениях Trivy) . **Действие:** подавить через `.trivyignore` или задокументировать как принятый риск.

## Mitigation / Secure Configuration
- **Обновить базовый образ:** пересобрать с более новым дайджестом `python:3.10-alpine`, чтобы получить пропатченные `krb5`, `openssl`, `busybox`, `musl`, `sqlite-libs`, `zlib`.
- **Обновить Python-зависимости:** `pip install --upgrade certifi urllib3 wheel setuptools` (и другие транзитивные пакеты с исправлениями).
- **Зафиксировать и мониторить:** использовать `pip freeze` для генерации полного `requirements.txt` с транзитивными зависимостями, чтобы `trivy fs` покрывал и их .
- **Подавить ложные срабатывания:** добавить `.trivyignore` с обоснованием для примеров JWT в docstring'ах `sqlmap` .
- **Интегрировать в CI/CD:** запускать `trivy image --severity HIGH,CRITICAL --exit-code 1`, чтобы блокировать сборки с критическими/высокими находками.

**Главный вывод:** Stage 37 закрыт. SCA с Trivy показывает, что даже «безопасный» проект имеет CVE в базовом образе и транзитивных зависимостях. Сканирование `requirements.txt` (0 находок) вводит в заблуждение — оно покрывает только прямые зависимости. Сканирование образа даёт полную картину: 1 CRITICAL (`certifi`), 45 HIGH (38 Alpine + 7 Python) и 3 ложных срабатывания по секретам. Приоритизация должна фокусироваться на **достижимых** CRITICAL/HIGH (например, `certifi`, `urllib3`) и обновлении базового образа.