# Stage 38: SCA — Trivy Report Triage

## Challenge Description
The objective of this stage is to perform triage on the Trivy report produced in Stage 37. The goal is to classify each finding (Fix / Acknowledge / Investigate), identify false positives, and produce a prioritized remediation plan.

## Vulnerability Analysis / Context
Triage is a formal process that turns a raw scanner report into actionable decisions. Each finding gets one of three outcomes:
- **Fix** — a patch exists and the vulnerability is reachable.
- **Acknowledge** — accept the risk with a documented rationale and review date.
- **Investigate** — temporarily unresolved; needs manual analysis.

SCA scanners like Trivy use **version-based detection**: they compare installed versions against CVE databases, but do not check whether the vulnerable function is actually used. This produces both false positives (e.g., secrets found in docstrings) and false negatives (transitive dependencies not covered by `requirements.txt`).

Prioritization should combine **CVSS** (technical severity), **KEV/EPSS** (real-world exploitation), and **reachability** (is the vulnerable code path used by the application).

## Exploitation Steps / Implementation
1. **Report reviewed:** `trivy-reports/trivy-image-report.txt` from Stage 37.
2. **Findings classified:**
   - Alpine 3.24.2 — 86 findings (HIGH 38, MEDIUM 33, LOW 14, CRITICAL 0, UNKNOWN 1).
   - Python packages — 20 findings (CRITICAL 1, HIGH 7, MEDIUM 9, LOW 3).
   - Secrets — 3 findings (JWT examples in `sqlmap` docstrings).
3. **False positives identified:** the 3 secrets are documentation examples (`parseJWT("...")`, `crackHMAC("...")`, `auditJWT("...")`) in `sqlmap/lib/utils/jwt.py`, not live credentials.
4. **Remediation plan:** prioritized by severity and reachability.

## Evidence
**1. Dependency scan (`requirements.txt`) — 0 vulnerabilities:**
![Trivy FS Report](../static/screenshots/trivy/01-trivy-fs-report.png)

**2. Image scan summary (Alpine 86, Python 20, Secrets 3):**
![Trivy Image Summary](../static/screenshots/trivy/02-trivy-image-summary.png)

**3. CRITICAL and HIGH findings (certifi, krb5, openssl, busybox, urllib3):**
![Trivy Critical High](../static/screenshots/trivy/03-trivy-image-critical-high.png)

*Full report: [trivy-image-report.txt](../trivy-reports/trivy-image-report.txt)*

## Alert Triage

| Category | Findings | Decision | Rationale |
|---|---|---|---|
| CRITICAL | `certifi` CVE-2026-144304 | **Fix** | Reachable via `requests`/`urllib3` (TLS verification). Update to `2026.10.18`. |
| HIGH (Alpine) | `krb5-libs`, `libcrypto3`/`libssl3`, `busybox`, `musl`, `sqlite-libs`, `zlib` | **Fix** | Rebuild the image with a newer `python:3.10-alpine` digest. |
| HIGH (Python) | `urllib3`, `wheel`, `setuptools`, `jaraco.context`, `msgpack` | **Fix** | Update dependencies. |
| MEDIUM/LOW | `pip`, `setuptools`, `msgpack`, etc. | **Fix** (secondary) | Update after CRITICAL/HIGH. |
| UNKNOWN | `krb5` CVE-2026-155441 | **Acknowledge** | Severity unknown; document as accepted risk with review date. |
| Secrets | 3 JWT tokens in `sqlmap/lib/utils/jwt.py` | **False Positive** | Documentation examples, not live credentials. Suppress via `.trivyignore`. |

## Mitigation / Secure Configuration (Remediation Plan)
1. **Immediate (CRITICAL):** `pip install --upgrade certifi` → `2026.10.18+`.
2. **High-priority (Python):** `pip install --upgrade urllib3 wheel setuptools jaraco.context msgpack`.
3. **Base image:** rebuild with a newer `python:3.10-alpine` digest to patch `krb5`, `openssl`, `busybox`, `musl`, `sqlite-libs`, `zlib`.
4. **False positives:** add `.trivyignore` with rationale for the `sqlmap` JWT docstrings.
5. **CI/CD:** add `trivy image --severity HIGH,CRITICAL --exit-code 1` as a security gate.
6. **Accepted risk:** document `krb5` CVE-2026-155441 (UNKNOWN severity) and unused packages with review dates.

**Key Takeaway:** Stage 38 is closed. Triage classified all findings: CRITICAL/HIGH are fixable and reachable; secrets are false positives; UNKNOWN findings are accepted risk. The remediation plan prioritizes the CRITICAL `certifi` and the base image update. SCA triage requires combining severity, reachability, and false-positive analysis — not just sorting by CVSS.