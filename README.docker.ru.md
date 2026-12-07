# Запуск мессенджера в Docker

## Сборка образа
```bash
docker build -t appsec-messenger .
```

## Запуск контейнера
```bash
docker run -p 5000:5000 appsec-messenger
```
Приложение будет доступно по адресу `http://127.0.0.1:5000`.

## Альтернативный запуск (готовый образ из Docker Hub)

Если вы не хотите собирать образ локально, можно скачать готовый:

```bash
docker pull foxxxymiron/appsec-messenger:latest
docker run -p 5000:5000 foxxxymiron/appsec-messenger:latest
```

## Безопасность контейнера
- Используется минимальный базовый образ `python:3.10-alpine`.
- Приложение запускается от непривилегированного пользователя `appuser` (не от `root`).
- В образ не копируются лишние файлы (`venv`, `app.db`, `.git`) благодаря `.dockerignore`.