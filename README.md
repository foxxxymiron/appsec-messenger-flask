# AppSec Messenger — Flask

[Русская версия](README.ru.md)

Server-side messenger built with Python and Flask. Part of a self-paced AppSec learning roadmap.

This is the main project of the roadmap, where vulnerabilities are intentionally introduced, exploited, and then mitigated. Stages 1-41 are completed.

## 🎯 Roadmap Progress

- [x] Stage 1: Introduction to AppSec (Theory)
- [x] Stage 2: Python Basics (Theory & Practice)
- [x] Stage 3: Client-side (HTML/CSS/JS)
- [x] Stage 4: Flask Backend & Auth
- [x] Stage 5: SQLite Database & CRUD
- [x] Stage 6: SQL Injection (UNION-based) & Mitigation
- [x] Stage 7: Blind SQL Injection (Time, Boolean, Error) & Mitigation
- [x] Stage 8: Cross-Site Scripting (Stored XSS) & Mitigation
- [x] Stage 9: Cross-Site Scripting (DOM XSS) & Mitigation
- [x] Stage 10: Cross-Site Request Forgery (CSRF) & Mitigation
- [x] Stage 11: Server-Side Request Forgery (SSRF) & Mitigation
- [x] Stage 12: Business Logic Vulnerabilities & Mitigation
- [x] Stage 13: Path Traversal & Mitigation
- [x] Stage 14: File Inclusion (LFI) & Mitigation
- [x] Stage 15: Clickjacking & Mitigation
- [x] Stage 16: XML External Entity (XXE) & Mitigation
- [x] Stage 17: Race Condition & Mitigation
- [x] Stage 18: Insecure Direct Object Reference (IDOR) & Mitigation
- [x] Stage 19: Path Traversal Edge Cases (Sibling-Prefix Bypass) & Mitigation
- [x] Stage 20: API Security (Rate Limiting & BOLA) & Mitigation
- [x] Stage 21: SQLmap Automation (Profile Endpoint) & Mitigation
- [x] Stage 22: XSStrike Automation (Negative Result) & Mitigation
- [x] Stage 23: Secure Git Practices (Documentation)
- [x] Stage 24: Docker Containerization & Security
- [x] Stage 25: Docker Compose — Multi-Container Architecture & Network Segmentation
- [x] Stage 26: SAST — Introduction to Semgrep
- [x] Stage 27: SAST — Triage and Annotation
- [x] Stage 28: SAST — Writing Custom Semgrep Rules
- [x] Stage 29: DAST — Modifying HTTP Requests with Burp Suite
- [x] Stage 30: DAST — OWASP ZAP Scanning and Alert Analysis
- [x] Stage 31: DAST — OWASP ZAP in Docker Container
- [x] Stage 32: DAST — OWASP ZAP Report Analysis
- [x] Stage 33: DAST — OAST Integration with ZAP
- [x] Stage 34: DAST — Introduction to Nuclei
- [x] Stage 35: DAST — Nuclei Report Analysis
- [x] Stage 36: DAST — Writing Custom Nuclei Templates
- [x] Stage 37: SCA — Introduction to Trivy
- [x] Stage 38: SCA — Trivy Report Triage
- [x] Stage 39: CORS — Misconfigured CORS Policy & Mitigation
- [x] Stage 40: JWT — Structure and Forgery via Leaked Secret
- [x] Stage 41: Authentication — Session vs JWT vs OAuth 2.0

## 📝 Security Writeups

- [Stage 6: SQL Injection](writeups/stage-6-sqli.md)
- [Stage 8: Stored XSS](writeups/stage-8-xss.md)
- [Stage 9: DOM XSS](writeups/stage-9-dom-xss.md)
- [Stage 10: CSRF](writeups/stage-10-csrf.md)
- [Stage 11: SSRF](writeups/stage-11-ssrf.md)
- [Stage 12: Business Logic](writeups/stage-12-business-logic.md)
- [Stage 13: Path Traversal](writeups/stage-13-dt.md)
- [Stage 14: File Inclusion](writeups/stage-14-lfi.md)
- [Stage 15: Clickjacking](writeups/stage-15-clickjacking.md)
- [Stage 16: XXE](writeups/stage-16-xxe.md)
- [Stage 17: Race Condition](writeups/stage-17-race-condition.md)
- [Stage 18: IDOR](writeups/stage-18-idor.md)
- [Stage 19: Path Traversal Edge Cases](writeups/stage-19-pt-edge.md)
- [Stage 20: API Security](writeups/stage-20-api-security.md)
- [Stage 21: SQLmap Automation](writeups/stage-21-sqlmap.md)
- [Stage 22: XSStrike Automation](writeups/stage-22-xsstrike-negative.md)
- [Stage 23: Secure Git Practices](writeups/stage-23-git-security.md)
- [Stage 24: Docker Containerization](writeups/stage-24-docker.md)
- [Stage 25: Docker Compose](writeups/stage-25-docker-compose.md)
- [Stage 26: Semgrep Basics](writeups/stage-26-semgrep-basics.md)
- [Stage 27: Semgrep Annotation](writeups/stage-27-semgrep-annotation.md)
- [Stage 28: Semgrep Custom Rules](writeups/stage-28-semgrep-custom-rules.md)
- [Stage 29: Burp Suite HTTP Modification](writeups/stage-29-burp-http-modification.md)
- [Stage 30: OWASP ZAP Scanning](writeups/stage-30-zap-scanning.md)
- [Stage 31: OWASP ZAP in Docker](writeups/stage-31-zap-container.md)
- [Stage 32: OWASP ZAP Report Analysis](writeups/stage-32-zap-report-analysis.md)
- [Stage 33: OAST Integration with ZAP](writeups/stage-33-oast-zap.md)
- [Stage 34: Introduction to Nuclei](writeups/stage-34-nuclei.md)
- [Stage 35: Nuclei Report Analysis](writeups/stage-35-nuclei-report-analysis.md)
- [Stage 36: Custom Nuclei Templates](writeups/stage-36-nuclei-custom-template.md)
- [Stage 37: Trivy SCA](writeups/stage-37-trivy.md)
- [Stage 38: Trivy Report Triage](writeups/stage-38-trivy-triage.md)
- [Stage 39: CORS](writeups/stage-39-cors.md)
- [Stage 40: JWT Forgery](writeups/stage-40-jwt-forgery.md)
- [Stage 41: Session vs JWT vs OAuth 2.0](writeups/stage-41-session-vs-jwt-vs-oauth.md)

👉 [View all PortSwigger labs and external writeups in the appsec-writeups repository](https://github.com/foxxxymiron/appsec-writeups-part1)

## Screenshots

Login & Chat Interface

## Tech Stack

- Python 3.10+
- Flask 3.1
- Jinja2 (templates)
- SQLite (database)
- PostgreSQL (database container, Stage 25)
- PyJWT (JWT lab, Stage 40)
- HTML5, CSS3, Vanilla JavaScript
- Docker (containerization)
- Docker Compose (multi-container orchestration)
- Semgrep (SAST tool, Stage 26–28)
- Burp Suite (DAST tool, Stage 29)
- OWASP ZAP (DAST tool, Stage 30–33)
- Interactsh (OAST, Stage 33)
- Nuclei (DAST tool, Stage 34–36)
- Trivy (SCA tool, Stage 37–38)
- CORS (Stage 39)
- Session/JWT/OAuth 2.0 (authentication comparison, Stage 41)

## Features

- User registration with server-side validation:
  - Username (min 3 characters)
  - Email format
  - Password (min 6 characters)
  - Password confirmation
  - Duplicate username check
- Login with credentials verification
- Session-based authentication (Flask sessions with signed cookies)
- Protected `/chat` route — accessible only to logged-in users
- Logout (protected by CSRF token and POST requirement)
- Persistent storage in SQLite:
  - `users` table — credentials and coin balance
  - `messages` table — chat history
- Messages API:
  - `GET /api/messages` — fetch message history
  - `POST /api/messages` — send a new message
- Password Change:
  - `GET/POST /change-password` — change user password (protected by CSRF token and authorization check)
- Avatar Fetching:
  - `GET/POST /fetch-avatar` — fetch an avatar from a URL (protected from SSRF)
- Wallet:
  - `GET/POST /wallet` — transfer coins between users (protected from logic flaws and race conditions)
- File Viewer:
  - `GET /view-file` — view files from the static directory (protected from Directory Traversal and Edge Cases)
- Dynamic Pages:
  - `GET /page` — render dynamic pages (protected from File Inclusion with an allowlist)
- XML Import:
  - `POST /xml-import` — import XML data (protected from XXE)
- User Profile:
  - `GET /profile` — look up a user by username and display public fields (protected from SQL Injection)

### Security Labs (Intentionally Vulnerable)

- SQL Injection (UNION-based) in `/login` and `/search` (Mitigated).
- Blind SQL Injection in `/login` (Mitigated).
- Stored XSS in `chat.js` via `innerHTML` (Mitigated).
- DOM XSS in `chat.html` via `innerHTML` (Mitigated).
- CSRF in `/change-password` and `/logout` (Mitigated with CSRF tokens and POST enforcement).
- SSRF in `/fetch-avatar` (Mitigated with URL validation).
- Business Logic Flaw in `/wallet` (Mitigated with server-side validation).
- Directory Traversal in `/view-file` (Mitigated with path normalization).
- File Inclusion in `/page` (Mitigated with allowlist).
- Clickjacking on UI actions (Mitigated with HTTP security headers).
- XXE in `/xml-import` (Mitigated with safe XML parser settings).
- Race Condition in `/wallet` (Mitigated with atomic SQL UPDATE).
- IDOR in `/change-password` (Mitigated with authorization check).
- Path Traversal Edge Case (Sibling-Prefix) in `/view-file` (Mitigated with path separator in prefix check).
- API Security: Missing Rate Limiting in `/login` (Mitigated with Flask-Limiter).
- SQL Injection in `/profile` (Mitigated with parameterized queries).
- XSStrike Automation on `/search` (Negative Result, protected by Jinja2 output encoding).
- Insecure Multi-Container Configuration (Mitigated with Docker Compose network segmentation and Docker secrets).
- SAST Integration: Semgrep is used to demonstrate how static analysis detects SQL injection and command injection. The lab also highlights the limitations of standard rules (false negatives).
- SAST Annotation: False positives were triaged and annotated with `# nosemgrep` to suppress noise while maintaining security controls.
- SAST Custom Rules: Custom YAML rules were written to detect project-specific anti-patterns (SQL f-string concatenation and manual HTML construction), reducing reliance on standard rules and annotations.
- DAST Integration (Burp): Burp Suite is used to intercept and modify HTTP requests, demonstrating that any client-side data can be tampered before reaching the server.
- DAST Integration (ZAP): OWASP ZAP performed an automated scan. Alerts included CSP configuration gaps, missing X-Content-Type-Options, server version disclosure, and a false-positive CSRF alert. The scan was limited to public routes because authentication was not configured.
- DAST Containerization (ZAP): ZAP was deployed as a Docker service alongside the application. Baseline scan ran via `zap-baseline.py` against `http://app:5000` (service name). Result: 6 WARN-NEW, 55 PASS, 0 FAIL. The report was saved to a mounted volume.
- DAST Report Analysis: Analyzed the ZAP HTML report from Stage 31 and triaged 6 WARN-NEW alerts. Recommended header hardening (X-Content-Type-Options, CSP), custom error handling, and hiding the Server header. CSRF alert on registration/login forms was marked as a false positive.
- DAST OAST Integration: Configured Interactsh in ZAP, verified OAST listener via browser callback and egress check. Ran authenticated Active Scan with an active HTTP session. No application OOB callbacks were recorded; blind SSRF/XXE/command injection/SQLi were not confirmed on the covered surface.
- DAST Nuclei (Stage 34): Installed Nuclei v3.11.1, updated templates to v10.5.4 (7147 loaded), ran a scan against `http://127.0.0.1:5000` with `-severity critical,high,medium -etags fuzz,dos`. Result: 0 matches found (10,603 HTTP connections). Expected outcome: no known signature-based vulnerabilities on the covered surface; logic flaws are outside Nuclei's scope.
- DAST Nuclei Report Analysis (Stage 35): Ran an authenticated Nuclei scan with a session cookie (`-header "Cookie: session=..."`). Both scans (unauthenticated and authenticated) returned 0 matches (10,851 HTTP connections with session). Confirmed that logic flaws (CWE-639, CWE-840, CWE-362) are outside the scope of template-based scanning and were verified manually in earlier stages.
- DAST Custom Nuclei Template (Stage 36): Wrote a custom Nuclei template `missing-rate-limit.yaml` that detects the absence of rate limiting on `/login`. Validated the template, tested with rate limiting disabled (10 matches), and tested with rate limiting enabled (5 matches, 429 on the rest).
- SCA Trivy (Stage 37): Installed Trivy v0.77.0. Scanned `requirements.txt` (0 vulnerabilities in direct dependencies) and the Docker image. Result: Alpine 3.24.2 — 86 findings (HIGH 38, MEDIUM 33, LOW 14, CRITICAL 0); Python packages — 20 findings (CRITICAL 1, HIGH 7, MEDIUM 9, LOW 3); Secrets — 3 false positives (JWT examples in `sqlmap` docstrings). Prioritized CRITICAL/HIGH: `certifi` CVE-2026-144304 (reachable via `requests`/`urllib3`), `krb5`, `openssl`, `busybox`, `urllib3`, `wheel`, `setuptools`.
- SCA Trivy Triage (Stage 38): Triaged the Trivy report. Classified findings as Fix (CRITICAL/HIGH), Acknowledge (UNKNOWN severity), and False Positive (JWT docstrings). Produced a remediation plan: update `certifi`, `urllib3`, `wheel`, `setuptools`; rebuild the base image; add `.trivyignore`; integrate `trivy image --severity HIGH,CRITICAL --exit-code 1` into CI/CD.
- CORS Misconfiguration (Stage 39): Demonstrated a misconfigured CORS policy (origin reflection + credentials) and fixed it with an allowlist. Confirmed that the browser's `SameSite`/port-binding layer limited exploitation in the lab, but the misconfiguration remains a latent vulnerability.
- JWT Forgery (Stage 40): Built a standalone lab (`labs/jwt-lab/`) with Flask + PyJWT (HS256). The signing secret is leaked in `leaked_secret.txt`. The lab demonstrates forging a token for a non-existent `guest / admin` user — the server trusts JWT claims without checking the database. Mitigation: secret in env/secrets manager, strong key + rotation, server-side claim validation, algorithm allowlist, HttpOnly cookies.
- Authentication Comparison (Stage 41): Compared session-based, JWT, and OAuth 2.0 schemes. Verified that the session-based scheme is resistant to authentication bypass and privilege escalation: `/chat` without a session redirects to `/login` (302); CSRF (Stage 10), IDOR (Stage 18), and rate limiting (Stage 20) are already in place. Session-based remains the correct choice for the monolithic app; JWT is confined to `labs/jwt-lab/`; OAuth 2.0 is not required.

The malicious XSS payload remains in the database to demonstrate that safe rendering prevents execution even if malicious data is stored.

## Limitations (by design)

- Passwords are stored in plaintext.
  → Hashing — Stage 45.
- Client-side validation is for UX only — the server duplicates every check.
- Messages are broadcast to all users (no private conversations yet).
- The app continues to use SQLite internally; the PostgreSQL container is used solely to demonstrate multi-container architecture, network isolation, and secure orchestration.
- Semgrep is used exclusively for educational purposes (Stage 26–28) and is not integrated into a CI/CD pipeline yet.
- Burp Suite is used for manual testing (Stage 29) and is not integrated into an automated pipeline.
- ZAP was run with an authenticated session (Stage 33), but blind OAST sinks were not confirmed on the covered surface. The rate limiter on `/login` was temporarily disabled during scanning; it was re-enabled and verified in Stage 36.
- Nuclei was run both unauthenticated and authenticated (Stages 34–35); both scans returned 0 matches. Logic flaws are outside its scope.
- Trivy scans `requirements.txt` (direct dependencies only) and the Docker image; transitive dependencies are covered only via the image scan. Base image CVE fixes require rebuilding with a newer digest (Stage 37).
- Stage 32 recommendations are deferred to the hardening stages (43–44); no code changes were made for header hardening.
- CORS misconfiguration (Stage 39) is fixed with an allowlist, but exploitation was limited by the browser's `SameSite`/port-binding layer in the lab.
- The JWT lab (Stage 40) is a **standalone lab** in `labs/jwt-lab/`, not part of the main messenger. The main app continues to use session-based auth.
- **Repository structure recommendation:** This project keeps both vulnerable and mitigated code in a single repository. A better practice for a learning roadmap is to maintain **two separate repositories** — one with intentionally vulnerable code (for exploitation labs) and one with secured code (for mitigation labs). This avoids confusion and keeps the vulnerable surface clearly separated from the hardened one.

## Project Structure

```
appsec-messenger-flask/
 ├── app.py                          Flask application
 ├── init_db.py                      Database initialization script
 ├── inject_xss.py                   Script to inject XSS payload into DB (Stage 8)
 ├── inject_clickjacking.py          Script to inject malicious link into DB (Stage 15)
 ├── exploit_rc.py                   Script to exploit Race Condition (Stage 17)
 ├── bruteforce_test.py              Script to brute-force login (Stage 20)
 ├── crud_test.py                    CRUD test script
 ├── requirements.txt                Python dependencies
 ├── app.db                          SQLite database (not tracked)
 ├── Dockerfile                      Docker build instructions
 ├── .dockerignore                   Docker context exclusions
 ├── docker-compose.yml              Multi-container orchestration (Stage 25, 31)
 ├── .gitignore                      Git ignore rules
 ├── .editorconfig                   Editor configuration
 ├── LICENSE                         License file
 ├── README.md                       This file
 ├── README.ru.md                    Russian README
 ├── README.docker.md                Docker run instructions
 ├── README.docker.ru.md             Docker run instructions (RU)
 ├── secrets/
 │   └── db_password.txt             PostgreSQL password (not tracked, Stage 25)
 ├── labs/
 │   ├── cors-lab/
 │   │   └── evil.html               CORS lab test page (Stage 39)
 │   ├── jwt-lab/
 │   │   ├── app.py                  JWT lab Flask app (Stage 40)
 │   │   ├── attack.py               JWT forgery script (Stage 40)
 │   │   ├── leaked_secret.txt       Leaked HS256 secret (Stage 40)
 │   │   └── templates/
 │   │       ├── register.html       Registration page
 │   │       └── chat.html           Chat page
 │   ├── nuclei-templates-custom/
 │   │   └── missing-rate-limit.yaml Custom Nuclei template (Stage 36)
 │   └── semgrep-labs/
 │       ├── vulnerable.py           Sample vulnerable code for Semgrep (Stage 26, not tracked)
 │       ├── sneaky.py               Sample code for false-negative test (Stage 26, not tracked)
 │       ├── result.json             Semgrep output file (Stage 26, not tracked)
 │       ├── custom-rules/
 │       │   ├── rules.yml           Custom Semgrep rules (Stage 28)
 │       │   └── test_custom.py      Test file for custom rules (Stage 28)
 │       └── reports/
 │           ├── stage-27-semgrep-app-before-annotations.txt
 │           ├── stage-27-semgrep-app-after-annotations.txt
 │           ├── stage-28-semgrep-custom-test.txt
 │           └── stage-28-semgrep-custom-app.txt
 ├── nuclei-reports/
 │   ├── nuclei-report.txt           Nuclei report (Stage 34, ignored in .gitignore)
 │   ├── nuclei-auth-report.txt      Nuclei authenticated report (Stage 35, ignored in .gitignore)
 │   ├── stage-36-nuclei-template-scan-report.txt Nuclei custom template report (Stage 36, ignored in .gitignore)
 │   └── stage-36-nuclei-template-scan-report-with-limit.txt Nuclei custom template report with limit (Stage 36, ignored in .gitignore)
 ├── trivy-reports/
 │   ├── trivy-fs-report.txt         Trivy fs report (Stage 37)
 │   └── trivy-image-report.txt      Trivy image report (Stage 37)
 ├── static_old/
 │   └── secret.txt                  Old static files (Stage 19 test)
 ├── attack/
 │   ├── clickjacking_realisation.html   Clickjacking exploit PoC (Stage 15)
 │   └── xxe_realisation.xml             XXE exploit payload (Stage 16)
 ├── templates/
 │   ├── index.html                  Registration page
 │   ├── login.html                  Login page
 │   ├── search.html                 Search page (Vulnerable to SQLi in Stage 6)
 │   ├── chat.html                   Chat page (Fixed DOM XSS in Stage 9)
 │   ├── change_password.html        Password change page (Fixed CSRF in Stage 10)
 │   ├── profile.html                User profile page (Fixed SQLi in Stage 21)
 │   ├── about.html                  About page (LFI test)
 │   └── rules.html                  Rules page (LFI test)
 ├── static/
 │   ├── css/
 │   │   └── style.css               Styles
 │   ├── js/
 │   │   ├── auth.js                 Registration form validation
 │   │   └── chat.js                 Chat logic (Fixed Stored XSS in Stage 8)
 │   ├── img/
 │   │   └── fox.png                 Background image
 │   └── screenshots/
 │       ├── dom-xss/                Stage 9 PoC screenshots
 │       ├── csrf/                   Stage 10 PoC screenshots
 │       ├── ssrf/                   Stage 11 PoC screenshots
 │       ├── blv/                    Stage 12 PoC screenshots
 │       ├── dt/                     Stage 13 PoC screenshots
 │       ├── lfi/                    Stage 14 PoC screenshots
 │       ├── clickjacking/           Stage 15 PoC screenshots
 │       ├── xxe/                    Stage 16 PoC screenshots
 │       ├── rc/                     Stage 17 PoC screenshots
 │       ├── idor/                   Stage 18 PoC screenshots
 │       ├── pt/                     Stage 19 PoC screenshots
 │       ├── api/                    Stage 20 PoC screenshots
 │       ├── stage-21-sqlmap/        Stage 21 PoC screenshots
 │       ├── xsstriker/              Stage 22 PoC screenshots
 │       ├── docker/                 Stage 24 PoC screenshots
 │       ├── docker-compose/         Stage 25 PoC screenshots
 │       ├── semgrep/                Stage 26–28 PoC screenshots
 │       ├── burp-suite/             Stage 29 PoC screenshots
 │       ├── owasp-zap/              Stage 30–33 PoC screenshots
 │       ├── nuclei/                 Stage 34–36 PoC screenshots
 │       ├── trivy/                  Stage 37–38 PoC screenshots
 │       ├── cors/                   Stage 39 PoC screenshots
 │       ├── jwt/                    Stage 40 PoC screenshots
 │       └── authorization/          Stage 41 PoC screenshots
 ├── writeups/
 │   ├── stage-6-sqli.md             SQL Injection report (Stage 6)
 │   ├── stage-8-xss.md              Stored XSS report (Stage 8)
 │   ├── stage-9-dom-xss.md          DOM XSS report (Stage 9)
 │   ├── stage-10-csrf.md            CSRF report (Stage 10)
 │   ├── stage-11-ssrf.md            SSRF report (Stage 11)
 │   ├── stage-12-business-logic.md  Business Logic report (Stage 12)
 │   ├── stage-13-dt.md              Directory Traversal report (Stage 13)
 │   ├── stage-14-lfi.md             File Inclusion report (Stage 14)
 │   ├── stage-15-clickjacking.md    Clickjacking report (Stage 15)
 │   ├── stage-16-xxe.md             XXE report (Stage 16)
 │   ├── stage-17-race-condition.md  Race Condition report (Stage 17)
 │   ├── stage-18-idor.md            IDOR report (Stage 18)
 │   ├── stage-19-pt-edge.md         Path Traversal Edge Cases report (Stage 19)
 │   ├── stage-20-api-security.md    API Security report (Stage 20)
 │   ├── stage-21-sqlmap.md          SQLmap Automation report (Stage 21)
 │   ├── stage-22-xsstrike-negative.md XSStrike Automation report (Stage 22)
 │   ├── stage-23-git-security.md    Secure Git Practices report (Stage 23)
 │   ├── stage-24-docker.md          Docker Containerization report (Stage 24)
 │   ├── stage-25-docker-compose.md  Docker Compose report (Stage 25)
 │   ├── stage-26-semgrep-basics.md  Semgrep Basics report (Stage 26)
 │   ├── stage-27-semgrep-annotation.md Semgrep Annotation report (Stage 27)
 │   ├── stage-28-semgrep-custom-rules.md Semgrep Custom Rules report (Stage 28)
 │   ├── stage-29-burp-http-modification.md Burp Suite HTTP Modification report (Stage 29)
 │   ├── stage-30-zap-scanning.md    OWASP ZAP Scanning report (Stage 30)
 │   ├── stage-31-zap-container.md   OWASP ZAP in Docker report (Stage 31)
 │   ├── stage-32-zap-report-analysis.md OWASP ZAP Report Analysis report (Stage 32)
 │   ├── stage-33-oast-zap.md        OAST Integration with ZAP report (Stage 33)
 │   ├── stage-34-nuclei.md          Nuclei report (Stage 34)
 │   ├── stage-35-nuclei-report-analysis.md Nuclei Report Analysis report (Stage 35)
 │   ├── stage-36-nuclei-custom-template.md Custom Nuclei Templates report (Stage 36)
 │   ├── stage-37-trivy.md           Trivy SCA report (Stage 37)
 │   ├── stage-38-trivy-triage.md    Trivy Report Triage report (Stage 38)
 │   ├── stage-39-cors.md            CORS report (Stage 39)
 │   ├── stage-40-jwt-forgery.md     JWT Forgery report (Stage 40)
 │   └── stage-41-session-vs-jwt-vs-oauth.md Session vs JWT vs OAuth 2.0 report (Stage 41)
 └── venv/                           (not tracked)
```

## Routes

| Method | URL | Description |
| --- | --- | --- |
| GET / POST | `/` | Registration |
| GET / POST | `/login` | Login (rate-limited) |
| GET | `/chat` | Chat (protected) |
| GET | `/search` | Search messages (protected, SQLi mitigated) |
| GET / POST | `/logout` | Logout (POST required with CSRF token) |
| GET / POST | `/api/messages` | Messages API (protected) |
| GET / POST | `/change-password` | Change password (protected, CSRF and IDOR mitigated) |
| GET / POST | `/fetch-avatar` | Fetch avatar (protected, SSRF mitigated) |
| GET / POST | `/wallet` | Wallet (protected, logic flaw and race condition mitigated) |
| GET | `/view-file` | File viewer (protected, Directory Traversal and Edge Cases mitigated) |
| GET | `/page` | Dynamic pages (protected, LFI mitigated) |
| POST | `/xml-import` | XML import (protected, XXE mitigated) |
| GET | `/profile` | User profile (protected, SQLi mitigated) |

## How to Run

1. Install Python 3.10+.
2. Clone the repository:
   ```bash
   git clone https://github.com/foxxxymiron/appsec-messenger-flask.git
   ```
3. Open the project folder in VS Code.
4. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
5. Activate it:
   - Windows: `venv\Scripts\Activate.ps1`
   - Linux/macOS: `source venv/bin/activate`
6. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
7. Initialize the database:
   ```bash
   python init_db.py
   ```
8. Run the server:
   ```bash
   python app.py
   ```
9. Open `http://127.0.0.1:5000` in your browser.

### Alternative: Run with Docker

You can also run the application using the pre-built Docker image:

1. Pull the image:
   ```bash
   docker pull foxxxymiron/appsec-messenger:latest
   ```
2. Run the container:
   ```bash
   docker run -p 5000:5000 foxxxymiron/appsec-messenger:latest
   ```
3. Open `http://127.0.0.1:5000` in your browser.

Docker Hub Repository: [foxxxymiron/appsec-messenger](https://hub.docker.com/r/foxxxymiron/appsec-messenger)

### Alternative: Run with Docker Compose

To run the application alongside a PostgreSQL container with network segmentation, secure secrets, and a ZAP scanner:

1. Ensure you have a `secrets/db_password.txt` file with the password (excluded from Git).
2. Start the services:
   ```bash
   docker compose up -d
   ```
3. Check status:
   ```bash
   docker compose ps
   ```
4. Access the app at `http://127.0.0.1:5000`.
5. To stop and remove containers and volumes:
   ```bash
   docker compose down -v
   ```

### Alternative: Run the JWT Lab (Stage 40)

The JWT lab is a standalone Flask app in `labs/jwt-lab/`:

```bash
cd labs/jwt-lab
python app.py
```

Open `http://127.0.0.1:5001/` in your browser.

## Mitigation Notes

All vulnerabilities introduced during the roadmap have been patched using best practices:

- **SQL Injection:** Prevented by using Parameterized Queries (`?` placeholders), which strictly separate SQL code from user input.
- **Stored XSS:** Prevented by using Safe DOM APIs (`textContent` instead of `innerHTML`), which treat user input as plain text and prevent HTML/JS execution.
- **DOM XSS:** Prevented by using Safe DOM APIs (`textContent`) for handling URL parameters on the client-side.
- **CSRF:** Prevented by implementing the Synchronizer Token Pattern. A unique token is generated per session, embedded in forms, and validated on the server. State-changing routes (like `/logout`) strictly require POST requests.
- **SSRF:** Prevented by implementing strict URL validation. Only `http/https` protocols are allowed, and requests to localhost/internal IPs are blocked.
- **Business Logic:** Prevented by implementing strict server-side validation. Transfer amounts are checked to be positive and within the available balance.
- **Directory Traversal:** Prevented by using path normalization (`os.path.realpath`) and prefix validation to ensure files are accessed only within the allowed directory.
- **File Inclusion:** Prevented by implementing a strict allowlist of permitted pages (`about`, `rules`, `chat`).
- **Clickjacking:** Prevented by implementing HTTP Security Headers (`X-Frame-Options: DENY` and `Content-Security-Policy: frame-ancestors 'none'`), which instruct the browser to block the application from being embedded in any iframe.
- **XXE:** Prevented by configuring the XML parser with `load_dtd=False`, `resolve_entities=False`, and `no_network=True`, which disables the processing of external entities.
- **Race Condition:** Prevented by replacing the non-atomic check-and-update logic with a single atomic SQL UPDATE (`WHERE coins >= ?`), which performs the check and the debit in one database operation.
- **IDOR:** Prevented by removing the client-controlled `username` parameter and always deriving the target account from `session['username']`. An explicit authorization check rejects any request where the `username` does not match the session user.
- **Path Traversal Edge Cases:** Prevented by appending the path separator (`os.sep`) to the base directory during prefix validation. This prevents sibling directories (like `static_old`) from bypassing the check.
- **API Security (Rate Limiting):** Prevented by integrating Flask-Limiter. The `/login` endpoint is limited to 5 requests per minute per IP address, blocking brute-force attacks.
- **SQL Injection (Stage 21):** Prevented by replacing the raw f-string query in `/profile` with a parameterized query (`?` placeholder and tuple), ensuring user input is treated strictly as data.
- **XSStrike Automation (Stage 22):** The XSStrike scan returned a negative result (`No reflection found`), confirming that Jinja2 output encoding (`{{ query }}`) successfully prevents Reflected XSS.
- **Secure Git Practices (Stage 23):** Implemented a strict `.gitignore` to prevent secrets leakage (excluding `venv/`, `app.db`, `.env`, and `secrets/`). Used branch isolation and meaningful commit messages to maintain a clean audit trail, ensuring that no sensitive data or accidental vulnerabilities are pushed to the main branch.
- **Docker Security (Stage 24):** Implemented a non-root user (`appuser`), minimal Alpine base image, and `.dockerignore` to reduce the attack surface and prevent secrets leakage.
- **Docker Compose Security (Stage 25):**
  - **Network Segmentation:** The database container is not exposed to the host network (no `ports` mapping). It is only reachable within the internal Docker network by its service name.
  - **Secrets Management:** The PostgreSQL password is passed via Docker secrets (`POSTGRES_PASSWORD_FILE`), not environment variables, preventing leakage via `docker inspect` or logs.
  - **Least Privilege:** The `app` service drops all Linux capabilities (`cap_drop: ALL`) and prevents privilege escalation (`no-new-privileges:true`).
  - **Startup Dependency:** `depends_on` with `condition: service_healthy` ensures the app starts only after the database passes its healthcheck.
- **SAST Introduction (Stage 26):** Semgrep is used to demonstrate static analysis. Standard rules detected SQL injection but missed command injection, and completely missed a data-flow vulnerability split across two functions. This highlights the importance of custom rules and manual review.
- **SAST Triage (Stage 27):** Semgrep generated 14 false positives on the application code. These were manually triaged and annotated with `# nosemgrep` to suppress noise while confirming that the underlying security controls were already in place.
- **SAST Custom Rules (Stage 28):** Wrote two custom Semgrep rules on YAML. The SQL rule detects unsafe f-string usage in `execute()` calls while ignoring parameterized queries. The HTML rule detects manual HTML construction via `return f"..."`. Both rules were tested against sample code and applied to the real application code, demonstrating their precision and usefulness for CI/CD integration.
- **DAST with Burp Suite (Stage 29):** Intercepted and modified a `POST /api/messages` request using Burp Repeater, demonstrating that client-side data can be tampered before reaching the server. Confirmed the principle that all validation and authorization must be enforced on the server side.
- **DAST with OWASP ZAP (Stage 30):** Ran an automated scan. Found incomplete CSP directives, missing `X-Content-Type-Options`, and server version disclosure. A CSRF alert on the registration form was marked as a false positive. The scan covered only public routes because authentication was not configured.
- **DAST with OWASP ZAP in Docker (Stage 31):** Deployed ZAP as a Docker service. Ran `zap-baseline.py` against `http://app:5000` (service name). Result: 6 WARN-NEW, 55 PASS, 0 FAIL. The report was saved to a mounted volume.
- **DAST Report Analysis (Stage 32):** Analyzed `zap-report.html` and triaged 6 WARN-NEW alerts. Real issues: missing `X-Content-Type-Options`, incomplete CSP, server version leak, 500 error disclosure on `/login`. False positive: CSRF tokens on registration/login forms (state-changing routes already protected). Recommendations deferred to hardening stages (43–44).
- **DAST OAST Integration (Stage 33):** Configured Interactsh in ZAP, verified OAST listener via browser callback and egress check. Ran authenticated Active Scan with an active HTTP session. No application OOB callbacks were recorded; blind SSRF/XXE/command injection/SQLi were not confirmed on the covered surface.
- **DAST Nuclei (Stage 34):** Installed Nuclei v3.11.1, updated templates to v10.5.4 (7147 loaded), ran a scan against `http://127.0.0.1:5000` with `-severity critical,high,medium -etags fuzz,dos`. Result: 0 matches found (10,603 HTTP connections). Expected: no known signature-based vulnerabilities on the covered surface; logic flaws are outside Nuclei's scope.
- **DAST Nuclei Report Analysis (Stage 35):** Ran an authenticated Nuclei scan with a session cookie (`-header "Cookie: session=..."`). Both scans (unauthenticated and authenticated) returned 0 matches (10,851 HTTP connections with session). Confirmed that logic flaws (CWE-639, CWE-840, CWE-362) are outside the scope of template-based scanning and were verified manually in earlier stages.
- **DAST Custom Nuclei Template (Stage 36):** Wrote a custom Nuclei template `missing-rate-limit.yaml` that detects the absence of rate limiting on `/login`. Validated the template, tested with rate limiting disabled (10 matches), and tested with rate limiting enabled (5 matches, 429 on the rest).
- **SCA with Trivy (Stage 37):** Installed Trivy v0.77.0. Scanned `requirements.txt` (0 vulnerabilities in direct dependencies) and the Docker image. Result: Alpine 3.24.2 — 86 findings (HIGH 38, MEDIUM 33, LOW 14, CRITICAL 0); Python packages — 20 findings (CRITICAL 1, HIGH 7, MEDIUM 9, LOW 3); Secrets — 3 false positives (JWT examples in `sqlmap` docstrings). Prioritized CRITICAL/HIGH: `certifi` CVE-2026-144304 (reachable via `requests`/`urllib3`), `krb5`, `openssl`, `busybox`, `urllib3`, `wheel`, `setuptools`.
- **SCA Trivy Triage (Stage 38):** Triaged the Trivy report. Classified findings as Fix (CRITICAL/HIGH), Acknowledge (UNKNOWN severity), and False Positive (JWT docstrings). Produced a remediation plan: update `certifi`, `urllib3`, `wheel`, `setuptools`; rebuild the base image; add `.trivyignore`; integrate `trivy image --severity HIGH,CRITICAL --exit-code 1` into CI/CD.
- **CORS Misconfiguration (Stage 39):** Demonstrated a misconfigured CORS policy (origin reflection + credentials) and fixed it with an allowlist. Confirmed that the browser's `SameSite`/port-binding layer limited exploitation in the lab, but the misconfiguration remains a latent vulnerability.
- **JWT Forgery (Stage 40):** Built a standalone lab (`labs/jwt-lab/`) with Flask + PyJWT (HS256). The signing secret is leaked in `leaked_secret.txt`. The lab demonstrates forging a token for a non-existent `guest / admin` user — the server trusts JWT claims without checking the database. Mitigation: secret in env/secrets manager, strong key + rotation, server-side claim validation, algorithm allowlist, HttpOnly cookies.
- **Authentication Comparison (Stage 41):** Compared session-based, JWT, and OAuth 2.0 schemes. Verified that the session-based scheme is resistant to authentication bypass and privilege escalation: `/chat` without a session redirects to `/login` (302); CSRF (Stage 10), IDOR (Stage 18), and rate limiting (Stage 20) are already in place. Session-based remains the correct choice for the monolithic app; JWT is confined to `labs/jwt-lab/`; OAuth 2.0 is not required.

The malicious XSS payload remains in the database to demonstrate that safe rendering prevents execution even if malicious data is stored.

## Notes

- Client-side validation is intended for UX only — it can be bypassed via DevTools. Real validation is implemented on the server (see `app.py`). This is the core principle of AppSec: never trust the client.
- Security headers like `HttpOnly` cookies, safe DOM rendering, and frame-embedding restrictions provide Defense in Depth against session hijacking, XSS, and Clickjacking.
- Rate limiter on `/login` was temporarily disabled during Stage 33 scanning; it was re-enabled and verified in Stage 36.
- Trivy `requirements.txt` scan covers only direct dependencies; image scan covers transitive dependencies and base image packages. Base image CVE fixes require rebuilding with a newer digest (Stage 37).
- Trivy triage (Stage 38) classified false positives (JWT docstrings) and accepted risk (UNKNOWN severity) separately from fixable findings.
- CORS misconfiguration (Stage 39) was fixed with an allowlist; exploitation was limited by the browser's `SameSite`/port-binding layer.
- JWT lab (Stage 40) is standalone in `labs/jwt-lab/`; the main messenger keeps session-based auth.
- Stage 41 verified the session-based scheme: `/chat` without a session redirects to `/login` (302); no code changes were made.

## Author

Ivantsov Maxim

GitHub: [@foxxxymiron](https://github.com/foxxxymiron)