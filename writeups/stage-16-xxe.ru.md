# XML External Entity (XXE) (Этап 16)

## Описание уязвимости
Приложение содержит функционал импорта XML (`/xml-import`), который позволяет пользователям загружать XML-данные.

Уязвимый код использовал `lxml.etree.XMLParser` с параметрами `resolve_entities=True` и `load_dtd=True`. Такая конфигурация позволяла XML-парсеру обрабатывать внешние сущности, объявленные в директиве `<!DOCTYPE>`. Злоумышленник мог проэксплуатировать это, объявив сущность, указывающую на локальный файл (например, `file:///C:/Windows/win.ini`), заставляя сервер прочитать файл и включить его содержимое в ответ.

## Шаги эксплуатации
1. Выполнен вход в мессенджер.
2. Перехвачен запрос к `/xml-import`.
3. Отправлен POST-запрос с вредоносным XML-пейлоадом, содержащим внешнюю сущность:
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE user [ <!ENTITY xxe SYSTEM "file:///C:/Windows/win.ini"> ]>
   <user><name>&xxe;</name></user>
   ```
4. Сервер распарсил XML, разрешил внешнюю сущность, прочитал файл `win.ini` и вернул его содержимое в ответе.

## Доказательства

### Уязвимый код
![Vulnerable Code](../static/screenshots/xxe/01-xxe-vuln-code.png)

### Эксплойт (Чтение локального файла)
![Exploit](../static/screenshots/xxe/02-xxe-exploit.png)

## Меры защиты (Mitigation)
Для устранения уязвимости XML-парсер был настроен на отключение обработки внешних сущностей и DTD.
1. **Отключение DTD и сущностей:** Парсер обновлен параметрами `load_dtd=False`, `resolve_entities=False` и `no_network=True`.
2. **Безопасный парсинг XML:** Эта конфигурация гарантирует, что парсер игнорирует внешние сущности и не читает локальные файлы и не делает сетевые запросы.

### Исправленный код
```python
parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)
root = etree.fromstring(xml_data, parser=parser)
```

## Доказательства (Защита)

### Исправленный код
![Fixed Code](../static/screenshots/xxe/03-xxe-fixed-code.png)

### Провал атаки (Сущность проигнорирована)
![Blocked](../static/screenshots/xxe/04-xxe-blocked.png)