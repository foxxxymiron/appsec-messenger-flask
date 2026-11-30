# Краевые случаи Path Traversal (Этап 19)

## Описание уязвимости
Исправление уязвимости Path Traversal на Этапе 13 использовало `os.path.realpath()` и проверку префикса (`startswith(base_dir)`). В этой проверке отсутствует разделитель пути. В результате соседние директории, имя которых начинается с имени базовой (например, `static_old` для `static`), обходят проверку. Файл `static_old/secret.txt` считается валидным, так как строка начинается с `.../static`.

## Шаги эксплуатации
1. Создана локальная фикстура: `mkdir static_old` и `echo "SECRET_KEY = '12345'" > static_old/secret.txt`. Директория `static_old/` добавлена в `.gitignore`.
2. Переход по URL: `http://127.0.0.1:5000/view-file?file=../static_old/secret.txt`
3. Сервер вернул HTTP 200 и отобразил содержимое `secret.txt`, что доказывает чтение файла вне корня `static`.

## Доказательства

### Sibling-Prefix Bypass (До исправления)
![Обход](../static/screenshots/pt-edge/01-sibling-bypass.png)

## Меры защиты
Проверка префикса в `app.py` обновлена для включения разделителя пути:
```python
if not (filepath == base_dir or filepath.startswith(base_dir + os.sep)):
    return "Доступ запрещен", 403
```

### Исправленная защита (После исправления)
![Защита](../static/screenshots/pt/02-hardened-fix.png)