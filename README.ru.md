# AppSec Messenger — Flask

[English version](README.md)

Серверный мессенджер на Python и Flask. Часть самостоятельного учебного роудмапа по AppSec.

Это основной проект роудмапа, в котором уязвимости намеренно внедряются, эксплуатируются, а затем устраняются. **Этапы 1–19 завершены.**

## 🎯 Прогресс по роудмапу

- [x] **Этап 1:** Введение в AppSec (Теория)
- [x] **Этап 2:** Основы Python (Теория и практика)
- [x] **Этап 3:** Клиентская часть (HTML/CSS/JS)
- [x] **Этап 4:** Бэкенд на Flask и аутентификация
- [x] **Этап 5:** База данных SQLite и CRUD
- [x] **Этап 6:** SQL-инъекции (UNION-based) и защита
- [x] **Этап 7:** Слепые SQL-инъекции (Time, Boolean, Error) и защита
- [x] **Этап 8:** Межсайтовый скриптинг (Stored XSS) и защита
- [x] **Этап 9:** Межсайтовый скриптинг (DOM XSS) и защита
- [x] **Этап 10:** Подделка межсайтовых запросов (CSRF) и защита
- [x] **Этап 11:** Подделка запросов на стороне сервера (SSRF) и защита
- [x] **Этап 12:** Уязвимости бизнес-логики и защита
- [x] **Этап 13:** Path Traversal (Обход каталогов) и защита
- [x] **Этап 14:** Локальное включение файлов (LFI) и защита
- [x] **Этап 15:** Кликджекинг и защита
- [x] **Этап 16:** Внешние XML-сущности (XXE) и защита
- [x] **Этап 17:** Состояние гонки (Race Condition) и защита
- [x] **Этап 18:** Небезопасные прямые ссылки на объекты (IDOR) и защита
- [x] **Этап 19:** Краевые случаи Path Traversal (Sibling-Prefix Bypass) и защита

## 📝 Отчеты по безопасности
- [Этап 6: SQL-инъекции](writeups/stage-6-sqli.md)
- [Этап 8: Stored XSS](writeups/stage-8-xss.md)
- [Этап 9: DOM XSS](writeups/stage-9-dom-xss.md)
- [Этап 10: CSRF](writeups/stage-10-csrf.md)
- [Этап 11: SSRF](writeups/stage-11-ssrf.md)
- [Этап 12: Бизнес-логика](writeups/stage-12-business-logic.md)
- [Этап 13: Path Traversal](writeups/stage-13-dt.md)
- [Этап 14: Включение файлов](writeups/stage-14-lfi.md)
- [Этап 15: Кликджекинг](writeups/stage-15-clickjacking.md)
- [Этап 16: XXE](writeups/stage-16-xxe.md)
- [Этап 17: Race Condition](writeups/stage-17-race-condition.md)
- [Этап 18: IDOR](writeups/stage-18-idor.md)
- [Этап 19: Краевые случаи Path Traversal](writeups/stage-19-pt-edge.md)

👉 **[Посмотреть все лаборатории PortSwigger и внешние отчеты в репозитории appsec-writeups](https://github.com/foxxxymiron/appsec-writeups)**

## Скриншоты

### Интерфейс входа и чата
![Страница входа](static/screenshots/login.png)
![Страница чата](static/screenshots/chat.png)

## Технологический стек

- Python 3.10+
- Flask 3.1
- Jinja2 (шаблоны)
- SQLite (база данных)
- HTML5, CSS3, Vanilla JavaScript

## Функционал

- Регистрация пользователей с **серверной валидацией**:
  - Имя пользователя (минимум 3 символа)
  - Формат email
  - Пароль (минимум 6 символов)
  - Подтверждение пароля
  - Проверка на дубликат имени пользователя
- Вход с проверкой учетных данных
- Аутентификация на основе сессий (сессии Flask с подписанными cookie)
- Защищенный маршрут `/chat` — доступен только авторизованным пользователям
- Выход из системы (защищен CSRF-токеном и требованием POST-запроса)
- **Постоянное хранение** в SQLite:
  - Таблица `users` — учетные данные и баланс монет
  - Таблица `messages` — история чата
- **API сообщений**:
  - `GET /api/messages` — получение истории сообщений
  - `POST /api/messages` — отправка нового сообщения
- **Смена пароля**:
  - `GET/POST /change-password` — смена пароля пользователя (защищено CSRF-токеном и проверкой авторизации)
- **Загрузка аватара**:
  - `GET/POST /fetch-avatar` — загрузка аватара по URL (защищено от SSRF)
- **Кошелек**:
  - `GET/POST /wallet` — перевод монет между пользователями (защищено от логических ошибок и состояний гонки)
- **Просмотр файлов**:
  - `GET /view-file` — просмотр файлов из директории static (защищено от Directory Traversal)
- **Динамические страницы**:
  - `GET /page` — рендеринг динамических страниц (защищено от File Inclusion с помощью белого списка)
- **Импорт XML**:
  - `POST /xml-import` — импорт XML-данных (защищено от XXE)
- **Лаборатории по безопасности (намеренно уязвимые):**
  - SQL-инъекции (UNION-based) в `/login` и `/search` (Защищено).
  - Слепые SQL-инъекции в `/login` (Защищено).
  - Stored XSS в `chat.js` через `innerHTML` (Защищено).
  - DOM XSS в `chat.html` через `innerHTML` (Защищено).
  - CSRF в `/change-password` и `/logout` (Защищено с помощью CSRF-токенов и принудительного POST).
  - SSRF в `/fetch-avatar` (Защищено с помощью валидации URL).
  - Логическая ошибка в `/wallet` (Защищено с помощью серверной валидации).
  - Directory Traversal в `/view-file` (Защищено с помощью нормализации пути).
  - File Inclusion в `/page` (Защищено с помощью белого списка).
  - Кликджекинг на действия в UI (Защищено с помощью HTTP-заголовков безопасности).
  - XXE в `/xml-import` (Защищено с помощью безопасных настроек XML-парсера).
  - Race Condition в `/wallet` (Защищено с помощью атомарного SQL UPDATE).
  - IDOR в `/change-password` (Защищено с помощью проверки авторизации).
  - Краевой случай Path Traversal (Sibling-Prefix) в `/view-file` (Защищено добавлением разделителя пути в проверку префикса).

## Ограничения (по дизайну)

- Пароли хранятся **в открытом виде**.
  → Хеширование — Этап 45.
- Клиентская валидация **только для UX** — сервер дублирует каждую проверку.
- Сообщения транслируются всем пользователям (приватных бесед пока нет).

## Структура проекта

```text
appsec-messenger-flask/
├── app.py                          Flask application
├── init_db.py                      Database initialization script
├── inject_xss.py                   Script to inject XSS payload into DB (Stage 8)
├── inject_clickjacking.py          Script to inject malicious link into DB (Stage 15)
├── exploit_rc.py                   Script to exploit Race Condition (Stage 17)
├── requirements.txt                Python dependencies
├── app.db                          SQLite database (not tracked)
├── attack/
│   ├── clickjacking_realisation.html   Clickjacking exploit PoC (Stage 15)
│   └── xxe_realisation.xml             XXE exploit payload (Stage 16)
├── templates/
│   ├── index.html                  Registration page
│   ├── login.html                  Login page
│   ├── search.html                 Search page (Vulnerable to SQLi in Stage 6)
│   ├── chat.html                   Chat page (Fixed DOM XSS in Stage 9)
│   ├── change_password.html        Password change page (Fixed CSRF in Stage 10)
│   ├── about.html                  About page (LFI test)
│   └── rules.html                  Rules page (LFI test)
├── static/
│   ├── css/
│   │   └── style.css               Styles
│   ├── js/
│   │   ├── auth.js                 Registration form validation
│   │   └── chat.js                 Chat logic (Fixed Stored XSS in Stage 8)
│   ├── img/
│   │   └── fox.png                 Background image
│   └── screenshots/
│       ├── dom-xss/                Stage 9 PoC screenshots
│       ├── csrf/                   Stage 10 PoC screenshots
│       ├── ssrf/                   Stage 11 PoC screenshots
│       ├── blv/                    Stage 12 PoC screenshots
│       ├── dt/                     Stage 13 PoC screenshots
│       ├── lfi/                    Stage 14 PoC screenshots
│       ├── clickjacking/           Stage 15 PoC screenshots
│       ├── xxe/                    Stage 16 PoC screenshots
│       ├── rc/                     Stage 17 PoC screenshots
│       ├── idor/                   Stage 18 PoC screenshots
│       └── pt/                     Stage 19 PoC screenshots
├── writeups/
│   ├── stage-6-sqli.md             SQL Injection report (Stage 6)
│   ├── stage-8-xss.md              Stored XSS report (Stage 8)
│   ├── stage-9-dom-xss.md          DOM XSS report (Stage 9)
│   ├── stage-10-csrf.md            CSRF report (Stage 10)
│   ├── stage-11-ssrf.md            SSRF report (Stage 11)
│   ├── stage-12-business-logic.md  Business Logic report (Stage 12)
│   ├── stage-13-dt.md              Directory Traversal report (Stage 13)
│   ├── stage-14-lfi.md             File Inclusion report (Stage 14)
│   ├── stage-15-clickjacking.md    Clickjacking report (Stage 15)
│   ├── stage-16-xxe.md             XXE report (Stage 16)
│   ├── stage-17-race-condition.md  Race Condition report (Stage 17)
│   ├── stage-18-idor.md            IDOR report (Stage 18)
│   └── stage-19-pt-edge.md         Path Traversal Edge Cases report (Stage 19)
└── venv/                           (not tracked)
```

## Маршруты

| Метод | URL | Описание |
|--------|-----|-------------|
| GET / POST | `/` | Регистрация |
| GET / POST | `/login` | Вход |
| GET | `/chat` | Чат (защищен) |
| GET | `/search` | Поиск сообщений (защищен, SQLi устранен) |
| GET / POST | `/logout` | Выход (требуется POST с CSRF-токеном) |
| GET / POST | `/api/messages` | API сообщений (защищен) |
| GET / POST | `/change-password` | Смена пароля (защищен, CSRF и IDOR устранены) |
| GET / POST | `/fetch-avatar` | Загрузка аватара (защищен, SSRF устранен) |
| GET / POST | `/wallet` | Кошелек (защищен, логические ошибки и race condition устранены) |
| GET | `/view-file` | Просмотр файлов (защищен, Directory Traversal и краевые случаи устранены) |
| GET | `/page` | Динамические страницы (защищен, LFI устранен) |
| POST | `/xml-import` | Импорт XML (защищен, XXE устранен) |

## Как запустить

1. Установите **Python 3.10+**.
2. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/foxxxymiron/appsec-messenger-flask.git
   ```
3. Откройте папку проекта в VS Code.
4. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   ```
5. Активируйте его:
   - Windows: `venv\Scripts\Activate.ps1`
   - Linux/macOS: `source venv/bin/activate`
6. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
7. Инициализируйте базу данных:
   ```bash
   python init_db.py
   ```
8. Запустите сервер:
   ```bash
   python app.py
   ```
9. Откройте `http://127.0.0.1:5000` в браузере.

## Примечания по защите

Все уязвимости, внедренные в ходе роудмапа, были устранены с использованием лучших практик:
- **SQL-инъекции:** Предотвращены с помощью **параметризованных запросов** (`?` плейсхолдеры), которые строго отделяют SQL-код от пользовательского ввода.
- **Stored XSS:** Предотвращен с помощью **безопасных DOM API** (`textContent` вместо `innerHTML`), которые обрабатывают пользовательский ввод как обычный текст и предотвращают выполнение HTML/JS.
- **DOM XSS:** Предотвращен с помощью **безопасных DOM API** (`textContent`) для обработки параметров URL на стороне клиента.
- **CSRF:** Предотвращен путем реализации **паттерна синхронизирующего токена**. Уникальный токен генерируется для каждой сессии, встраивается в формы и проверяется на сервере. Маршруты, изменяющие состояние (например, `/logout`), строго требуют POST-запросов.
- **SSRF:** Предотвращен путем реализации **строгой валидации URL**. Разрешены только протоколы `http/https`, а запросы к localhost/внутренним IP-адресам блокируются.
- **Бизнес-логика:** Предотвращено путем реализации **строгой серверной валидации**. Суммы переводов проверяются на положительность и наличие достаточного баланса.
- **Directory Traversal:** Предотвращен с помощью **нормализации пути** (`os.path.realpath`) и **проверки префикса**, чтобы гарантировать доступ к файлам только внутри разрешенной директории.
- **File Inclusion:** Предотвращен путем реализации **строгого белого списка** разрешенных страниц (`about`, `rules`, `chat`).
- **Кликджекинг:** Предотвращен путем реализации **HTTP-заголовков безопасности** (`X-Frame-Options: DENY` и `Content-Security-Policy: frame-ancestors 'none'`), которые указывают браузеру блокировать встраивание приложения в любой iframe.
- **XXE:** Предотвращен путем настройки XML-парсера с **`load_dtd=False`**, **`resolve_entities=False`** и **`no_network=True`**, что отключает обработку внешних сущностей.
- **Race Condition:** Предотвращен путем замены неатомарной логики проверки и обновления на **один атомарный SQL UPDATE** (`WHERE coins >= ?`), который выполняет проверку и списание в одной операции с базой данных.
- **IDOR:** Предотвращен путем удаления контролируемого клиентом параметра `username` и всегда определения целевой учетной записи из `session['username']`. Явная проверка авторизации отклоняет любой запрос, где `username` не совпадает с пользователем сессии.
- **Краевые случаи Path Traversal:** Предотвращены добавлением разделителя пути (`os.sep`) к базовой директории при проверке префикса. Это не позволяет соседним директориям (например, `static_old`) обходить проверку.

*Вредоносный XSS-пейлоад остается в базе данных, чтобы продемонстрировать, что безопасный рендеринг предотвращает выполнение, даже если вредоносные данные сохранены.*

## Примечания

Клиентская валидация предназначена только для UX — ее можно обойти через DevTools. Реальная валидация реализована **на сервере** (см. `app.py`). Это основной принцип AppSec: **никогда не доверяйте клиенту**.

Заголовки безопасности, такие как `HttpOnly` cookies, безопасный рендеринг DOM и ограничения на встраивание во фреймы, обеспечивают эшелонированную защиту от перехвата сессии, XSS и кликджекинга.

## Автор

- **Иванцов Максим**
- GitHub: [@foxxxymiron](https://github.com/foxxxymiron)