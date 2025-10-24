from __future__ import annotations

import datetime as dt
import uuid

from pydantic import BaseModel, Field


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class VerificationRequest(BaseModel):
    destination: str = Field(..., description="Phone number or email")
    channel: str = Field(..., pattern=r"^(sms|email)$")


class VerificationConfirm(BaseModel):
    destination: str
    channel: str
    code: str


class MemberProfileBase(BaseModel):
    display_name: str
    birth_year: int
    gender: str | None = None
    bio: str | None = None
    city_id: int
    search_radius_km: int = 10
    interest_tag_ids: list[int]


class MemberProfileResponse(MemberProfileBase):
    user_id: uuid.UUID
    avatar_object: str | None
    persona_score: int
    interests_completed: bool
    created_at: dt.datetime
    updated_at: dt.datetime


class UserResponse(BaseModel):
    id: uuid.UUID
    login_type: str
    phone_number: str | None
    email: str | None
    is_verified: bool
    profile: MemberProfileResponse | None


class ProfileUpdate(MemberProfileBase):
    pass
