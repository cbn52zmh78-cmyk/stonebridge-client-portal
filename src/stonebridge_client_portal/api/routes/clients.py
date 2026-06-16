"""Client onboarding routes."""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, HTTPException

from pydantic import BaseModel

from stonebridge_client_portal.models.onboarding import Client, ClientCreate
from stonebridge_client_portal.services import onboarding_service as svc

router = APIRouter(tags=["clients"])


class AdvanceOnboardingRequest(BaseModel):
    notes: str | None = None


@router.get("/clients", response_model=list[Client])
def list_clients() -> list[Client]:
    return svc.list_clients()


@router.post("/clients", response_model=Client, status_code=201)
def create_client(payload: ClientCreate) -> Client:
    return svc.create_client(payload)


@router.get("/clients/{client_id}", response_model=Client)
def get_client(client_id: UUID) -> Client:
    client = svc.get_client(client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return client


@router.post("/clients/{client_id}/onboarding", response_model=Client)
def advance_onboarding(client_id: UUID, body: AdvanceOnboardingRequest | None = None) -> Client:
    if not svc.get_client(client_id):
        raise HTTPException(status_code=404, detail="Client not found")
    notes = body.notes if body else None
    return svc.advance_onboarding(client_id, notes=notes)
