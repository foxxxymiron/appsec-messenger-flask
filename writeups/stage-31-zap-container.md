# Stage 31: DAST — OWASP ZAP in Docker Container

## Challenge Description
The objective of this stage is to deploy OWASP ZAP as a containerized service alongside the Flask messenger and PostgreSQL database, configure network connectivity, and run a baseline scan against the application using the service name (`app:5000`) instead of `localhost`.

## Vulnerability Analysis / Context
Running ZAP inside a Docker container is a standard approach for integrating DAST into CI/CD pipelines. Unlike the GUI-based scan from Stage 30, this setup places ZAP in the same Docker network as the application, allowing it to reach the target by service name. Configuration files and reports are persisted via a mounted volume (`./zap-reports:/zap/wrk`). This stage demonstrates infrastructure-level DAST orchestration rather than manual scanning.

## Exploitation Steps / Implementation
1. **Compose Configuration:** Added a `zap` service to `docker-compose.yml` using the `ghcr.io/zaproxy/zaproxy:stable` image, exposed port `8080`, and mounted `./zap-reports` to `/zap/wrk`. The ZAP daemon was configured with `-config api.disablekey=true`, `-config api.addrs.addr.name=.*`, and `-config api.addrs.addr.regex=true` for API access in the isolated lab environment.
2. **Container Startup:** Started the stack with `docker compose up -d zap`. All three containers (`db`, `app`, `zap`) are running.
3. **API Verification:** Confirmed ZAP API availability with `curl http://127.0.0.1:8080/JSON/core/view/version/`, which returned `{"version":"2.17.1"}`.
4. **Baseline Scan:** Ran `zap-baseline.py -t http://app:5000 -r zap-report.html --autooff -P 8080`. The `--autooff` flag was used to bypass an Automation Framework issue with `/home/zap/zap_out.json`, and `-P 8080` connected the script to the running ZAP daemon.
5. **Report Generation:** The HTML report was saved to `zap-reports/zap-report.html`.

## Evidence
**1. All containers running (db, app, zap):**
![ZAP Container Up](../static/screenshots/owasp-zap/05-zap-container-up.png)

**2. Baseline scan summary (WARN-NEW: 6, PASS: 55, FAIL: 0):**
![ZAP Baseline Summary](../static/screenshots/owasp-zap/06-zap-baseline-summary.png)

**3. HTML report summary (Medium: 5, Low: 4, Informational: 1):**
![ZAP HTML Report](../static/screenshots/owasp-zap/07-zap-html-report.png)

## Mitigation / Secure Configuration
The baseline scan produced 6 warnings (WARN-NEW) and 55 passes, with no critical (FAIL) findings. Key warnings:
- **X-Content-Type-Options missing** — add `X-Content-Type-Options: nosniff` in `add_security_headers`.
- **CSP incomplete** — define `default-src`, `script-src`, `style-src`, `form-action`, `base-uri`.
- **Server version disclosure** — hide or generalize the `Server` header in production.
- **Debug error messages / Application Error Disclosure (500 on `/login`)** — ZAP triggered a 500 error; the application should handle invalid requests gracefully and avoid exposing tracebacks.
- **Absence of Anti-CSRF Tokens** — marked as False Positive (registration form does not require CSRF; `/change-password` and `/logout` are already protected).

**Key Takeaway:** Containerizing ZAP enables repeatable, automated DAST scans against the application via Docker networking. The `--autooff` flag and explicit port binding (`-P 8080`) were required to work around known ZAP Docker quirks. The scan confirms that while the application has solid baseline protections (55 PASS), configuration-level issues (headers, CSP, error handling) remain.