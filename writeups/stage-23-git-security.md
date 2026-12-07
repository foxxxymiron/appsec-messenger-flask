# Secure Git Practices (Stage 23)

## Description
Git is a fundamental tool for version control, but its misuse can lead to severe security vulnerabilities, such as secrets leakage (passwords, API keys) or accidental deployment of vulnerable code. This stage focuses on establishing a secure development workflow using Git.

## Core Security Risks in Git
1. **Secrets Leakage:** Accidentally committing `.env` files or hardcoded credentials. Once pushed to a public repository, this data is compromised, even if deleted in later commits (it remains in the Git history).
2. **Accidental Deployment:** Pushing unstable or intentionally vulnerable code to the production branch (`main`).

## Secure Git Workflow (Best Practices)
To mitigate these risks, the following workflow is implemented:
1. **Strict `.gitignore`:** Ensuring that sensitive files (databases, environment variables, virtual environments) are never tracked. 
   - Example: In `appsec-messenger-flask`, `app.db`, `.env`, and `venv/` are ignored.
2. **Branch Isolation:** Experimental features (especially security labs) are developed in separate branches (e.g., `feature/new-auth` or `lab/sqlmap-vulnerable`). This protects the `main` branch from breaking.
3. **Meaningful Commits:** Writing descriptive commit messages that explain *what* and *why* was changed (e.g., `fix(stage-21): parameterize profile query`).
4. **Tagging Releases:** Using tags (e.g., `stage-21-sqlmap`) to mark stable checkpoints in the learning roadmap.

## Evidence (Applied in Practice)
The secure Git workflow is actively used in the two repositories:
1. **Repository separation:** Public learning materials (`appsec-writeups`) are separated from the vulnerable application code (`appsec-messenger-flask`).
2. **Prevention of secrets leakage:** The `.gitignore` file is configured from the start to prevent tracking of local databases and environments.
3. **Commit history:** The commit history reflects a structured approach to mitigating vulnerabilities (`feat`, `fix`, `docs`).

## Mitigation
To prevent secrets leakage, use tools like `git-secrets` or `trufflehog` to scan commits before pushing. If a secret is accidentally committed, it must be immediately rotated (changed), as simply deleting the file in a new commit does not remove it from the Git history.