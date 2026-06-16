# stonebridge-client-portal

Client onboarding system

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn stonebridge_client_portal.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Endpoints (v0.1)

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/health` | Service health |
| GET | `/api/v1/clients` | List clients |
| POST | `/api/v1/clients` | Create client intake |
| GET | `/api/v1/clients/{id}` | Client detail |
| POST | `/api/v1/clients/{id}/onboarding` | Advance onboarding step |

## NEXUS integration

- Registry: `Nexus/Nexus_Project_Registry.md`
- Parent ecosystem: Stonebridge operations
- Created: 2026-06-16 via `newrepo --template=fastapi`
