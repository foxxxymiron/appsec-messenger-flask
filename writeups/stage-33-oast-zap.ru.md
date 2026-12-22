# Stage 33: DAST — Интеграция OAST с ZAP

## Challenge Description
Цель этого этапа — познакомиться с подходом OAST (Out-of-Band Application Security Testing) и интегрировать OAST-сервер с OWASP ZAP для поиска слепых уязвимостей (blind SSRF, blind XXE, blind command injection, blind SQLi) в локальном Flask-мессенджере.

## Vulnerability Analysis / Context
OAST добавляет второй канал связи. Вместо того чтобы полагаться на HTTP-ответ, тестировщик передаёт payload, указывающий на контролируемый слушатель (OAST-сервер). Если приложение уязвимо, оно само делает исходящий запрос (DNS, HTTP и т.д.) к слушателю, который фиксирует взаимодействие и доказывает уязвимость. Это особенно полезно для слепых уязвимостей, которые не проявляются в ответе.

Для работы OAST нужны:
- Уникальный домен/токен для каждого теста (например, `<token>.oast.live`).
- Слушатель (OAST-сервер), который фиксирует входящие взаимодействия.
- Уязвимое приложение, которое реально обрабатывает payload и инициирует исходящий запрос.

## Exploitation Steps / Implementation
1. **Настройка OAST:** Установлен аддон OAST Support в ZAP, в качестве сервиса активного сканирования настроен Interactsh (`https://oast.live`).
2. **Проверка слушателя:** Сгенерирован payload через «Новая полезная нагрузка», открыт в браузере — подтверждено появление callback'а во вкладке OAST (DNS- и HTTP-взаимодействия).
3. **Проверка egress:** Проверено, что приложение может выходить в интернет из контейнера: `docker compose exec app python -c "import urllib.request; print(urllib.request.urlopen('http://<token>.oast.live').status)"` вернул `200`.
4. **Аутентифицированный Active Scan:** Настроен контекст с ручной аутентификацией и активной HTTP-сессией (cookie `session` помечена как session token). Запущен Active Scan по `http://127.0.0.1:5000` с включённым OAST.
5. **Результаты:** За время сканирования OOB-callback'ов от приложения не зафиксировано. Пассивные алерты (CSP, X-Content-Type-Options, Server leak и т.д.) сгенерированы как обычно.

## Evidence
**1. OAST-callback'и в ZAP (Interactsh, DNS/HTTP-взаимодействия):**
![ZAP OAST Callbacks](../static/screenshots/owasp-zap/08-zap-oast-callbacks.png)

**2. Сводка оповещений ZAP (15 алертов: Medium, Low, Info):**
![ZAP Alerts Summary](../static/screenshots/owasp-zap/09-zap-alerts-summary.png)

**3. Активная HTTP-сессия, использованная сканером:**
![ZAP HTTP Sessions](../static/screenshots/owasp-zap/10-zap-http-sessions.png)

## Alert Triage
Сгенерированы следующие пассивные алерты (те же проблемы конфигурации, что и на Stage 32):
- CSP: Failure to Define Directive with No Fallback — Medium
- CSP: style-src unsafe-inline — Medium
- CSP: Wildcard Directive — Medium
- CSP: script-src unsafe-inline — Medium
- Absence of Anti-CSRF Tokens — Medium (false positive на формах регистрации/логина)
- X-Content-Type-Options Header Missing — Low
- Server Leaks Version Information — Low
- Authentication Request Identified — Informational

## Mitigation / Secure Configuration
- **Инфраструктура OAST:** Interactsh настроен и проверен (callback от браузера + проверка egress). Out-of-band канал работает.
- **Прикладные OOB-callback'и:** За время аутентифицированного Active Scan не зафиксированы. Blind SSRF / XXE / command injection / SQLi на покрытой поверхности не подтверждены.
- **Пассивные находки:** Реальные конфигурационные слабости (CSP, X-Content-Type-Options, Server leak) — рекомендации как на Stage 32.
- **Методологическое замечание:** Отключение защит — не метод поиска слепых уязвимостей. OAST ищет то, что не видно в ответе; он не проверяет, блокирует ли защита payload.

**Главный вывод:** Stage 33 закрыт. OAST-канал (Interactsh) реализован и проверен, аутентифицированный Active Scan завершён. Отсутствие callback'ов от приложения — это результат (blind OAST-синк не подтверждён), а не провал OAST.