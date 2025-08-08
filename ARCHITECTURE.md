# SAoK ERP Architecture (summary)

- Backend: FastAPI (async), PostgreSQL, SQLAlchemy / Alembic for migrations.
- Frontend: React + Vite + TypeScript.
- Auth: JWT-based, with RBAC (roles: admin, program_manager, clinician, rehab_worker, finance, viewer).
- Modules: Users, Auth, Patients/Registry, Programs, Finance (donations/invoices), HR, Inventory, M&E, Reports, Notifications, Telemedicine links.
- Infra: Docker Compose for local/prod dev, Kubernetes manifests for cluster deployment, CI via GitHub Actions.
- Observability: Prometheus / Grafana and structured logs recommended.
- Security: TLS, secrets manager for DB and JWT secret, OWASP best-practices, rate limiting.
