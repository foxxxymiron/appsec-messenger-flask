# Stage 38: SCA — Разбор отчёта Trivy

## Challenge Description
Цель этого этапа — провести триаж отчёта Trivy, полученного на Stage 37. Задача — классифицировать каждую находку (Fix / Acknowledge / Investigate), определить ложные срабатывания и составить приоритизированный план исправления.

## Vulnerability Analysis / Context
Триаж — это формальный процесс, который превращает сырой отчёт сканера в обоснованные решения. Каждая находка получает один из трёх исходов:
- **Fix** — патч существует, и уязвимость достижима.
- **Acknowledge** — принять риск с задокументированным обоснованием и датой пересмотра.
- **Investigate** — временно не решено, требует ручного анализа.

SCA-сканеры вроде Trivy используют **version-based detection**: они сравнивают установленные версии с базой CVE, но не проверяют, используется ли уязвимая функция. Это порождает как ложные срабатывания (например, секреты в docstring'ах), так и ложные пропуски (транзитивные зависимости, не покрытые `requirements.txt`).

Приоритизация должна комбинировать **CVSS** (техническая серьёзность), **KEV/EPSS** (реальная эксплуатация) и **reachability** (используется ли уязвимый код в приложении).

## Exploitation Steps / Implementation
1. **Отчёт изучен:** `trivy-reports/trivy-image-report.txt` из Stage 37.
2. **Находки классифицированы:**
   - Alpine 3.24.2 — 86 находок (HIGH 38, MEDIUM 33, LOW 14, CRITICAL 0, UNKNOWN 1).
   - Python-пакеты — 20 находок (CRITICAL 1, HIGH 7, MEDIUM 9, LOW 3).
   - Секреты — 3 находки (примеры JWT в docstring'ах `sqlmap`).
3. **Определены ложные срабатывания:** 3 секрета — это примеры в документации (`parseJWT("...")`, `crackHMAC("...")`, `auditJWT("...")`) в `sqlmap/lib/utils/jwt.py`, а не живые учётные данные.
4. **План исправления:** приоритизирован по серьёзности и достижимости.

## Evidence
**1. Сканирование зависимостей (`requirements.txt`) — 0 уязвимостей:**
![Trivy FS Report](../static/screenshots/trivy/01-trivy-fs-report.png)

**2. Сводка сканирования образа (Alpine 86, Python 20, Secrets 3):**
![Trivy Image Summary](../static/screenshots/trivy/02-trivy-image-summary.png)

**3. CRITICAL и HIGH находки (certifi, krb5, openssl, busybox, urllib3):**
![Trivy Critical High](../static/screenshots/trivy/03-trivy-image-critical-high.png)

*Полный отчёт: [trivy-image-report.txt](../trivy-reports/trivy-image-report.txt)*

## Alert Triage

| Категория | Находки | Решение | Обоснование |
|---|---|---|---|
| CRITICAL | `certifi` CVE-2026-144304 | **Fix** | Достижимо через `requests`/`urllib3` (проверка TLS). Обновить до `2026.10.18`. |
| HIGH (Alpine) | `krb5-libs`, `libcrypto3`/`libssl3`, `busybox`, `musl`, `sqlite-libs`, `zlib` | **Fix** | Пересобрать образ с новым дайджестом `python:3.10-alpine`. |
| HIGH (Python) | `urllib3`, `wheel`, `setuptools`, `jaraco.context`, `msgpack` | **Fix** | Обновить зависимости. |
| MEDIUM/LOW | `pip`, `setuptools`, `msgpack` и др. | **Fix** (вторично) | Обновить после CRITICAL/HIGH. |
| UNKNOWN | `krb5` CVE-2026-155441 | **Acknowledge** | Серьёзность неизвестна; задокументировать как принятый риск с датой пересмотра. |
| Секреты | 3 JWT-токена в `sqlmap/lib/utils/jwt.py` | **False Positive** | Примеры в документации, не живые креды. Подавить через `.trivyignore`. |

## Mitigation / Secure Configuration (План исправления)
1. **Немедленно (CRITICAL):** `pip install --upgrade certifi` → `2026.10.18+`.
2. **Высокий приоритет (Python):** `pip install --upgrade urllib3 wheel setuptools jaraco.context msgpack`.
3. **Базовый образ:** пересобрать с новым дайджестом `python:3.10-alpine`, чтобы пропатчить `krb5`, `openssl`, `busybox`, `musl`, `sqlite-libs`, `zlib`.
4. **Ложные срабатывания:** добавить `.trivyignore` с обоснованием для JWT в docstring'ах `sqlmap`.
5. **CI/CD:** добавить `trivy image --severity HIGH,CRITICAL --exit-code 1` как security gate.
6. **Принятый риск:** задокументировать `krb5` CVE-2026-155441 (UNKNOWN severity) и неиспользуемые пакеты с датами пересмотра.

**Главный вывод:** Stage 38 закрыт. Триаж классифицировал все находки: CRITICAL/HIGH исправимы и достижимы; секреты — ложные срабатывания; UNKNOWN — принятый риск. План исправления приоритизирует CRITICAL `certifi` и обновление базового образа. Триаж SCA требует комбинировать серьёзность, достижимость и анализ ложных срабатываний — а не просто сортировать по CVSS.