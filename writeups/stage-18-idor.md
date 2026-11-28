# Insecure Direct Object Reference (Stage 18)

## Vulnerability Description
The application was found vulnerable to Insecure Direct Object Reference (IDOR) in the password change functionality (`/change-password`).

The root cause is that the endpoint determines the target account from a user-controlled parameter (`username` in the POST body) instead of the authenticated session. The server verifies that the requester is logged in (authentication) but never verifies that the account being modified actually belongs to the requester (authorization). As a result, any authenticated user can change the password of any other account, including the privileged `admin` account, simply by substituting the `username` value in the request.

## Target Database (Initial State)
Before the attack, the database contained the following users:
- `attacker`: password `123456` (regular user)
- `admin`: password `123456` (privileged user)

## IDOR Attack (Account Takeover via Password Change)

### Vulnerable Code
```python
target_user = request.form.get('username', session['username'])
new_password = request.form.get('new_password')
if new_password:
    conn.execute(
        'UPDATE users SET password = ? WHERE username = ?',
        (new_password, target_user)
    )
```

### Attack Vector
Authenticated as the low-privileged user `attacker`, a single POST request to `/change-password` was sent from the browser DevTools console. The request reused the attacker's own valid session cookie and CSRF token, but the `username` parameter was set to `admin`:

```javascript
fetch('/change-password', {
  method: 'POST',
  headers: {'Content-Type': 'application/x-www-form-urlencoded'},
  body: 'csrf_token=' + document.querySelector('[name=csrf_token]').value + '&username=admin&new_password=hacked123'
})
```

### Result
The server executed `UPDATE users SET password = 'hacked123' WHERE username = 'admin'` and returned a success message. The `admin` account password was changed to `hacked123`, giving the attacker full control over the privileged account. The change was confirmed in the `users` table and by logging in as `admin` with the new password.

## Evidence

### Vulnerable Code
![Vulnerable Code](../static/screenshots/idor/01-idor-vulnerable-change-password.png)

### Attack Request in Browser Console
![Attack Console](../static/screenshots/idor/02-idor-attack-console.png)

### Database State After Attack
![Database After Attack](../static/screenshots/idor/03-idor-admin-password-changed.png)

## Mitigation
To fix the vulnerability, the endpoint no longer accepts the target account from client input. The account to be modified is always taken from the authenticated session (`session['username']`). Additionally, an explicit authorization check was added: if the request contains a `username` parameter that does not match the session user, the request is rejected with HTTP 403 before any database operation is performed.

### Fixed Code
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

## Evidence (Defense)

### Blocked Attack
After applying the fix, the exact same POST request (`username=admin`, `new_password=hacked123`, attacker's session) was repeated from the browser console. The server rejected it with HTTP 403 and the message "попытка изменить чужой пароль отклонена (IDOR заблокирован)". The `admin` password in the `users` table remained unchanged, confirming that the IDOR was fully neutralized.

![Attack Blocked](../static/screenshots/idor/04-idor-attack-blocked-after-fix.png)