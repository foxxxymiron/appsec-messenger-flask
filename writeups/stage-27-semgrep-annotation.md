# Stage 27: SAST — Triage and Annotation

## Challenge Description
The objective of this stage is to apply the Semgrep scanner to the real codebase of the messenger application. The goal is to analyze the scan results, distinguish real vulnerabilities from false positives, and annotate the code to suppress false positives using `# nosemgrep` comments.

## Vulnerability Analysis / Context
Semgrep Community Edition uses pattern matching and does not perform deep data-flow analysis. This means it can flag secure code as vulnerable if it resembles an anti-pattern. This is known as a false positive. Annotating code with `# nosemgrep` tells the scanner to ignore specific findings, but it must be done carefully to avoid hiding real vulnerabilities.

## Exploitation Steps / Implementation
1. **Initial Scan:** Ran `semgrep scan --config auto app.py`. Semgrep returned 14 findings across several rules.
2. **Triage:** Manually reviewed each finding. All 14 were identified as false positives because the application already implements mitigations (e.g., SSRF protection, path traversal protection, and safe HTML rendering).
3. **Annotation:** Added `# nosemgrep` comments above the flagged lines. This included:
   - The `urllib.request.urlopen` call (already protected by SSRF checks).
   - Several `return f"..."` statements (manual HTML construction with safe, server-controlled variables).
   - The `app.run(host='0.0.0.0')` call (required for Docker).
4. **Re-scan:** Ran Semgrep again. The result was 0 findings, confirming the annotations worked.

## Evidence
**1. Initial scan before annotations (14 findings):**
![Semgrep Before Annotation](../static/screenshots/semgrep/04-semgrep-app-before-annotation.png)

*Full scan log: [stage-27-semgrep-app-before-annotations.txt](../semgrep-labs/reports/stage-27-semgrep-app-before-annotations.txt)*

**2. Re-scan after annotations (0 findings):**
![Semgrep After Annotation](../static/screenshots/semgrep/05-semgrep-app-after-annotation.png)

*Full scan log: [stage-27-semgrep-app-after-annotations.txt](../semgrep-labs/reports/stage-27-semgrep-app-after-annotations.txt)*

## Mitigation / Secure Configuration
The annotations do not fix vulnerabilities; they suppress false positives. The underlying security controls (SSRF protection, path normalization, Jinja2 escaping) were already implemented in previous stages. The key takeaway is that SAST tools require human oversight: blindly trusting them leads to either wasted time on false positives or missed vulnerabilities.