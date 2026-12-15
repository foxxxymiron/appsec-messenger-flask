# Stage 30: DAST — OWASP ZAP Scanning and Alert Analysis

## Challenge Description
The objective of this stage is to get acquainted with OWASP ZAP (Zed Attack Proxy), run an automated scan against the local Flask messenger application, and analyze the results. Unlike previous stages where specific vulnerabilities were exploited manually or with narrow tools, ZAP provides a broader DAST view: crawling the application, scanning public endpoints, and reporting configuration and header issues.

## Vulnerability Analysis / Context
OWASP ZAP is a free, open-source DAST tool. It acts as an intercepting proxy and includes an automated scanner (spider + active/passive scan). In this stage, an automated scan was performed against `http://127.0.0.1:5000` using the default Dev Standard scan policy.

Important limitation: ZAP’s spider cannot access authenticated pages without configured authentication. The scan therefore covered only public routes (`/`, `/login`, static assets). Protected routes (`/chat`, `/api/messages`, `/search`, `/profile`, `/wallet`) redirect to `/login` and were not crawled.

## Exploitation Steps / Implementation
1. Installed ZAP 2.17.1 via `winget` and started a temporary session (no persistence).
2. Started the local Flask messenger on `http://127.0.0.1:5000`.
3. Ran an Automated Scan with the traditional spider enabled.
4. The spider discovered only public endpoints: `/`, `/login`, `/robots.txt`, `/sitemap.xml`, `/static/css/style.css`, `/static/js/auth.js`.
5. ZAP produced 8 alerts: 0 High, 5 Medium, 2 Low, 1 Informational.

## Evidence
**1. ZAP alerts summary (8 alerts: 5 Medium, 2 Low, 1 Informational):**
![ZAP Alerts Summary](../static/screenshots/owasp-zap/01-zap-alerts-summary.png)

**2. CSP alert details (Medium):**
![ZAP CSP Alert](../static/screenshots/owasp-zap/02-zap-csp-alert.png)

**3. Missing CSRF tokens alert (Medium):**
![ZAP CSRF Alert](../static/screenshots/owasp-zap/03-zap-csrf-alert.png)

**4. Spider results — only public routes were discovered:**
![ZAP Spider Sites Tree](../static/screenshots/owasp-zap/04-zap-spider-sites-tree.png)

## Alert Triage

| # | Alert | Risk | Real Issue? | Notes |
|---|---|---|---|---|
| 1 | CSP: Failure to Define Directive with No Fallback | Medium | Yes | `form-action`, `base-uri` not set |
| 2 | CSP: Wildcard Directive | Medium | Yes | `script-src`, `style-src`, etc. not defined |
| 3 | CSP: style-src unsafe-inline | Medium | Yes | Inline styles allowed by default |
| 4 | CSP: script-src unsafe-inline | Medium | Yes | Inline scripts allowed by default |
| 5 | Missing CSRF tokens (5) | Medium | **False Positive** | Registration form does not require CSRF; state-changing authenticated routes are protected |
| 6 | X-Content-Type-Options missing | Low | Yes | MIME-sniffing protection absent |
| 7 | Server version leak via `Server` header | Low | Yes | Exposes Werkzeug/Python versions |
| 8 | Authentication Request Identified | Informational | No | ZAP recognized the login form |

## Mitigation / Secure Configuration
The scan identified real configuration gaps that were not covered in earlier manual labs:

- **Incomplete CSP:** The application sets only `frame-ancestors 'none'` (Clickjacking protection). A stronger CSP should define `default-src`, `script-src`, `style-src`, `form-action`, and `base-uri`.
- **Missing `X-Content-Type-Options`:** Add `X-Content-Type-Options: nosniff` in `add_security_headers`.
- **Server version disclosure:** In production, hide or generalize the `Server` header (e.g., behind a reverse proxy).
- **CSRF alert:** Marked as False Positive. The registration form creates a new account rather than acting on behalf of an authenticated user; `/change-password` and `/logout` are already protected with CSRF tokens (Stage 10).
- **Authentication limitation:** To scan protected routes, ZAP must be configured with a Context and Form-Based Authentication (login URL, username/password fields, logged-in indicator). This is a known limitation of unauthenticated DAST scans.

**Key Takeaway:** ZAP’s automated scan is effective for surface-level configuration checks (headers, CSP, server fingerprinting), but it requires authentication context for meaningful coverage of protected application logic. The results should be triaged manually to separate real issues from false positives.