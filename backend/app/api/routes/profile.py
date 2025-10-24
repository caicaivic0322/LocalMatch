from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user
from app.db.session import get_session
from app.models.user import MemberInterest, MemberProfile, User
from app.schemas.user import MemberProfileResponse, ProfileUpdate, UserResponse

router = APIRouter()


@router.get("/profile/me", response_model=UserResponse)
async def get_profile(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
) -> UserResponse:
    await session.refresh(current_user, attribute_names=["profile"])
    profile = current_user.profile
    if profile:
        await session.refresh(profile, attribute_names=["interests"])
    return UserResponse(
        id=current_user.id,
        login_type=current_user.login_type,
        phone_number=current_user.phone_number,
        email=current_user.email,
        is_verified=current_user.is_verified,
        profile=MemberProfileResponse(
            user_id=profile.user_id,
            display_name=profile.display_name,
            birth_year=profile.birth_year,
            gender=profile.gender,
            bio=profile.bio,
            city_id=profile.city_id,
            search_radius_km=profile.search_radius_km,
            interest_tag_ids=[mi.tag_id for mi in profile.interests],
            avatar_object=profile.avatar_object,
            persona_score=profile.persona_score,
            interests_completed=profile.interests_completed,
            created_at=profile.created_at,
            updated_at=profile.updated_at,
        ) if profile else None,
    )


@router.put("/profile", response_model=MemberProfileResponse)
async def update_profile(
    payload: ProfileUpdate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
) -> MemberProfileResponse:
    if len(payload.interest_tag_ids) < 3:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="At least 3 interests required")

    profile = await session.get(MemberProfile, current_user.id)
    if not profile:
        profile = MemberProfile(user_id=current_user.id)
        session.add(profile)
        await session.flush()

    profile.display_name = payload.display_name
    profile.birth_year = payload.birth_year
    profile.gender = payload.gender
    profile.bio = payload.bio
    profile.city_id = payload.city_id
    profile.search_radius_km = payload.search_radius_km
    profile.interests_completed = True

    await session.execute(delete(MemberInterest).where(MemberInterest.user_id == current_user.id))
    for tag_id in payload.interest_tag_ids:
        session.add(MemberInterest(user_id=current_user.id, tag_id=tag_id))

    await session.commit()
    await session.refresh(profile, attribute_names=["interests"])

    return MemberProfileResponse(
        user_id=profile.user_id,
        display_name=profile.display_name,
        birth_year=profile.birth_year,
        gender=profile.gender,
        bio=profile.bio,
        city_id=profile.city_id,
        search_radius_km=profile.search_radius_km,
        interest_tag_ids=[mi.tag_id for mi in profile.interests],
        avatar_object=profile.avatar_object,
        persona_score=profile.persona_score,
        interests_completed=profile.interests_completed,
        created_at=profile.created_at,
        updated_at=profile.updated_at,
    )
