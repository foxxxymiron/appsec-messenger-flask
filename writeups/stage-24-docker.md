# Docker Containerization and Security (Stage 24)

## Description
This stage focuses on containerizing the Flask Messenger application using Docker. The goal is to create a reproducible environment and apply basic security practices (non-root user, minimal base image).

## Vulnerability Analysis (Security Risks)
While Docker provides isolation, a poorly configured container can increase the attack surface. The main risks addressed in this stage are:
1. **Running as Root:** By default, Docker containers run as the `root` user. If an attacker exploits an RCE (Remote Code Execution) vulnerability, they gain full control over the container's filesystem.
2. **Large Base Images:** Using full OS images (like `ubuntu` or `python:3.10`) includes unnecessary packages and tools (e.g., compilers, curl), which an attacker can use to escalate privileges or download malware.
3. **Context Bloat:** Copying unnecessary files (like `.env` or local databases) into the image can lead to secrets leakage.

## Exploitation Steps (Implementation)
To secure the container, the following `Dockerfile` was created:
1. **Minimal Base:** Used `python:3.10-alpine` to reduce the attack surface.
2. **Non-root User:** Created a user `appuser` and switched to it using the `USER` directive.
3. **File Ownership:** Used `COPY --chown=appuser:appuser` to ensure the application files are owned by the unprivileged user.
4. **Exclusion:** Created a `.dockerignore` file to prevent `venv`, `app.db`, and `.git` from being copied into the image.

Additionally, to run the Flask app inside the container, the `app.py` file was modified: `app.run(debug=False, use_reloader=False, host='0.0.0.0')`. This ensures the app is accessible outside the container and prevents debugger crashes.

Command to build and run:
```bash
docker build -t appsec-messenger .
docker run -p 5000:5000 appsec-messenger
```

## Evidence

### Docker Container Running
![Docker Terminal](../static/screenshots/docker/01-docker-terminal.png)

### Messenger Running via Docker
![Docker App](../static/screenshots/docker/02-docker-running.png)

## Mitigation
Docker isolation is not a substitute for secure code. However, applying the Principle of Least Privilege (non-root user) and minimizing the attack surface (Alpine image, `.dockerignore`) significantly limits the damage an attacker can do if the application is compromised.