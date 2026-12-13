# Stage 28: SAST — Writing Custom Semgrep Rules

## Challenge Description
The objective of this stage is to write custom YAML rules for Semgrep. Standard rules often miss project-specific anti-patterns. Custom rules allow tailoring the scanner to detect exactly what matters for a given codebase, reducing false positives and catching regressions.

## Vulnerability Analysis / Context
Semgrep rules are defined in YAML using pattern matching. Key operators include `pattern` (structural match), `metavariable-regex` (regex check on captured variables), and `pattern-not` (exclusions). Custom rules are essential in DevSecOps to enforce project-specific security policies without relying solely on generic registry rules.

## Exploitation Steps / Implementation
1. **Rule 1 (SQL Injection):** Created a rule to detect f-strings inside `execute()` calls, while ignoring parameterized queries. Used `pattern: $CURSOR.execute($QUERY)` combined with `metavariable-regex` to check if `$QUERY` starts with `f"`.
2. **Rule 2 (HTML Injection):** Created a rule to detect manual HTML construction via `return f"..."` in Flask routes.
3. **Testing:** Ran the rules against a test file (`test_custom.py`) containing both vulnerable and safe code. Semgrep found 2 findings (the vulnerable cases) and correctly ignored the safe ones.
4. **Application to Real Code:** Ran the rules against `app.py` with the `--disable-nosem` flag (to ignore previous annotations). The SQL rule found 0 findings (all queries are parameterized), while the HTML rule found 10 findings (manual HTML construction in routes).

## Evidence
**1. Testing custom rules against sample code (2 findings, safe code ignored):**
![Semgrep Custom Rules Test](../static/screenshots/semgrep/06-semgrep-custom-rules-test.png)

**2. Applying custom rules to real application code (10 findings):**
![Semgrep Custom Rules App](../static/screenshots/semgrep/07-semgrep-custom-rules-app.png)

*Full scan log: [stage-28-semgrep-custom-app.txt](../semgrep-labs/reports/stage-28-semgrep-custom-app.txt)*

## Mitigation / Secure Configuration
The custom SQL rule correctly detects unsafe f-string usage without flagging parameterized queries, proving that custom rules can be more accurate than generic ones. The HTML rule catches manual HTML construction, which should be replaced with `render_template()` to ensure Jinja2 escaping. These rules can be integrated into CI/CD to block unsafe commits.

**Key Takeaway:** Custom rules are powerful for enforcing project-specific security policies. They reduce the need for manual `# nosemgrep` annotations by encoding security knowledge directly into the scanner.