from __future__ import annotations

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("login_type", sa.String(length=10), nullable=False),
        sa.Column("phone_number", sa.String(length=20), unique=True),
        sa.Column("email", sa.String(length=255), unique=True),
        sa.Column("password_hash", sa.String(length=255)),
        sa.Column("is_verified", sa.Boolean(), nullable=False, server_default=sa.text('false')),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.Column("last_login_at", sa.DateTime(timezone=True)),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="active"),
    )

    op.create_table(
        "member_profiles",
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("display_name", sa.String(length=64), nullable=False),
        sa.Column("birth_year", sa.Integer(), nullable=False),
        sa.Column("gender", sa.String(length=16)),
        sa.Column("bio", sa.String(length=512)),
        sa.Column("city_id", sa.Integer()),
        sa.Column("search_radius_km", sa.Integer(), server_default="10"),
        sa.Column("avatar_object", sa.String(length=256)),
        sa.Column("persona_score", sa.Integer(), server_default="50"),
        sa.Column("interests_completed", sa.Boolean(), server_default=sa.text('false')),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text('now()')),
    )

    op.create_table(
        "verification_tokens",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("channel", sa.String(length=10), nullable=False),
        sa.Column("destination", sa.String(length=120), nullable=False),
        sa.Column("code_hash", sa.String(length=255), nullable=False),
        sa.Column("attempts", sa.Integer(), server_default="0"),
        sa.Column("max_attempts", sa.Integer(), server_default="5"),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.UniqueConstraint("channel", "destination"),
    )

    op.create_table(
        "cities",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("latitude", sa.Float(), nullable=False),
        sa.Column("longitude", sa.Float(), nullable=False),
    )

    op.create_table(
        "interest_tags",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("label", sa.String(length=64), nullable=False, unique=True),
        sa.Column("category", sa.String(length=64)),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text('true')),
    )

    op.create_table(
        "member_interests",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("member_profiles.user_id", ondelete="CASCADE")),
        sa.Column("tag_id", sa.Integer(), sa.ForeignKey("interest_tags.id", ondelete="CASCADE")),
        sa.Column("weight", sa.Integer(), server_default="1"),
        sa.UniqueConstraint("user_id", "tag_id"),
    )


def downgrade() -> None:
    op.drop_table("member_interests")
    op.drop_table("interest_tags")
    op.drop_table("cities")
    op.drop_table("verification_tokens")
    op.drop_table("member_profiles")
    op.drop_table("users")
