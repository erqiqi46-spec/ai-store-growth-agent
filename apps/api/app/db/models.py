from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, ForeignKey, Integer, Numeric, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    plan: Mapped[str] = mapped_column(Text, default="free", nullable=False)
    status: Mapped[str] = mapped_column(Text, default="active", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    tenant_id: Mapped[str | None] = mapped_column(ForeignKey("tenants.id"))
    email: Mapped[str | None] = mapped_column(Text, unique=True)
    phone: Mapped[str | None] = mapped_column(Text)
    password_hash: Mapped[str | None] = mapped_column(Text)
    name: Mapped[str | None] = mapped_column(Text)
    role: Mapped[str] = mapped_column(Text, default="owner", nullable=False)
    status: Mapped[str] = mapped_column(Text, default="active", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Store(Base):
    __tablename__ = "stores"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    tenant_id: Mapped[str | None] = mapped_column(ForeignKey("tenants.id"))
    name: Mapped[str] = mapped_column(Text, nullable=False)
    industry: Mapped[str] = mapped_column(Text, nullable=False)
    city: Mapped[str] = mapped_column(Text, nullable=False)
    district: Mapped[str | None] = mapped_column(Text)
    address: Mapped[str | None] = mapped_column(Text)
    business_area: Mapped[str | None] = mapped_column(Text)
    avg_order_value: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    main_products: Mapped[list[str]] = mapped_column(JSONB, default=list)
    target_audience: Mapped[str | None] = mapped_column(Text)
    business_goal: Mapped[str | None] = mapped_column(Text)
    ip_type: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ContentPlan(Base):
    __tablename__ = "content_plans"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    store_id: Mapped[str | None] = mapped_column(ForeignKey("stores.id"))
    plan_name: Mapped[str | None] = mapped_column(Text)
    date_start: Mapped[date | None] = mapped_column(Date)
    date_end: Mapped[date | None] = mapped_column(Date)
    goal: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str | None] = mapped_column(Text, default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ContentPlanItem(Base):
    __tablename__ = "content_plan_items"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    plan_id: Mapped[str | None] = mapped_column(ForeignKey("content_plans.id"))
    store_id: Mapped[str | None] = mapped_column(ForeignKey("stores.id"))
    scheduled_date: Mapped[date | None] = mapped_column(Date)
    topic: Mapped[str | None] = mapped_column(Text)
    content_type: Mapped[str | None] = mapped_column(Text)
    source_module: Mapped[str | None] = mapped_column(Text)
    source_ref_id: Mapped[str | None] = mapped_column(Text)
    target_audience: Mapped[str | None] = mapped_column(Text)
    conversion_goal: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str | None] = mapped_column(Text, default="planned")
    priority: Mapped[str | None] = mapped_column(Text, default="medium")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ShootingProject(Base):
    __tablename__ = "shooting_projects"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    store_id: Mapped[str | None] = mapped_column(ForeignKey("stores.id"))
    plan_item_id: Mapped[str | None] = mapped_column(ForeignKey("content_plan_items.id"))
    industry: Mapped[str | None] = mapped_column(Text)
    video_goal: Mapped[str | None] = mapped_column(Text)
    video_topic: Mapped[str | None] = mapped_column(Text)
    target_audience: Mapped[str | None] = mapped_column(Text)
    conversion_goal: Mapped[str | None] = mapped_column(Text)
    total_duration_seconds: Mapped[int | None] = mapped_column(Integer)
    shot_count: Mapped[int | None] = mapped_column(Integer)
    required_preparation: Mapped[list[str]] = mapped_column(JSONB, default=list)
    status: Mapped[str | None] = mapped_column(Text, default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ShootingShot(Base):
    __tablename__ = "shooting_shots"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    project_id: Mapped[str | None] = mapped_column(ForeignKey("shooting_projects.id"))
    shot_order: Mapped[int] = mapped_column(Integer, nullable=False)
    shot_name: Mapped[str | None] = mapped_column(Text)
    shoot_location: Mapped[str | None] = mapped_column(Text)
    duration_seconds: Mapped[int | None] = mapped_column(Integer)
    how_to_shoot: Mapped[str | None] = mapped_column(Text)
    what_to_say: Mapped[str | None] = mapped_column(Text)
    subtitle_text: Mapped[str | None] = mapped_column(Text)
    risk_note: Mapped[str | None] = mapped_column(Text)
    required_people: Mapped[list[str]] = mapped_column(JSONB, default=list)
    required_props: Mapped[list[str]] = mapped_column(JSONB, default=list)
    status: Mapped[str | None] = mapped_column(Text, default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class AIJob(Base):
    __tablename__ = "ai_jobs"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    tenant_id: Mapped[str | None] = mapped_column(ForeignKey("tenants.id"))
    store_id: Mapped[str | None] = mapped_column(ForeignKey("stores.id"))
    job_type: Mapped[str] = mapped_column(Text, nullable=False)
    input: Mapped[dict] = mapped_column(JSONB, default=dict)
    output: Mapped[dict] = mapped_column(JSONB, default=dict)
    status: Mapped[str | None] = mapped_column(Text, default="pending")
    error_message: Mapped[str | None] = mapped_column(Text)
    model_name: Mapped[str | None] = mapped_column(Text)
    token_usage: Mapped[dict] = mapped_column(JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
