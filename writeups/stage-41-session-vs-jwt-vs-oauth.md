# Stage 41: Session vs JWT vs OAuth 2.0 — Session-based Verification

## Challenge Description
The objective of this stage is to compare three authentication/authorization approaches (session-based, JWT, OAuth 2.0) and verify that the current session-based scheme in the main application is resistant to authentication bypass and privilege escalation.

## Vulnerability Analysis / Context

| Aspect | Session-based (current) | JWT | OAuth 2.0 |
|---|---|---|---|
| State | Server-side session storage | Stateless (claims in token) | Delegated authorization (tokens via authorization server) |
| Access revocation | Instant (session removed on server) | Until `exp` (unless blacklist/rotation) | Depends on token type (access/refresh) |
| CSRF risk | Present, mitigated with CSRF tokens | Lower if token in `Authorization` header | Present, depends on flow |
| Horizontal/vertical escalation | Depends on server-side authorization checks | Depends on claim validation | Depends on scopes and token validation |
| Use case | Monolith, server-rendered app | APIs, microservices | Third-party delegated access |

The current messenger uses Flask sessions (signed cookies), CSRF tokens, server-side authorization checks, rate limiting, and `HttpOnly`/`SameSite` cookie attributes.

## Exploitation Steps / Implementation
1. **No session → no access:** Requesting `/chat` without a session redirects to `/login` (HTTP 302). This confirms that the route is protected.
2. **CSRF protection:** Verified earlier in Stage 10 (Synchronizer Token Pattern; `/logout` requires POST with token).
3. **IDOR / privilege escalation:** Verified earlier in Stage 18 (server derives user from `session['username']`, explicit authorization check).
4. **Brute-force protection:** Verified earlier in Stage 20 (Flask-Limiter on `/login`).

No new code changes were made at this stage; the goal is comparison and verification.

## Evidence

### No Session — Redirect to /login
![Session Required](../static/screenshots/authorization/01-session-required.png)

### Related Writeups
- [Stage 10: CSRF](../writeups/stage-10-csrf.md)
- [Stage 18: IDOR](../writeups/stage-18-idor.md)
- [Stage 20: API Security](../writeups/stage-20-api-security.md)

## Mitigation / Secure Configuration
The session-based scheme is the correct choice for this monolithic Flask application:
- server-side sessions with instant revocation;
- `HttpOnly` / `SameSite` cookie attributes;
- CSRF tokens for state-changing requests;
- server-side authorization checks (no client-controlled identity);
- rate limiting on authentication endpoints.

JWT is used only in the isolated lab (`labs/jwt-lab/`) and is not part of the main application. OAuth 2.0 is not required for a single monolithic app without third-party delegation.

**Key Takeaway:** Stage 41 is closed. The session-based scheme was verified: `/chat` is inaccessible without a session (302 to `/login`), and earlier stages confirmed CSRF, IDOR, and brute-force protections. Session-based remains the correct choice for the monolith; JWT is confined to the lab; OAuth 2.0 is not needed.