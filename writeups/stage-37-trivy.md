# Stage 37: SCA — Introduction to Trivy

## Challenge Description
The objective of this stage is to get acquainted with Software Composition Analysis (SCA) using Trivy. Unlike SAST (which analyzes your own code) and DAST (which analyzes a running application), SCA analyzes third-party dependencies and base container images for known CVEs. The task is to install Trivy, scan the project dependencies (`requirements.txt`) and the Docker image (`foxxxymiron/appsec-messenger:latest`), and triage/prioritize the findings.

## Vulnerability Analysis / Context
SCA is a separate layer in the AppSec toolchain. It answers the question: "Do any of the third-party libraries or base image packages I use have known CVEs?" This is different from SAST (which finds logic flaws in your own code) and DAST (which finds runtime behavior issues).

Trivy is a CLI scanner that supports:
- **Container images** — scans OS packages (Alpine) and language-specific packages (Python).
- **Filesystem** — scans dependency manifests (`requirements.txt`).
- **IaC** — checks `Dockerfile`, `docker-compose.yml`, Terraform, Kubernetes.
- **Secrets** — detects hardcoded credentials.

A key nuance: Trivy's `requirements.txt` scan only detects **direct dependencies** unless the file was generated with `pip freeze` (which includes transitive dependencies) [citation:4][citation:11]. This explains why the `requirements.txt` scan returned 0 findings while the image scan found 20 Python-package vulnerabilities (transitive dependencies inside the image).

## Exploitation Steps / Implementation
1. **Installation:** Downloaded Trivy v0.77.0 binary and added it to PATH.
2. **Dependency scan:** Ran `trivy fs --scanners vuln requirements.txt`. Result: **0 vulnerabilities** (direct dependencies are clean).
3. **Image scan:** Ran `trivy image foxxxymiron/appsec-messenger:latest`. Result: **Alpine 3.24.2 — 86 findings** (HIGH: 38, MEDIUM: 33, LOW: 14, CRITICAL: 0); **Python packages — 20 findings** (CRITICAL: 1, HIGH: 7, MEDIUM: 9, LOW: 3); **Secrets — 3 findings** (JWT examples in `sqlmap` docstrings — false positives).
4. **Report export:** Saved reports to `trivy-reports/trivy-fs-report.txt` and `trivy-reports/trivy-image-report.txt`.

## Evidence
**1. Dependency scan (`requirements.txt`) — 0 vulnerabilities:**
![Trivy FS Report](../static/screenshots/trivy/01-trivy-fs-report.png)

**2. Image scan summary (Alpine 86, Python 20, Secrets 3):**
![Trivy Image Summary](../static/screenshots/trivy/02-trivy-image-summary.png)

**3. CRITICAL and HIGH findings (certifi, krb5, openssl, busybox, urllib3):**
![Trivy Critical High](../static/screenshots/trivy/03-trivy-image-critical-high.png)

## Alert Triage
**Prioritization based on severity, exploitability, and reachability:**

1. **CRITICAL (1): `certifi` CVE-2026-144304** — improper certificate validation (emSign root CA included after intermediate revocation). CVSS v3.1: 7.4, CVSS v4.0: 9.1. This is **reachable** through `requests`/`urllib3` (used for TLS verification). **Fix:** upgrade `certifi` to `2026.10.18` or later [citation:2].

2. **HIGH (38 in Alpine + 7 in Python):**
   - `krb5-libs` — multiple DoS CVEs, fixes in `1.22.3-r0` / `1.22.4-r0`.
   - `libcrypto3` / `libssl3` (OpenSSL) — QUIC/CMS DoS CVEs, fixes in `3.5.10-r0`.
   - `busybox` — heap overflows, fixes in `1.37.0-r35`.
   - `musl` — CVE-2026-107891 (arbitrary code execution via integer overflow), fix in `1.2.6-r3`.
   - `sqlite-libs` — multiple CVEs, fixes in `3.54.1-r0`.
   - `zlib` — CVE-2026-85091 (heap overflow), fix in `1.3.2-r1`.
   - `urllib3` — CVE-2026-97687 (HTTPS proxy TLS configuration override), fix in `2.8.0` [citation:3].
   - `wheel`, `setuptools`, `jaraco.context`, `msgpack` — fixes available.

3. **MEDIUM / LOW:** many findings with available fixes; prioritize after CRITICAL/HIGH.

4. **Secrets (3): JWT tokens in `sqlmap/lib/utils/jwt.py`** — these are **documentation examples** in docstrings, not live credentials. Confirmed false positive (same pattern as reported in Trivy discussions) [citation:12]. **Action:** suppress with `.trivyignore` or document as accepted risk.

## Mitigation / Secure Configuration
- **Update the base image:** rebuild with a newer `python:3.10-alpine` digest to get patched `krb5`, `openssl`, `busybox`, `musl`, `sqlite-libs`, `zlib`.
- **Update Python dependencies:** `pip install --upgrade certifi urllib3 wheel setuptools` (and any other transitive packages with fixes).
- **Pin and monitor:** use `pip freeze` to generate a full `requirements.txt` with transitive dependencies so `trivy fs` covers them too [citation:4][citation:11].
- **Suppress false positives:** add `.trivyignore` with rationale for the `sqlmap` JWT docstring examples [citation:5].
- **Integrate into CI/CD:** run `trivy image --severity HIGH,CRITICAL --exit-code 1` to block builds with critical/high findings.

**Key Takeaway:** Stage 37 is closed. SCA with Trivy shows that even a "secure" project has CVEs in the base image and transitive dependencies. The `requirements.txt` scan alone (0 findings) is misleading — it only covers direct dependencies. The image scan reveals the full picture: 1 CRITICAL (`certifi`), 45 HIGH (38 Alpine + 7 Python), and 3 false-positive secrets. Prioritization should focus on **reachable** CRITICAL/HIGH (e.g., `certifi`, `urllib3`) and base-image updates.