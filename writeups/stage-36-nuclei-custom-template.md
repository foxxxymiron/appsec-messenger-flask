# Stage 36: DAST — Writing Custom Nuclei Templates

## Challenge Description
The objective of this stage is to write a custom Nuclei template that detects the absence of rate limiting on the `/login` endpoint of the Flask messenger. The template is validated, tested against the application with rate limiting disabled (to confirm it fires), and then tested again with rate limiting enabled (to confirm it does not fire). The code was not changed in this stage except for temporarily toggling the rate limiter for demonstration.

## Vulnerability Analysis / Context
Nuclei templates are YAML files describing a check: which requests to send and which conditions (matchers) confirm a finding. The template below uses a `fuzzing` payload with 10 values to send 10 POST requests to `/login` with invalid credentials, and a DSL matcher that checks:
- the response status is not `429 Too Many Requests`;
- the response body contains the login error message (`Неверный логин или пароль`).

If the rate limiter is enabled, requests after the 5th return `429`, and the matcher does not fire on those. If the rate limiter is disabled, all 10 requests return the login error page, and the template fires on all of them.

## Exploitation Steps / Implementation
1. **Template creation:** Created `nuclei-templates-custom/missing-rate-limit.yaml` with a `fuzzing` payload (`attempt: 1..10`) and a DSL matcher.
2. **Validation:** Ran `nuclei -validate -t nuclei-templates-custom/missing-rate-limit.yaml` → `All templates validated successfully`.
3. **Test with rate limiter disabled:** Commented out `@limiter.limit("5 per minute")` in `app.py`, restarted the app, and ran the template. Result: all 10 requests passed (template fired 10 times).
4. **Test with rate limiter enabled:** Uncommented `@limiter.limit("5 per minute")`, restarted the app, and ran the template again. Result: 5 matches (requests 1, 6, 8, 9, 10); the remaining requests returned `429` and were not matched.
5. **Conclusion:** The template correctly detects the absence of rate limiting and does not fire when the limiter blocks requests.

## Evidence
**1. Template validation:**
![Nuclei Template Validate](../static/screenshots/nuclei/03-nuclei-template-validate.png)

**2. Template fires when rate limiting is disabled (10 matches):**
![Nuclei Template Scan](../static/screenshots/nuclei/04-nuclei-template-scan.png)

**3. Template partially blocked when rate limiting is enabled (5 matches, 429 on the rest):**
![Nuclei Template Blocked](../static/screenshots/nuclei/05-nuclei-template-blocked.png)

## Alert Triage
- **With rate limiter disabled:** the template fires on all 10 requests — confirms the absence of rate limiting.
- **With rate limiter enabled:** the template fires on 5 requests and does not fire on the rest (`429`). This confirms that the limiter is active and blocks requests after the 5th.

## Mitigation / Secure Configuration
- **Rate limiting is a real control:** the test proves that `@limiter.limit("5 per minute")` blocks requests after 5 attempts.
- **Custom templates are useful for behavior checks:** unlike signature-based templates (CVE/misconfig), a custom template can verify a specific protection (rate limiting) and detect its absence.
- **Code was not changed in this stage:** the rate limiter was only temporarily toggled for demonstration; it was returned to the enabled state afterward.
- **Methodological note (repository structure):** A more rigorous setup would use two repositories: one with intentionally vulnerable code (for exploitation) and one with mitigated code (for defense). In this project both states coexist in a single repository, which complicates the separation between "vulnerable" and "secure" surfaces. This is noted as a recommendation for future roadmap iterations.

**Key Takeaway:** Stage 36 is closed. The custom Nuclei template detects the absence of rate limiting on `/login` and does not fire when the limiter is enabled. The code was not modified for this stage (only the limiter was toggled for demonstration and restored).