# Stage 32: DAST — Разбор отчёта OWASP ZAP

## Challenge Description
Цель этого этапа — проанализировать HTML-отчёт OWASP ZAP, полученный на Stage 31, разобрать 6 WARN-NEW алертов и дать рекомендации по исправлению. Код и конфигурация в этом этапе не меняются.

## Vulnerability Analysis / Context
Базовое сканирование ZAP — пассивное, на основе паука. Оно выявляет проблемы конфигурационного уровня (заголовки, CSP, обработка ошибок), а не эксплуатирует бизнес-логику. Отчёт (`zap-report.html`) содержит разделы Summary, Insights и Alert Detail. Анализ сфокусирован на 6 WARN-NEW из Stage 31, плюс информационный алерт для контекста.

## Exploitation Steps / Implementation
1. Открыт `zap-reports/zap-report.html`, сгенерированный `zap-baseline.py` (Stage 31).
2. Проверена сводка: High 0, Medium 5, Low 4, Informational 1, False Positives 0.
3. Разобраны 6 WARN-NEW из консольного вывода:
   - `X-Content-Type-Options Header Missing` (x6)
   - `Information Disclosure - Debug Error Messages` (x1, 500 на `/login`)
   - `Server Leaks Version Information` (x9)
   - `CSP: Failure to Define Directive with No Fallback` (x28)
   - `Absence of Anti-CSRF Tokens` (x4)
   - `Application Error Disclosure` (x1, 500 на `/login`)
4. Каждый классифицирован как реальная проблема или false positive, даны рекомендации.

## Evidence
**1. Сводка HTML-отчёта ZAP:**
![ZAP HTML Report](../static/screenshots/owasp-zap/07-zap-html-report.png)

**2. Сводка консольного вывода (WARN-NEW: 6, PASS: 55, FAIL: 0):**
![ZAP Baseline Summary](../static/screenshots/owasp-zap/06-zap-baseline-summary.png)

## Alert Triage

| # | Алерт | Риск | Инстансы | Реальная проблема? | Рекомендация |
|---|---|---|---|---|---|
| 1 | X-Content-Type-Options Header Missing | Low | Systemic (6) | Да | Добавить `X-Content-Type-Options: nosniff` в `add_security_headers` |
| 2 | Information Disclosure - Debug Error Messages | Low | 1 (`/login` 500) | Да | Убрать отладочный вывод/traceback; отдавать общую страницу 500 |
| 3 | Server Leaks Version Information | Low | Systemic (9) | Да (прод) | Скрыть или обобщить заголовок `Server` (например, за reverse proxy) |
| 4 | CSP: Failure to Define Directive with No Fallback | Medium | Systemic (28) | Да | Определить `form-action`, `base-uri` в CSP |
| 5 | Absence of Anti-CSRF Tokens | Medium | 4 (`/`, `/login`) | **False Positive** | Формы регистрации/логина не выполняют действий от имени аутентифицированного пользователя; `/change-password` и `/logout` уже защищены (Stage 10) |
| 6 | Application Error Disclosure | Low | 1 (`/login` 500) | Да | То же, что #2: кастомная страница ошибки, без stack trace в ответе |

## Mitigation / Secure Configuration
- **Заголовки:** добавить `X-Content-Type-Options: nosniff`; расширить CSP (`default-src 'self'`, `script-src 'self'`, `style-src 'self'`, `form-action 'self'`, `base-uri 'self'`).
- **Обработка ошибок:** заменить дефолтную 500-ю Flask на кастомный обработчик, который логирует детали на сервере и отдаёт общую страницу.
- **Server header:** в продакшене скрыть или обобщить `Server` через reverse proxy.
- **CSRF:** пометить как false positive для регистрации/логина; оставить CSRF-токены для `/change-password` и `/logout`.
- **Примечание про 500 на `/login`:** ZAP вызвал 500, отправив некорректный POST. Это реальная проблема устойчивости — приложение должно корректно обрабатывать некорректный ввод.

**Главный вывод:** базовый отчёт ZAP полезен для гигиены конфигурации (заголовки, CSP, раскрытие ошибок), но даёт false positives на формах, не требующих CSRF-защиты. Перед действиями нужен ручной триаж. Код в этом этапе не менялся; рекомендации отложены до этапов харденинга (43–44).