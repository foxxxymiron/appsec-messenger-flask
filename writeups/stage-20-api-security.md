# API Security (Stage 20)

## Vulnerability Description
The application was found vulnerable to two main API security issues:
1. **Missing Rate Limiting:** The `/login` endpoint had no restrictions on the number of requests, allowing an attacker to perform a brute-force attack to guess user passwords.
2. **Broken Object Level Authorization (BOLA):** The `/change-password` endpoint (fixed in Stage 18) allowed users to change other users' passwords by manipulating the `username` parameter.

## Exploitation Steps (Rate Limiting)

### 1. Brute-Force Attack (Before Mitigation)
A Python script was used to perform a sequential brute-force attack against the `/login` endpoint for the `admin` user. The script iterated through 6-digit numeric passwords (from `000000` to `999999`).

**Result:** The password `123456` was successfully found after 123,457 attempts. The total time was approximately 920 seconds (15 minutes). Because there was no rate limiting, the server processed every request without blocking or slowing down the attacker.

### 2. Mitigation (Flask-Limiter)
To prevent brute-force attacks, `Flask-Limiter` was integrated into the application. The `/login` endpoint was restricted to **5 requests per minute** per IP address.

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://"
)

@app.route('/login', methods=['GET', 'POST'])
@limiter.limit("5 per minute")
def login():
    # ...
```

### 3. Brute-Force Attack (After Mitigation)
The same brute-force script was executed again. After 5 requests, the server responded with `429 Too Many Requests`, blocking further attempts.

**Result:** The attack was stopped at the 5th attempt. The script received a `429` status code, and the password was not found.

## API Authorization Audit (Steps 2 & 3)

### 1. BOLA / IDOR (API1)
- **Route:** `/change-password` (Stage 18).
- **Vulnerability:** The server accepted a `username` parameter from the client, allowing any authenticated user to change the password of another user (e.g., `admin`).
- **Mitigation:** The server now ignores the `username` parameter and uses `session['username']`. An explicit check rejects requests where `username != session['username']`.

### 2. Mass Assignment (API3: BOPLA)
- **Route:** `/register` and `/change-password`.
- **Check:** The server does not accept or process extra fields like `role=admin`. The registration form only extracts `username`, `email`, `password`, and `confirmPassword`. No mass assignment vulnerability was found.

### 3. Method-Based Access Control (API5: BFLA)
- **Route:** `/admin` (hypothetical).
- **Check:** In the lab environment, the admin panel (if present) would require a role check. In the current application, there is no admin panel, but the pattern is covered in the IDOR lab (Stage 18, lab 06).

### 4. Route Authorization Audit
All private routes were audited to ensure they require a valid session.

| Route | Requires Session? | Response Without Session | Verdict |
| :--- | :--- | :--- | :--- |
| `/chat` | Yes | 302 (redirect to login) | Normal for web app |
| `/view-file` | Yes | 302 (redirect to login) | Normal for web app |
| `/change-password` | Yes | 302 (redirect to login) | Normal for web app |
| `/wallet` | Yes | 302 (redirect to login) | Normal for web app |
| `/page` | Yes | 302 (redirect to login) | Normal for web app |
| `/xml-import` | Yes | 302 (redirect to login) | Normal for web app |
| `/api/messages` | Yes | 401 (Unauthorized) | Correct for API |

**Note:** For a pure REST API, returning `302` is not ideal (should be `401`). However, for a session-based web application, redirecting to the login page is standard behavior.

## Evidence

### Brute-Force Success (Before Mitigation)
![Brute-Force Success](../static/screenshots/api-sec/01-bruteforce-success.png)

### Rate Limiting Code (Flask-Limiter)
![Rate Limiting Code](../static/screenshots/api-sec/02-ratelimit-code.png)

### Attack Blocked (After Mitigation)
![Attack Blocked](../static/screenshots/api-sec/03-ratelimit-blocked.png)

## Mitigation Summary
1. **Rate Limiting:** `Flask-Limiter` was configured to limit `/login` to 5 requests per minute per IP, preventing brute-force attacks.
2. **BOLA Prevention:** The `/change-password` endpoint was fixed in Stage 18 by using the session user and rejecting mismatched `username` parameters.
3. **API Authorization:** All private routes require a valid session. The `/api/messages` endpoint correctly returns `401` for unauthenticated requests.