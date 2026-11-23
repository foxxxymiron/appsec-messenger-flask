# Race Condition (Этап 17)

## Описание уязвимости
В приложении была обнаружена уязвимость Race Condition (TOCTOU — Time-of-Check to Time-of-Use) в функционале перевода кошелька (`/wallet`).

Корневой причиной является разделение проверки баланса (`SELECT`) и обновления баланса (`UPDATE`) на два отдельных запроса к базе данных, с логикой проверки, выполняемой в коде Python между ними. Это создает временное окно, в течение которого несколько параллельных запросов могут прочитать одно и то же устаревшее значение баланса, все пройти проверку и все выполнить списание. Это приводит к двойной трате (double-spending) и отрицательному балансу счета.

## Целевая база данных (Исходное состояние)
До атаки база данных содержала следующих пользователей:
- `attacker`: 100 монет
- `admin`: 50 монет

## Атака Race Condition (Двойная трата)

### Уязвимый код
```python
current_user = conn.execute('SELECT coins FROM users WHERE username = ?', (session['username'],)).fetchone()
if current_user['coins'] < amount:
    return "Ошибка: Недостаточно монет на балансе!"
conn.execute('UPDATE users SET coins = coins - ? WHERE username = ?', (amount, session['username']))
conn.execute('UPDATE users SET coins = coins + ? WHERE username = ?', (amount, recipient))
```

### Вектор атаки
30 параллельных HTTP POST-запросов к `/wallet` были отправлены одновременно с использованием `asyncio.gather()`, все с одной и той же сессионной кукой, пытаясь перевести 100 монет пользователю `admin`.

### Результат
27 из 30 запросов прошли проверку баланса до того, как какой-либо из них зафиксировал обновление. Баланс атакующего упал до **-2600 монет**, а баланс получателя вырос до **2750 монет** — фактически было создано 2700 монет из воздуха.

## Доказательства

### Уязвимый код
![Vulnerable Code](../static/screenshots/rc/01-rc-vulnerable-code.png)

### Скрипт атаки
![Attack Script](../static/screenshots/rc/02-rc-attack-script.png)

### Состояние базы данных после атаки
![Database After Attack](../static/screenshots/rc/03-rc-db-after-attack.png)

## Меры защиты (Mitigation)
Для устранения уязвимости паттерн `SELECT` + проверка в Python + `UPDATE` был заменен на один атомарный `UPDATE`-запрос, который выполняет проверку баланса непосредственно внутри движка базы данных с помощью условия `WHERE coins >= ?`.

СУБД автоматически блокирует строку во время выполнения, что делает невозможным чтение одного и того же устаревшего значения параллельными запросами. Если баланса недостаточно, запрос затрагивает 0 строк (`cursor.rowcount == 0`), и транзакция отклоняется до какого-либо списания.

### Исправленный код
```python
cursor = conn.execute(
    'UPDATE users SET coins = coins - ? WHERE username = ? AND coins >= ?',
    (amount, session['username'], amount)
)
if cursor.rowcount == 0:
    return "Ошибка: Недостаточно монет на балансе!"
conn.execute('UPDATE users SET coins = coins + ? WHERE username = ?', (amount, recipient))
```

## Доказательства (Защита)

### Исправленный код
![Fixed Code](../static/screenshots/rc/04-rc-protected-code.png)

### Провал атаки
После применения исправления тот же скрипт атаки (`exploit_rc.py`) был выполнен повторно со свежим балансом в 100 монет. Только 1 из 30 параллельных запросов succeeded — баланс атакующего достиг ровно 0 (не отрицательного значения), а получатель получил только +100 монет. Атака Race Condition была полностью нейтрализована на уровне базы данных.

![Attack Failed](../static/screenshots/rc/05-rc-attack-failed.png)