"""In-memory onboarding service (v0.1)."""

from __future__ import annotations

from uuid import UUID

from stonebridge_client_portal.models.onboarding import Client, ClientCreate, OnboardingStatus, OnboardingStep

_STATUS_FLOW = [
    OnboardingStatus.intake,
    OnboardingStatus.documents,
    OnboardingStatus.compliance,
    OnboardingStatus.active,
]

_clients: dict[UUID, Client] = {}


def list_clients() -> list[Client]:
    return sorted(_clients.values(), key=lambda c: c.created_at, reverse=True)


def get_client(client_id: UUID) -> Client | None:
    return _clients.get(client_id)


def create_client(payload: ClientCreate) -> Client:
    client = Client(**payload.model_dump())
    _clients[client.id] = client
    return client


def advance_onboarding(client_id: UUID, notes: str | None = None) -> Client:
    client = _clients[client_id]
    try:
        idx = _STATUS_FLOW.index(client.status)
    except ValueError:
        idx = 0
    if idx < len(_STATUS_FLOW) - 1:
        client.status = _STATUS_FLOW[idx + 1]
    from datetime import datetime

    client.updated_at = datetime.utcnow()
    _ = OnboardingStep(step=client.status, notes=notes)
    return client
