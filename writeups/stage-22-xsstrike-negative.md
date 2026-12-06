# XSStrike Automation on Secure Application (Stage 22)

## Challenge Description
- **Tool:** XSStrike v3.1.5
- **Target:** Local Flask Messenger (`/search` endpoint)
- **Objective:** Test the automated XSS scanner against an application where XSS vulnerabilities have been previously mitigated (Stages 8 and 9).

## Vulnerability Analysis
During Stages 8 and 9, Reflected and DOM-based XSS vulnerabilities were identified and fixed in the application. The fix involved using safe rendering in Jinja2 templates (`{{ query }}`), which automatically HTML-encodes user input, and replacing unsafe DOM APIs (`innerHTML`) with safe ones (`textContent`).

To verify the effectiveness of these mitigations, an automated XSS scanner (XSStrike) was used against the `/search` endpoint. The goal was to confirm that the application no longer reflects executable JavaScript.

## Exploitation Steps
1. **Target Setup:** The application was running locally on `http://127.0.0.1:5000`. The `/search` endpoint requires authentication, so a valid session cookie was obtained.
2. **Execution:** XSStrike was instructed to test the `q` parameter on the search page. The session cookie was passed using the `--headers` flag.
   ```bash
   python xsstrike.py -u "http://127.0.0.1:5000/search?q=test" --headers "{\"Cookie\": \"session=<SESSION_TOKEN>\"}"
   ```
3. **Result:** XSStrike successfully analyzed the parameter but reported `No reflection found`. This indicates that the payloads injected by the scanner were HTML-encoded by the server and did not execute.

## Evidence

### XSStrike Negative Result
![XSStrike Negative Result](../static/screenshots/xsstriker/01-xsstrike-negative-result.png)

## Mitigation
The vulnerability was prevented by using secure coding practices:
1. **Output Encoding:** Jinja2 templates automatically escape HTML special characters (`<`, `>`, `"`, `'`) when using the `{{ variable }}` syntax.
2. **Safe DOM APIs:** Client-side JavaScript uses `textContent` instead of `innerHTML` to prevent DOM-based XSS.

These defenses ensure that even if an attacker attempts to inject malicious scripts, the browser treats them as plain text.