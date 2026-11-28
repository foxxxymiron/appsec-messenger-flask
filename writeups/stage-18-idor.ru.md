# IDOR (Stage 18)

## Описание уязвимости
В приложении обнаружена уязвимость Insecure Direct Object Reference (IDOR) в функционале смены пароля (`/change-password`).

Первопричина в том, что эндпоинт определяет целевой аккаунт по управляемому пользователем параметру (`username` в теле POST-запроса), а не по аутентифицированной сессии. Сервер проверяет, что запросивший залогинен (authentication), но никак не проверяет, что изменяемый аккаунт принадлежит именно ему (authorization). В результате любой аутентифицированный пользователь может сменить пароль любого другого аккаунта, включая привилегированный `admin`, просто подставив нужное значение `username` в запрос.

## Исходное состояние базы данных
До атаки в базе были следующие пользователи:
- `attacker`: пароль `123456` (обычный пользователь)
- `admin`: пароль `123456` (привилегированный пользователь)

## Атака IDOR (захват аккаунта через смену пароля)

### Уязвимый код
```python
target_user = request.form.get('username', session['username'])
new_password = request.form.get('new_password')
if new_password:
    conn.execute(
        'UPDATE users SET password = ? WHERE username = ?',
        (new_password, target_user)
    )
```

### Вектор атаки
Под учётной записью `attacker` с низкими привилегиями из консоли DevTools браузера был отправлен одиночный POST-запрос на `/change-password`. Запрос использовал собственные валидные session cookie и CSRF-токен атакующего, но параметр `username` был установлен в `admin`:

```javascript
fetch('/change-password', {
  method: 'POST',
  headers: {'Content-Type': 'application/x-www-form-urlencoded'},
  body: 'csrf_token=' + document.querySelector('[name=csrf_token]').value + '&username=admin&new_password=hacked123'
})
```

### Результат
Сервер выполнил `UPDATE users SET password = 'hacked123' WHERE username = 'admin'` и вернул сообщение об успехе. Пароль аккаунта `admin` был изменён на `hacked123`, что дало атакующему полный контроль над привилегированным аккаунтом. Изменение подтверждено по таблице `users` и входом под `admin` с новым паролем.

## Доказательства

### Уязвимый код
![Уязвимый код](../static/screenshots/idor/01-idor-vulnerable-change-password.png)

### Запрос атаки в консоли браузера
![Запрос атаки в консоли](../static/screenshots/idor/02-idor-attack-console.png)

### Состояние базы данных после атаки
![База данных после атаки](../static/screenshots/idor/03-idor-admin-password-changed.png)

## Устранение
Для закрытия уязвимости эндпоинт больше не принимает целевой аккаунт из клиентского ввода: изменяемый аккаунт всегда берётся из аутентифицированной сессии (`session['username']`). Дополнительно добавлена явная проверка авторизации: если в запросе присутствует параметр `username`, не совпадающий с пользователем сессии, запрос отклоняется с HTTP 403 до выполнения каких-либо операций с базой данных.

### Исправленный код
```python
target_user = request.form.get('username')
if target_user and target_user != session['username']:
    return "Ошибка: попытка изменить чужой пароль отклонена (IDOR заблокирован)!", 403
new_password = request.form.get('new_password')
if new_password:
    conn.execute(
        'UPDATE users SET password = ? WHERE username = ?',
        (new_password, session['username'])
    )
```

## Доказательства (защита)

### Заблокированная атака
После применения исправления тот же самый POST-запрос (`username=admin`, `new_password=hacked123`, сессия атакующего) был повторён из консоли браузера. Сервер отклонил его с HTTP 403 и сообщением «попытка изменить чужой пароль отклонена (IDOR заблокирован)». Пароль `admin` в таблице `users` остался неизменным, что подтверждает полное устранение IDOR.

![Заблокированная атака](../static/screenshots/idor/04-idor-attack-blocked-after-fix.png)