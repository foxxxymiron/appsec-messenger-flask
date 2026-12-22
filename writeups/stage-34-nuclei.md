# Stage 34: DAST — Introduction to Nuclei

## Challenge Description
The objective of this stage is to get acquainted with Nuclei, a template-based vulnerability scanner, install it, update the template base, and run a scan against the local Flask messenger using relevant templates (critical/high/medium, excluding fuzzing/DoS templates). The results are analyzed and documented.

## Vulnerability Analysis / Context
Nuclei is a fast, template-based scanner written in Go. Unlike ZAP (proxy + generic scanner) or Burp (manual interception), Nuclei works with a library of YAML templates. Each template describes a specific request and a matching condition; if the condition is met, the template reports a finding.

Nuclei is designed for:
- Detecting known signatures (CVE, misconfigurations, exposures).
- Perimeter monitoring and CI/CD checks.

It does **not** perform deep data-flow analysis or find logic flaws (IDOR, business logic, race conditions), which require manual testing or a DAST scanner with session support.

## Exploitation Steps / Implementation
1. **Installation:** Downloaded the Nuclei binary (`v3.11.1`) and unpacked it into `C:\файлы Ms code\утилиты\nuclei`. Added to PATH for the current session.
2. **Template Update:** Ran `nuclei -update-templates`; the template base was updated to `v10.5.4` (149 new templates).
3. **Scan Configuration:** Ran the scan against `http://127.0.0.1:5000` with filters:
   - `-severity critical,high,medium` — only significant findings;
   - `-etags fuzz,dos` — exclude fuzzing and DoS templates;
   - `-o nuclei-reports/nuclei-report.txt` — save the report.
4. **Scan Results:**
   - Templates loaded: 7147 (signed).
   - Targets loaded: 1 (`http://127.0.0.1:5000`).
   - Interactsh server used: `oast.pro`.
   - Scan completed in 1 minute.
   - **0 matches found** (10,603 HTTP connections).
   - The report file `nuclei-reports/nuclei-report.txt` is empty.

## Evidence
**1. Nuclei scan console output (templates loaded, scan completed, 0 matches):**
![Nuclei Scan Console](../static/screenshots/nuclei/01-nuclei-scan-console.png)

## Alert Triage
Nuclei returned **no findings**. This is expected for the following reasons:
- The application uses current versions of Flask (3.1) and SQLite, which do not have known CVE signatures in the template base.
- Logic vulnerabilities (IDOR, Business Logic, Race Condition) that were introduced and mitigated in earlier stages are **outside the scope** of a template-based scanner — Nuclei looks for known signatures, not for logic flaws.
- Configuration issues (CSP, X-Content-Type-Options, Server header) are handled by ZAP (Stages 30–33), not by Nuclei.

## Mitigation / Secure Configuration
- **Nuclei is not a replacement for ZAP/Burp.** It complements them as a signature-based check.
- **Template trust:** Nuclei templates are executable code (YAML with requests/matchers). Only run signed templates from trusted sources; pin versions where possible.
- **No findings ≠ secure application:** The absence of Nuclei matches only means no known signatures were confirmed on the scanned surface. Manual testing and DAST (ZAP) remain necessary for logic flaws.

**Key Takeaway:** Stage 34 is closed. Nuclei was installed, templates were updated (7147 loaded), and the scan against the messenger completed with 0 matches. This is a valid result: the application has no known signature-based vulnerabilities on the covered surface, while logic flaws are outside Nuclei's scope.