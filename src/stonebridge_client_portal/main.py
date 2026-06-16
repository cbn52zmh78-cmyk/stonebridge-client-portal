"""FastAPI application entrypoint."""

from fastapi import FastAPI

from stonebridge_client_portal.api.routes import clients, health

app = FastAPI(
    title="stonebridge-client-portal",
    description="Client onboarding system",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(clients.router, prefix="/api/v1")


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "stonebridge-client-portal", "status": "ok", "docs": "/docs"}
