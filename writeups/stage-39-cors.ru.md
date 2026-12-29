# Stage 39: CORS — Неправильная политика CORS и её последствия

## Challenge Description
Цель этого этапа — разобрать механику CORS (Cross-Origin Resource Sharing) и продемонстрировать последствия неправильно настроенной CORS-политики, которая позволяет чужому origin'у читать ответы сервера. В лабу включены уязвимая конфигурация, попытка эксплуатации и исправление через allowlist origin'ов.

## Vulnerability Analysis / Context
CORS — это механизм браузера, который позволяет серверу явно разрешить cross-origin чтение. По умолчанию Same-Origin Policy блокирует JavaScript с одного origin'а от чтения ответов с другого origin'а. CORS — это способ сервера сказать: «этому origin'у можно читать мои ответы».

Уязвимость возникает, когда сервер **слишком щедр**:
- Отражает `Origin` без проверки.
- Отдаёт `Access-Control-Allow-Origin: *` вместе с `Access-Control-Allow-Credentials: true`.
- Проверяет origin через `startswith` вместо точного сравнения.

В этой лабе сервер отражал любой `Origin` в `Access-Control-Allow-Origin` и ставил `Access-Control-Allow-Credentials: true`.

## Exploitation Steps / Implementation
1. **Уязвимая конфигурация:** в `app.py` функция `add_cors_headers` отражала `Origin` и ставила `Access-Control-Allow-Credentials: true`.
2. **Тестовая страница:** создана `cors-lab/evil.html`, которая делает `fetch('http://app.localhost:5000/api/messages', { credentials: 'include' })`.
3. **Записи в hosts:** добавлены `127.0.0.1 app.localhost` и `127.0.0.1 evil.localhost` в файл `hosts`, чтобы имитировать два origin'а.
4. **Попытка эксплуатации:** залогинились на `http://app.localhost:5000`, открыли `http://evil.localhost:8000/evil.html`.
   - Сервер отразил `Access-Control-Allow-Origin: http://evil.localhost:8000` и `Access-Control-Allow-Credentials: true`.
   - Однако браузер **не отправил** cookie `session` из-за `SameSite=Lax` и cross-site характера запроса (`sec-fetch-site: cross-site`).
   - Ответ — `401 Unauthorized`.
5. **Исправление:** отражение `Origin` заменено на allowlist:
   ```python
   ALLOWED_ORIGINS = {'http://app.localhost:5000'}
   ```
   После исправления `evil.localhost:8000` больше не получает `Access-Control-Allow-Origin`, и браузер блокирует запрос.

## Evidence
**1. Уязвимая конфигурация (до исправления):**
![CORS Vulnerable](../static/screenshots/cors/01-cors-vulnerable.png)

**2. После исправления — CORS заблокирован:**
![CORS Blocked](../static/screenshots/cors/02-cors-blocked.png)

## Alert Triage
- **CORS-мисконфиг подтверждён:** сервер отражал любой `Origin` и разрешал credentials. Это реальная уязвимость — без дополнительных браузерных ограничений любой сайт мог бы читать `/api/messages`.
- **Эксплуатация ограничена слоем браузера:** современные Chrome/Edge блокируют отправку cookie при cross-site запросе с `SameSite=Lax`. Это отдельный слой защиты, а не заслуга CORS.
- **Спящая уязвимость:** мисконфиг может проявиться при других условиях (например, `SameSite=None; Secure`, старые браузеры, смена поддомена/схемы, DNS rebinding).
- **Исправление применено:** allowlist origin'ов вместо отражения.

## Mitigation / Secure Configuration
- **Использовать allowlist доверенных origin'ов** вместо отражения `Origin`.
- **Не использовать `*` с `Access-Control-Allow-Credentials: true`.**
- **Проверять origin точно** (полное совпадение, не `startswith`).
- **CORS — не замена CSRF-защите** — CSRF-токены всё равно нужны для изменяющих состояние запросов.
- **Интеграция в CI/CD:** добавить проверку CORS-заголовков в тесты (например, что только разрешённые origin'ы получают `Access-Control-Allow-Origin`).

**Главный вывод:** Stage 39 закрыт. CORS-мисконфиг (отражение `Origin` + credentials) подтверждён как реальная уязвимость. Браузерный слой `SameSite`/port-binding ограничил эксплуатацию в лабе, но мисконфиг всё равно нужно исправлять — он может проявиться при других условиях. Исправление (allowlist origin'ов) применено и проверено: `evil.localhost:8000` больше не получает `Access-Control-Allow-Origin`, и браузер блокирует чтение.