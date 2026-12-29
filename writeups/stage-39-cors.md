# Stage 39: CORS — Misconfigured CORS Policy and Its Consequences

## Challenge Description
The objective of this stage is to understand the mechanics of CORS (Cross-Origin Resource Sharing) and demonstrate the consequences of a misconfigured CORS policy that allows a foreign origin to read the server's responses. The lab includes a vulnerable configuration, an exploitation attempt, and a fix using an origin allowlist.

## Vulnerability Analysis / Context
CORS is a browser mechanism that allows a server to explicitly permit cross-origin reads. By default, the Same-Origin Policy blocks JavaScript on one origin from reading responses from another origin. CORS is the server's way of saying: "this origin is allowed to read my responses."

The vulnerability occurs when the server is too permissive:
- Reflecting the `Origin` header without validation.
- Sending `Access-Control-Allow-Origin: *` together with `Access-Control-Allow-Credentials: true`.
- Checking the origin with prefix matching instead of exact comparison.

In this lab, the server reflected any `Origin` in `Access-Control-Allow-Origin` and set `Access-Control-Allow-Credentials: true`.

## Exploitation Steps / Implementation
1. **Vulnerable configuration:** In `app.py`, the `add_cors_headers` function reflected the `Origin` header and set `Access-Control-Allow-Credentials: true`.
2. **Test page:** Created `cors-lab/evil.html` that performs `fetch('http://app.localhost:5000/api/messages', { credentials: 'include' })`.
3. **Hosts entries:** Added `127.0.0.1 app.localhost` and `127.0.0.1 evil.localhost` to the `hosts` file to simulate two origins.
4. **Exploitation attempt:** Logged in on `http://app.localhost:5000`, opened `http://evil.localhost:8000/evil.html`.
   - The server reflected `Access-Control-Allow-Origin: http://evil.localhost:8000` and `Access-Control-Allow-Credentials: true`.
   - However, the browser did not send the `session` cookie due to `SameSite=Lax` and the cross-site nature of the request (`sec-fetch-site: cross-site`).
   - The response was `401 Unauthorized`.
5. **Fix:** Replaced origin reflection with an allowlist:
   ```python
   ALLOWED_ORIGINS = {'http://app.localhost:5000'}
   ```
   After the fix, `evil.localhost:8000` no longer receives `Access-Control-Allow-Origin`, and the browser blocks the request.

## Evidence
**1. Vulnerable configuration (before fix):**
![CORS Vulnerable](../static/screenshots/cors/01-cors-vulnerable.png)

**2. After fix — CORS blocked:**
![CORS Blocked](../static/screenshots/cors/02-cors-blocked.png)

## Alert Triage
- **CORS misconfiguration confirmed:** the server reflected any `Origin` and allowed credentials. This is a real vulnerability — without additional browser restrictions, any site could read `/api/messages`.
- **Exploitation limited by browser layer:** modern Chrome/Edge block cookie sending for cross-site requests with `SameSite=Lax`. This is a separate layer of protection, not a merit of CORS.
- **Latent vulnerability:** the misconfiguration can manifest under different conditions (e.g., `SameSite=None; Secure`, older browsers, subdomain/scheme changes, DNS rebinding).
- **Fix applied:** origin allowlist instead of reflection.

## Mitigation / Secure Configuration
- **Use an allowlist of trusted origins** instead of reflecting `Origin`.
- **Do not use `*` with `Access-Control-Allow-Credentials: true`.**
- **Validate the origin exactly** (full match, not `startswith`).
- **CORS is not a CSRF protection** — CSRF tokens are still required for state-changing requests.
- **Integration with CI/CD:** add a check for CORS headers in the test suite (e.g., verify that only allowed origins receive `Access-Control-Allow-Origin`).

**Key Takeaway:** Stage 39 is closed. The CORS misconfiguration (origin reflection + credentials) was confirmed as a real vulnerability. The browser's `SameSite`/port-binding layer limited the exploitation in the lab, but the misconfiguration must be fixed regardless — it can manifest under different conditions. The fix (origin allowlist) was applied and verified: `evil.localhost:8000` no longer receives `Access-Control-Allow-Origin` and the browser blocks the read.