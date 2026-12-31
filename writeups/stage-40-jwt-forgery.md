# JWT Structure and Forgery via Leaked Secret (Stage 40)

## Challenge Description
- **Topic:** JWT (JSON Web Token) — structure, signature verification, and forging via leaked secret
- **Target:** Local lab `labs/jwt-lab/` (Flask + PyJWT)
- **Objective:** Demonstrate how JWT forgery works when the signing secret leaks, and show how an attacker can forge a token for a non-existent user with administrator privileges.

## Vulnerability Analysis
The lab application uses a JWT (HS256) to authenticate users.

- **Structure:** `Header.Payload.Signature`. The Header and Payload are Base64url-encoded JSON and are readable by anyone. The Signature is computed from `base64url(header) + "." + base64url(payload)` and the server-side secret.
- **Verification:** The server decodes the token and verifies the signature with the secret. If the signature is valid, the server trusts the claims (`username`, `role`) without checking them against a database.
- **Root cause:** The signing secret was leaked (stored in `leaked_secret.txt` next to the code). With the secret, an attacker can sign any payload.

## Exploitation Steps
1. **Normal registration:** Open `http://127.0.0.1:5001/`, register a user (e.g., `Ivan`). After registration, the user sees `Пользователь: Ivan`, `Роль: user`.
2. **Leaked secret:** The HS256 secret is stored in `labs/jwt-lab/leaked_secret.txt`.
3. **Forging the token:** `labs/jwt-lab/attack.py` reads the secret, creates the payload `{"username": "guest", "role": "admin"}`, signs it with HS256, and sends the request:
   ```python
   requests.get(
       "http://127.0.0.1:5001/chat",
       headers={"Authorization": f"Bearer {token}"}
   )
   ```
4. **Result:** The server accepts the forged token because the signature is valid. `/chat` displays `Пользователь: guest`, `Роль: admin`. The user `guest` does not exist in any database — the server trusts the JWT claims entirely.

## Evidence

### Normal Registration
![Normal Registration](../static/screenshots/jwt/01-register-user.png)

### Forged Token Response (`guest / admin`)
![Forged Token](../static/screenshots/jwt/02-forged-token.png)

### Browser Demonstration (DevTools fetch)
![Browser Admin](../static/screenshots/jwt/03-browser-admin.png)

## Mitigation
- **Do not expose the secret:** The signing secret must not be stored in the repository or next to the code. It should be kept in environment variables or a secrets manager.
- **Secret strength and rotation:** Use a long random secret (≥32 bytes for HS256). Rotate keys periodically and support `kid` for key lookup.
- **Server-side claim validation:** The server must verify that the user exists and has the claimed role. Do not trust JWT claims blindly.
- **Algorithm allowlist:** The server must fix the allowed algorithm(s) and must not trust the `alg` header from the token (to prevent `alg: none` and algorithm confusion).
- **Token transport:** Use `HttpOnly; Secure; SameSite` cookies instead of storing tokens in `localStorage`.