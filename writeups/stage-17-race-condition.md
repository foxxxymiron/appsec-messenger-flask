# Race Condition (Stage 17)

## Vulnerability Description
The application was found vulnerable to a Race Condition (TOCTOU — Time-of-Check to Time-of-Use) in the wallet transfer functionality (`/wallet`). 

The root cause is the separation of the balance check (`SELECT`) and the balance update (`UPDATE`) into two distinct database queries, with the validation logic performed in Python code between them. This creates a time window during which multiple parallel requests can read the same stale balance value, all pass the check, and all execute the debit. This results in double-spending and a negative account balance.

## Target Database (Initial State)
Before the attack, the database contained the following users:
- `attacker`: 100 coins
- `admin`: 50 coins

## Race Condition Attack (Double-Spending)

### Vulnerable Code
```python
current_user = conn.execute('SELECT coins FROM users WHERE username = ?', (session['username'],)).fetchone()
if current_user['coins'] < amount:
    return "Ошибка: Недостаточно монет на балансе!"
conn.execute('UPDATE users SET coins = coins - ? WHERE username = ?', (amount, session['username']))
conn.execute('UPDATE users SET coins = coins + ? WHERE username = ?', (amount, recipient))
```

### Attack Vector
30 parallel HTTP POST requests to `/wallet` were sent simultaneously using `asyncio.gather()`, all sharing the same session cookie and attempting to transfer 100 coins to `admin`.

### Result
27 out of 30 requests passed the balance check before any of them committed the update. The attacker's balance dropped to **-2600 coins**, and the recipient's balance increased to **2750 coins** — effectively creating 2700 coins out of thin air.

## Evidence

### Vulnerable Code
![Vulnerable Code](../static/screenshots/rc/01-rc-vulnerable-code.png)

### Attack Script
![Attack Script](../static/screenshots/rc/02-rc-attack-script.png)

### Database State After Attack
![Database After Attack](../static/screenshots/rc/03-rc-db-after-attack.png)

## Mitigation
To fix the vulnerability, the separate `SELECT` + Python check + `UPDATE` pattern was replaced with a single atomic `UPDATE` query that performs the balance check directly inside the database engine using the `WHERE coins >= ?` clause. 

The DBMS automatically locks the row during execution, making it impossible for parallel requests to read the same stale value. If the balance is insufficient, the query affects 0 rows (`cursor.rowcount == 0`), and the transaction is rejected before any debit occurs.

### Fixed Code
```python
cursor = conn.execute(
    'UPDATE users SET coins = coins - ? WHERE username = ? AND coins >= ?',
    (amount, session['username'], amount)
)
if cursor.rowcount == 0:
    return "Ошибка: Недостаточно монет на балансе!"
conn.execute('UPDATE users SET coins = coins + ? WHERE username = ?', (amount, recipient))
```

## Evidence (Defense)

### Fixed Code
![Fixed Code](../static/screenshots/rc/04-rc-protected-code.png)

### Exploit Failed
After applying the fix, the same attack script (`exploit_rc.py`) was executed again with a fresh balance of 100 coins. Only 1 out of 30 parallel requests succeeded — the attacker's balance reached exactly 0 (not negative), and the recipient received only +100 coins. The Race Condition attack was fully neutralized at the database level.

![Attack Failed](../static/screenshots/rc/05-rc-attack-failed.png)