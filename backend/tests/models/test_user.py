from app.models.user import MemberProfile


def test_profile_defaults():
    profile = MemberProfile(user_id=1)
    assert profile.search_radius_km == 10
