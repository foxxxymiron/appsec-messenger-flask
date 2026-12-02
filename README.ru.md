# AppSec Messenger — Flask

[English version](README.md)

Серверная часть мессенджера на Python и Flask. Часть самостоятельного учебного плана по AppSec.

Это основной проект роудмапа, в котором уязвимости намеренно внедряются, эксплуатируются, а затем исправляются. **Этапы 1-20 завершены.**

## 🎯 Прогресс по роудмапу

- [x] **Этап 1:** Введение в AppSec (Теория)
- [x] **Этап 2:** Основы Python (Теория и практика)
- [x] **Этап 3:** Клиентская часть (HTML/CSS/JS)
- [x] **Этап 4:** Flask Backend & Auth
- [x] **Этап 5:** SQLite Database & CRUD
- [x] **Этап 6:** SQL Injection (UNION) и защита
- [x] **Этап 7:** Blind SQL Injection (Time, Boolean, Error) и защита
- [x] **Этап 8:** Cross-Site Scripting (Stored XSS) и защита
- [x] **Этап 9:** Cross-Site Scripting (DOM XSS) и защита
- [x] **Этап 10:** Cross-Site Request Forgery (CSRF) и защита
- [x] **Этап 11:** Server-Side Request Forgery (SSRF) и защита
- [x] **Этап 12:** Уязвимость бизнес-логики и защита
- [x] **Этап 13:** Path Traversal и защита
- [x] **Этап 14:** File Inclusion (LFI) и защита
- [x] **Этап 15:** Clickjacking и защита
- [x] **Этап 16:** XML External Entity (XXE) и защита
- [x] **Этап 17:** Race Condition и защита
- [x] **Этап 18:** Insecure Direct Object Reference (IDOR) и защита
- [x] **Этап 19:** Path Traversal Edge Cases (Sibling-Prefix Bypass) и защита
- [x] **Этап 20:** API Security (Rate Limiting и BOLA) и защита

## 📝 Отчеты по безопасности
- [Этап 6: SQL Injection](writeups/stage-6-sqli.ru.md)
- [Этап 8: Stored XSS](writeups/stage-8-xss.ru.md)
- [Этап 9: DOM XSS](writeups/stage-9-dom-xss.ru.md)
- [Этап 10: CSRF](writeups/stage-10-csrf.ru.md)
- [Этап 11: SSRF](writeups/stage-11-ssrf.ru.md)
- [Этап 12: Бизнес-логика](writeups/stage-12-business-logic.ru.md)
- [Этап 13: Path Traversal](writeups/stage-13-dt.ru.md)
- [Этап 14: File Inclusion](writeups/stage-14-lfi.ru.md)
- [Этап 15: Clickjacking](writeups/stage-15-clickjacking.ru.md)
- [Этап 16: XXE](writeups/stage-16-xxe.ru.md)
- [Этап 17: Race Condition](writeups/stage-17-race-condition.ru.md)
- [Этап 18: IDOR](writeups/stage-18-idor.ru.md)
- [Этап 19: Path Traversal Edge Cases](writeups/stage-19-pt-edge.ru.md)
- [Этап 20: API Security](writeups/stage-20-api-security.ru.md)

👉 **[Все отчеты по лабораториям PortSwigger лежат в репозитории appsec-writeups](https://github.com/foxxxymiron/appsec-writeups)**

## Скриншоты

### Интерфейс входа и чата
![Страница входа](static/screenshots/login.png)
![Страница чата](static/screenshots/chat.png)

## Стек

- Python 3.10+
- Flask 3.1
- Jinja2 (шаблоны)
- SQLite (база данных)
- HTML5, CSS3, Vanilla JavaScript

## Функционал

- Регистрация с **серверной валидацией**:
  - Логин (минимум 3 символа)
  - Формат email
  - Пароль (минимум 6 символов)
  - Подтверждение пароля
  - Проверка уникальности логина
- Вход с проверкой учетных данных (с ограничением скорости)
- Аутентификация на основе сессий (куки с подписью Flask)
- Защищенный маршрут `/chat` — доступен только авторизованным пользователям
- Выход (защищено CSRF-токеном и требованием POST)
- **Постоянное хранение** в SQLite:
  - Таблица `users` — учетные данные и баланс монет
  - Таблица `messages` — история чата
- **API сообщений**:
  - `GET /api/messages` — получение истории сообщений
  - `POST /api/messages` — отправка нового сообщения
- **Смена пароля**:
  - `GET/POST /change-password` — смена пароля пользователя (защищено CSRF-токеном и проверкой авторизации)
- **Загрузка аватара**:
  - `GET/POST /fetch-avatar` — скачивание аватара по URL (защищено от SSRF)
- **Кошелек**:
  - `GET/POST /wallet` — перевод монет между пользователями (защищено от ошибок логики и Race Condition)
- **Просмотр файлов**:
  - `GET /view-file` — просмотр файлов из директории static (защищено от Directory Traversal и Edge Cases)
- **Динамические страницы**:
  - `GET /page` — рендеринг динамических страниц (защищено от File Inclusion с помощью белого списка)
- **Импорт XML**:
  - `POST /xml-import` — импорт XML-данных (защищено от XXE)
- **Лабораторные по безопасности (Намеренно уязвимые):**
  - SQL-инъекции (UNION) в `/login` и `/search` (Исправлено).
  - Слепые SQL-инъекции в `/login` (Исправлено).
  - Stored XSS в `chat.js` через `innerHTML` (Исправлено).
  - DOM XSS в `chat.html` через `innerHTML` (Исправлено).
  - CSRF в `/change-password` и `/logout` (Исправлено с помощью CSRF-токенов и требования POST).
  - SSRF в `/fetch-avatar` (Исправлено с помощью валидации URL).
  - Ошибка бизнес-логики в `/wallet` (Исправлено с помощью серверной валидации).
  - Directory Traversal в `/view-file` (Исправлено с помощью нормализации пути).
  - File Inclusion в `/page` (Исправлено с помощью белого списка).
  - Clickjacking на UI-действиях (Исправлено с помощью HTTP-заголовков безопасности).
  - XXE в `/xml-import` (Исправлено с помощью безопасных настроек XML-парсера).
  - Race Condition в `/wallet` (Исправлено с помощью атомарного SQL UPDATE).
  - IDOR в `/change-password` (Исправлено с помощью проверки авторизации).
  - Path Traversal Edge Case (Sibling-Prefix) в `/view-file` (Исправлено с помощью проверки префикса с разделителем пути).
  - API Security: Отсутствие Rate Limiting в `/login` (Исправлено с помощью Flask-Limiter).

## Ограничения (специально)

- Пароли хранятся **в открытом виде**.
  → Хеширование — этап 45.
- Клиентская валидация — **только для UX** — сервер дублирует каждую проверку.
- Сообщения транслируются всем пользователям (приватных диалогов пока нет).

## Структура проекта

```text
appsec-messenger-flask/
├── app.py                          Flask-приложение
├── init_db.py                      Скрипт инициализации БД
├── inject_xss.py                   Скрипт для внедрения XSS в БД (Этап 8)
├── inject_clickjacking.py          Скрипт для внедрения вредоносной ссылки в БД (Этап 15)
├── exploit_rc.py                   Скрипт эксплуатации Race Condition (Этап 17)
├── bruteforce_test.py              Скрипт брутфорса логина (Этап 20)
├── requirements.txt                Зависимости Python
├── app.db                          База данных SQLite (не отслеживается)
├── attack/
│   ├── clickjacking_realisation.html   PoC эксплойта Clickjacking (Этап 15)
│   └── xxe_realisation.xml             Пейлоад XXE (Этап 16)
├── templates/
│   ├── index.html                  Страница регистрации
│   ├── login.html                  Страница входа
│   ├── search.html                 Страница поиска (Уязвима к SQLi на Этапе 6)
│   ├── chat.html                   Страница чата (DOM XSS исправлен на Этапе 9)
│   ├── change_password.html        Страница смены пароля (CSRF исправлен на Этапе 10)
│   ├── about.html                  Страница "О нас" (Тест LFI)
│   └── rules.html                  Страница "Правила" (Тест LFI)
├── static/
│   ├── css/
│   │   └── style.css               Стили
│   ├── js/
│   │   ├── auth.js                 Валидация формы регистрации
│   │   └── chat.js                 Логика чата (Stored XSS исправлен на Этапе 8)
│   ├── img/
│   │   └── fox.png                 Фоновое изображение
│   └── screenshots/
│       ├── dom-xss/                Скриншоты PoC для Этапа 9
│       ├── csrf/                   Скриншоты PoC для Этапа 10
│       ├── ssrf/                   Скриншоты PoC для Этапа 11
│       ├── blv/                    Скриншоты PoC для Этапа 12
│       ├── dt/                     Скриншоты PoC для Этапа 13
│       ├── lfi/                    Скриншоты PoC для Этапа 14
│       ├── clickjacking/           Скриншоты PoC для Этапа 15
│       ├── xxe/                    Скриншоты PoC для Этапа 16
│       ├── rc/                     Скриншоты PoC для Этапа 17
│       ├── idor/                   Скриншоты PoC для Этапа 18
│       ├── pt/                     Скриншоты PoC для Этапа 19
│       └── api/                    Скриншоты PoC для Этапа 20
├── writeups/
│   ├── stage-6-sqli.ru.md          Отчет по SQL Injection (Этап 6)
│   ├── stage-8-xss.ru.md           Отчет по Stored XSS (Этап 8)
│   ├── stage-9-dom-xss.ru.md       Отчет по DOM XSS (Этап 9)
│   ├── stage-10-csrf.ru.md         Отчет по CSRF (Этап 10)
│   ├── stage-11-ssrf.ru.md         Отчет по SSRF (Этап 11)
│   ├── stage-12-business-logic.ru.md Отчет по бизнес-логике (Этап 12)
│   ├── stage-13-dt.ru.md           Отчет по Path Traversal (Этап 13)
│   ├── stage-14-lfi.ru.md          Отчет по File Inclusion (Этап 14)
│   ├── stage-15-clickjacking.ru.md Отчет по Clickjacking (Этап 15)
│   ├── stage-16-xxe.ru.md          Отчет по XXE (Этап 16)
│   ├── stage-17-race-condition.ru.md Отчет по Race Condition (Этап 17)
│   ├── stage-18-idor.ru.md         Отчет по IDOR (Этап 18)
│   ├── stage-19-pt-edge.ru.md      Отчет по Path Traversal Edge Cases (Этап 19)
│   └── stage-20-api-security.ru.md Отчет по API Security (Этап 20)
└── venv/                           (не отслеживается)
```

## Маршруты

| Метод | URL | Описание |
|--------|-----|-------------|
| GET / POST | `/` | Регистрация |
| GET / POST | `/login` | Вход (с ограничением скорости) |
| GET | `/chat` | Чат (защищен) |
| GET | `/search` | Поиск сообщений (защищен, SQLi исправлен) |
| GET / POST | `/logout` | Выход (требуется POST с CSRF-токеном) |
| GET / POST | `/api/messages` | API сообщений (защищен) |
| GET / POST | `/change-password` | Смена пароля (защищен, CSRF и IDOR исправлены) |
| GET / POST | `/fetch-avatar` | Загрузка аватара (защищен, SSRF исправлен) |
| GET / POST | `/wallet` | Кошелек (защищен, ошибка логики и Race Condition исправлены) |
| GET | `/view-file` | Просмотр файлов (защищен, DT и Edge Cases исправлены) |
| GET | `/page` | Динамические страницы (защищен, LFI исправлен) |
| POST | `/xml-import` | Импорт XML (защищен, XXE исправлен) |

## Как запустить

1. Установить **Python 3.10+**.
2. Клонировать репозиторий:
   ```bash
   git clone https://github.com/foxxxymiron/appsec-messenger-flask.git
   ```
3. Открыть папку проекта в VS Code.
4. Создать виртуальное окружение:
   ```bash
   python -m venv venv
   ```
5. Активировать:
   - Windows: `venv\Scripts\Activate.ps1`
   - Linux/macOS: `source venv/bin/activate`
6. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```
7. Инициализировать базу данных:
   ```bash
   python init_db.py
   ```
8. Запустить сервер:
   ```bash
   python app.py
   ```
9. Открыть `http://127.0.0.1:5000` в браузере.

## Примечания по защите

Все уязвимости, внедренные в ходе роудмапа, были исправлены с использованием лучших практик:
- **SQL-инъекции:** Защищены с помощью **Параметризованных запросов** (плейсхолдеры `?`), которые строго разделяют SQL-код и ввод пользователя.
- **Stored XSS:** Защищен с помощью **Безопасных DOM API** (`textContent` вместо `innerHTML`), которые обрабатывают ввод пользователя как чистый текст и предотвращают выполнение HTML/JS.
- **DOM XSS:** Защищен с помощью **Безопасных DOM API** (`textContent`) для обработки параметров URL на стороне клиента.
- **CSRF:** Защищен с помощью внедрения **Synchronizer Token Pattern** (паттерн синхронизации токенов). Уникальный токен генерируется для каждой сессии, встраивается в формы и проверяется на сервере. Маршруты, изменяющие состояние (например, `/logout`), строго требуют POST-запросов.
- **SSRF:** Защищен с помощью **строгой валидации URL**. Разрешены только протоколы `http/https`, а запросы к localhost и внутренним IP блокируются.
- **Бизнес-логика:** Защищена с помощью **строгой серверной валидации**. Суммы переводов проверяются на положительность и наличие достаточного баланса.
- **Directory Traversal:** Защищен с помощью **нормализации пути** (`os.path.realpath`) и **проверки префикса**, чтобы гарантировать доступ к файлам только внутри разрешенной директории.
- **File Inclusion:** Защищен с помощью **строгого белого списка** разрешенных страниц (`about`, `rules`, `chat`).
- **Clickjacking:** Защищен с помощью **HTTP-заголовков безопасности** (`X-Frame-Options: DENY` и `Content-Security-Policy: frame-ancestors 'none'`), которые дают браузеру указание блокировать встраивание приложения в любой iframe.
- **XXE:** Защищен с помощью настройки XML-парсера с параметрами **`load_dtd=False`**, **`resolve_entities=False`** и **`no_network=True`**, что отключает обработку внешних сущностей.
- **Race Condition:** Защищена с помощью замены неатомарной логики проверки и обновления на **один атомарный SQL UPDATE** (`WHERE coins >= ?`), который выполняет проверку и списание за одну операцию базы данных.
- **IDOR:** Защищен с помощью удаления клиентского параметра `username` и всегда определения целевого аккаунта из `session['username']`. Явная проверка авторизации отклоняет любой запрос, где `username` не совпадает с пользователем сессии.
- **Path Traversal Edge Cases:** Защищен с помощью добавления разделителя пути (`os.sep`) к базовой директории при проверке префикса. Это предотвращает обход проверки через соседние директории (например, `static_old`).
- **API Security (Rate Limiting):** Защищен с помощью интеграции **Flask-Limiter**. Маршрут `/login` ограничен 5 запросами в минуту на IP-адрес, блокируя брутфорс-атаки.

*Вредоносный пейлоад XSS остается в базе данных, чтобы продемонстрировать, что безопасный рендеринг предотвращает выполнение, даже если вредоносные данные сохранены.*

## Примечания

Клиентская валидация предназначена только для UX — ее можно обойти через DevTools. Настоящая валидация реализована **на сервере** (см. `app.py`). Это главный принцип AppSec: **никогда не доверяй клиенту**.

Заголовки безопасности, такие как `HttpOnly` куки, безопасный рендеринг DOM и ограничения на встраивание во фреймы, обеспечивают эшелонированную защиту (Defense in Depth) от угонов сессий, XSS и Clickjacking.

## Автор

- **Иванцов Максим**
- GitHub: [@foxxxymiron](https://github.com/foxxxymiron)