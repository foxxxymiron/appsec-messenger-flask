# Running the Messenger in Docker

## Building the Image
```bash
docker build -t appsec-messenger .
```

## Running the Container
```bash
docker run -p 5000:5000 appsec-messenger
```
The application will be available at `http://127.0.0.1:5000`.

## Alternative: Run from Docker Hub

If you don't want to build the image locally, you can pull the pre-built one:

```bash
docker pull foxxxymiron/appsec-messenger:latest
docker run -p 5000:5000 foxxxymiron/appsec-messenger:latest
```

## Container Security
- Uses a minimal base image `python:3.10-alpine`.
- The application runs as a non-privileged user `appuser` (not `root`).
- Unnecessary files (`venv`, `app.db`, `.git`) are excluded from the image via `.dockerignore`.