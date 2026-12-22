# Stage 33: DAST — OAST Integration with ZAP

## Challenge Description
The objective of this stage is to get acquainted with the Out-of-Band Application Security Testing (OAST) approach and integrate an OAST server with OWASP ZAP to detect blind vulnerabilities (blind SSRF, blind XXE, blind command injection, blind SQLi) in the local Flask messenger.

## Vulnerability Analysis / Context
OAST adds a second channel of communication. Instead of relying on the HTTP response, the tester supplies a payload pointing to a controlled listener (OAST server). If the application is vulnerable, it makes an outbound request (DNS, HTTP, etc.) to the listener, which records the interaction and proves the vulnerability. This is especially useful for blind vulnerabilities that do not manifest in the response.

The OAST workflow requires:
- A unique domain/token per test (e.g. `<token>.oast.live`).
- A listener (OAST server) that records incoming interactions.
- A vulnerable application that actually processes the payload and initiates an outbound request.

## Exploitation Steps / Implementation
1. **OAST Setup:** Installed the OAST Support add-on in ZAP and configured Interactsh (`https://oast.live`) as the active scan service.
2. **Listener Verification:** Generated a payload via "New Payload", opened it in a browser, and confirmed the callback appeared in the OAST tab (DNS and HTTP interactions).
3. **Egress Check:** Verified that the application can reach the internet from the container: `docker compose exec app python -c "import urllib.request; print(urllib.request.urlopen('http://<token>.oast.live').status)"` returned `200`.
4. **Authenticated Active Scan:** Configured the context with manual authentication and an active HTTP session (`session` cookie flagged as a session token). Ran Active Scan against `http://127.0.0.1:5000` with OAST enabled.
5. **Results:** No OOB callbacks from the application were recorded during the scan. Passive alerts (CSP, X-Content-Type-Options, Server leak, etc.) were generated as usual.

## Evidence
**1. OAST callbacks in ZAP (Interactsh, DNS/HTTP interactions):**
![ZAP OAST Callbacks](../static/screenshots/owasp-zap/08-zap-oast-callbacks.png)

**2. ZAP alerts summary (15 alerts: Medium, Low, Info):**
![ZAP Alerts Summary](../static/screenshots/owasp-zap/09-zap-alerts-summary.png)

**3. Active HTTP session used by the scanner:**
![ZAP HTTP Sessions](../static/screenshots/owasp-zap/10-zap-http-sessions.png)

## Alert Triage
The following passive alerts were generated (same configuration issues as in Stage 32):
- CSP: Failure to Define Directive with No Fallback — Medium
- CSP: style-src unsafe-inline — Medium
- CSP: Wildcard Directive — Medium
- CSP: script-src unsafe-inline — Medium
- Absence of Anti-CSRF Tokens — Medium (false positive on registration/login forms)
- X-Content-Type-Options Header Missing — Low
- Server Leaks Version Information — Low
- Authentication Request Identified — Informational

## Mitigation / Secure Configuration
- **OAST infrastructure:** Interactsh is configured and verified (browser callback + egress check). The out-of-band channel works.
- **Application OOB callbacks:** None recorded during the authenticated Active Scan. Blind SSRF / XXE / command injection / SQLi were not confirmed on the covered surface.
- **Passive findings:** Real configuration weaknesses (CSP, X-Content-Type-Options, Server leak) — recommendations as in Stage 32.
- **Methodological note:** Disabling protections is not a valid method for finding blind vulnerabilities. OAST detects what is not visible in the response; it does not verify whether a protection blocks a payload.

**Key Takeaway:** Stage 33 is closed. The OAST channel (Interactsh) is implemented and verified, and the authenticated Active Scan completed. The absence of application callbacks is a result (no blind OAST sink confirmed), not a failure of OAST.