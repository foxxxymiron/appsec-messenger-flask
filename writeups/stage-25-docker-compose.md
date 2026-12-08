# Stage 25: Docker Compose — Multi-Container Environment

## Challenge Description
The objective of this stage is to transition the application from a single-container deployment to a multi-container environment using Docker Compose. The goal is to demonstrate infrastructure-level orchestration, specifically the separation of the application (Flask) and a database (PostgreSQL) into distinct services, secure network segmentation, and secure secret management.

## Vulnerability Analysis / Architectural Context
Running multiple processes inside a single container is an anti-pattern. It violates the principle of least privilege, complicates logging and health checks, and ties the lifecycle of the database to the application. Using Docker Compose solves this by defining independent services that can be managed, scaled, and updated separately.

From an AppSec perspective, the main risks in a Compose setup are:
1. Exposing internal services (like the database) to the host network.
2. Passing secrets (database passwords) via plaintext environment variables.
3. Running containers with excessive Linux capabilities.

## Exploitation Steps / Implementation
1. **Service Definition:** Created a `docker-compose.yml` file defining two services: `app` (built from the local Dockerfile) and `db` (using the official `postgres:16-alpine` image).
2. **Network Segmentation:** The `db` service is configured without any `ports` mapping. It is only accessible within the internal Docker network by its DNS name (`db`). The `app` service is mapped to `0.0.0.0:5000` to allow external access.
3. **Secret Management:** Instead of hardcoding the password in the `environment` block, a Docker secret was used. The password is stored in `secrets/db_password.txt` (excluded from Git) and mounted into the container at `/run/secrets/db_password`. The `POSTGRES_PASSWORD_FILE` environment variable tells PostgreSQL to read from this file.
4. **Startup Dependency:** Implemented a `healthcheck` for the `db` service using `pg_isready`. The `app` service uses `depends_on` with `condition: service_healthy` to ensure it only starts after the database is fully initialized.
5. **Security Hardening:** Applied `cap_drop: ALL` and `security_opt: no-new-privileges:true` to the `app` service to enforce the principle of least privilege.

## Evidence
**1. Services are up and healthy:**
![Compose PS Healthy](../static/screenshots/docker-compose/01-compose-ps-healthy.png)

**2. Network connectivity between app and db:**
![Network Ping DB](../static/screenshots/docker-compose/02-network-ping-db.png)

**3. Database is operational:**
![DB Select 1](../static/screenshots/docker-compose/03-db-select-1.png)

**4. Network segmentation (db has no exposed ports):**
![Network Segmentation](../static/screenshots/docker-compose/04-network-segmentation.png)

**5. Resolved configuration showing secrets and no db ports:**
![Compose Config Resolved](../static/screenshots/docker-compose/05-compose-config-resolved.png)

**6. Secret file is excluded from Git:**
![Gitignore Secrets](../static/screenshots/docker-compose/06-gitignore-secrets.png)

**7. Secret is mounted inside the container:**
![Secret Mounted](../static/screenshots/docker-compose/07-secret-mounted.png)

## Mitigation / Secure Configuration
The final configuration reflects secure DevSecOps practices:
* **No exposed database ports:** Prevents direct external attacks against PostgreSQL.
* **Secrets over environment variables:** Prevents credentials from leaking via `docker inspect` or logs.
* **Dropped capabilities:** Minimizes the attack surface if the application container is compromised.
* **Healthcheck dependency:** Prevents race conditions during startup.

*Note: While the `app` container continues to use SQLite internally, the `db` container (PostgreSQL) is used to demonstrate the multi-container architecture, network isolation, and secure orchestration.*