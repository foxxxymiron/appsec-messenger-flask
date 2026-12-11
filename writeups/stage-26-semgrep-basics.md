# Stage 26: SAST — Introduction to Semgrep

## Challenge Description
The objective of this stage is to get acquainted with Static Application Security Testing (SAST) using Semgrep. Unlike previous stages where vulnerabilities were exploited in a running application, this stage focuses on analyzing source code without execution. The goal is to install Semgrep, run it against a sample vulnerable script, analyze the results, fix the code, and understand the limitations of standard rules.

## Vulnerability Analysis / Context
Semgrep is a lightweight, open-source static analysis tool. It scans source code for patterns that indicate security vulnerabilities without running the application.

From an AppSec perspective, it is crucial to understand that SAST tools do not replace manual code review. Standard rules are designed to catch common anti-patterns, but they can produce false positives (flagging safe code) and false negatives (missing vulnerabilities). 

## Exploitation Steps / Implementation
1. **Installation:** Installed Semgrep using `pipx` to ensure proper isolation and PATH configuration on Windows.
2. **Vulnerable Code:** Created a test script (`vulnerable.py`) containing a classic SQL Injection (string concatenation in `cursor.execute`) and a Command Injection (`os.system(cmd)`).
3. **Initial Scan & Finding Limitations:** Ran `semgrep scan --config auto vulnerable.py`. 
   * **Result:** Semgrep successfully identified the SQL injection using the standard rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query`.
   * **Limitation:** Semgrep returned only 1 finding and completely missed the `os.system(cmd)` vulnerability. This demonstrates a false negative, as the standard rules for this specific context did not flag the command execution.
4. **Mitigation:** Fixed the code by using a parameterized query (`?` placeholder) and replacing `os.system` with the safer `subprocess.run(["echo", cmd])`.
5. **Re-scan:** Ran Semgrep again. The result was `0 Findings`, confirming the fixed code no longer triggers the standard rules.
6. **Data-Flow Limitation Test:** Created a "sneaky" script (`sneaky.py`) where the SQL injection was split across two functions (one builds the query, another executes it). Semgrep returned `0 Findings`. This shows that standard rules do not perform deep data-flow analysis across function boundaries.

## Evidence
**1. Semgrep detects SQL injection but misses Command injection:**
![Semgrep Vulnerable](../static/screenshots/semgrep/01-semgrep-vulnerable.png)

**2. Re-scan after mitigation returns 0 findings:**
![Semgrep Fixed](../static/screenshots/semgrep/02-semgrep-fixed.png)

**3. Semgrep misses the vulnerability when split across functions:**
![Semgrep False Negative](../static/screenshots/semgrep/03-semgrep-false-negative.png)

## Mitigation / Secure Configuration
The code was fixed by using parameterized queries (prepared statements) instead of string concatenation. Command execution was made safer by using `subprocess.run` with a list of arguments instead of `os.system`, avoiding shell interpretation.

**Key Takeaway:** SAST tools like Semgrep are powerful for catching low-hanging fruit, but they are not a silver bullet. They can miss obvious vulnerabilities if a standard rule doesn't cover that specific pattern, and they fail on complex data-flow issues. Custom rules (Stage 28) and manual review are required.