"""Onboarding data models."""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class OnboardingStatus(str, Enum):
    intake = "intake"
    documents = "documents"
    compliance = "compliance"
    active = "active"


class ClientCreate(BaseModel):
    company_name: str
    contact_name: str
    contact_email: str
    industry: str | None = None
    notes: str | None = None


class Client(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    company_name: str
    contact_name: str
    contact_email: str
    industry: str | None = None
    notes: str | None = None
    status: OnboardingStatus = OnboardingStatus.intake
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class OnboardingStep(BaseModel):
    step: OnboardingStatus
    completed_at: datetime = Field(default_factory=datetime.utcnow)
    notes: str | None = None
