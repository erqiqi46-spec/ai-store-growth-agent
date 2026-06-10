from __future__ import annotations

from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import AIJob, ContentPlan, ContentPlanItem, ShootingProject, ShootingShot, Store, Tenant
from app.modules.ai_director.schemas import ShootingProjectOut, ShootingShotOut
from app.modules.content_planner.schemas import ContentPlanGenerateRequest
from app.modules.content_planner.schemas import ContentPlanItem as ContentPlanItemSchema
from app.modules.content_planner.schemas import ContentPlanOut
from app.modules.stores.schemas import StoreCreate, StoreOut

DEMO_TENANT_ID = "tenant_demo"


def ensure_demo_tenant(db: Session) -> Tenant:
    tenant = db.get(Tenant, DEMO_TENANT_ID)
    if tenant:
        return tenant
    tenant = Tenant(id=DEMO_TENANT_ID, name="Demo Tenant", plan="free", status="active")
    db.add(tenant)
    db.flush()
    return tenant


class StoreRepository:
    def create(self, db: Session, payload: StoreCreate, tenant_id: str = DEMO_TENANT_ID) -> Store:
        ensure_demo_tenant(db)
        store = Store(
            id=f"store_{uuid4().hex[:8]}",
            tenant_id=tenant_id,
            name=payload.name,
            industry=payload.industry,
            city=payload.city,
            district=payload.district,
            address=payload.address,
            avg_order_value=payload.avg_order_value,
            main_products=payload.main_products,
            target_audience=payload.target_audience,
            business_goal=payload.business_goal,
            ip_type=payload.ip_type,
        )
        db.add(store)
        db.commit()
        db.refresh(store)
        return store

    def list(self, db: Session, tenant_id: str = DEMO_TENANT_ID) -> list[Store]:
        ensure_demo_tenant(db)
        stmt = select(Store).where(Store.tenant_id == tenant_id).order_by(Store.created_at.desc())
        return list(db.scalars(stmt).all())

    def get(self, db: Session, store_id: str) -> Store | None:
        return db.get(Store, store_id)


def store_to_schema(store: Store) -> StoreOut:
    return StoreOut(
        id=store.id,
        tenant_id=store.tenant_id or DEMO_TENANT_ID,
        name=store.name,
        industry=store.industry,
        city=store.city,
        district=store.district,
        address=store.address,
        avg_order_value=float(store.avg_order_value) if store.avg_order_value is not None else None,
        main_products=list(store.main_products or []),
        target_audience=store.target_audience,
        business_goal=store.business_goal,
        ip_type=store.ip_type,
    )


store_repository = StoreRepository()


class AIJobRepository:
    def create(
        self,
        db: Session,
        *,
        job_type: str,
        input_payload: dict,
        tenant_id: str | None = None,
        store_id: str | None = None,
        model_name: str | None = None,
    ) -> AIJob:
        job = AIJob(
            id=f"job_{uuid4().hex[:12]}",
            tenant_id=tenant_id,
            store_id=store_id,
            job_type=job_type,
            input=input_payload,
            status="pending",
            model_name=model_name,
        )
        db.add(job)
        db.commit()
        db.refresh(job)
        return job

    def complete(self, db: Session, job: AIJob, output: dict, token_usage: dict | None = None) -> AIJob:
        job.output = output
        job.token_usage = token_usage or {}
        job.status = "completed"
        db.commit()
        db.refresh(job)
        return job

    def fail(self, db: Session, job: AIJob, error_message: str) -> AIJob:
        job.status = "failed"
        job.error_message = error_message
        db.commit()
        db.refresh(job)
        return job


ai_job_repository = AIJobRepository()


class ContentPlanRepository:
    def create_with_items(
        self,
        db: Session,
        *,
        store_id: str,
        payload: ContentPlanGenerateRequest,
        items: list[ContentPlanItemSchema],
    ) -> ContentPlan:
        plan = ContentPlan(
            id=f"plan_{uuid4().hex[:8]}",
            store_id=store_id,
            plan_name="7-day growth content plan",
            date_start=payload.date_start,
            date_end=payload.date_end,
            goal=payload.goal,
            status="active",
        )
        db.add(plan)
        db.flush()
        for item in items:
            db.add(
                ContentPlanItem(
                    id=item.id,
                    plan_id=plan.id,
                    store_id=store_id,
                    scheduled_date=item.scheduled_date,
                    topic=item.topic,
                    content_type=item.content_type,
                    source_module="content_planner",
                    target_audience=item.target_audience,
                    conversion_goal=item.conversion_goal,
                    status=item.status,
                    priority=item.priority,
                )
            )
        db.commit()
        db.refresh(plan)
        return plan

    def list_by_store(self, db: Session, store_id: str) -> list[ContentPlan]:
        stmt = select(ContentPlan).where(ContentPlan.store_id == store_id).order_by(ContentPlan.created_at.desc())
        return list(db.scalars(stmt).all())

    def get(self, db: Session, plan_id: str) -> ContentPlan | None:
        return db.get(ContentPlan, plan_id)

    def items(self, db: Session, plan_id: str) -> list[ContentPlanItem]:
        stmt = select(ContentPlanItem).where(ContentPlanItem.plan_id == plan_id).order_by(ContentPlanItem.scheduled_date.asc())
        return list(db.scalars(stmt).all())


content_plan_repository = ContentPlanRepository()


def content_plan_to_schema(db: Session, plan: ContentPlan) -> ContentPlanOut:
    items = [
        ContentPlanItemSchema(
            id=item.id,
            scheduled_date=item.scheduled_date,
            topic=item.topic or "",
            content_type=item.content_type or "short_video",
            target_audience=item.target_audience or "",
            conversion_goal=item.conversion_goal or "",
            priority=item.priority or "medium",
            status=item.status or "planned",
        )
        for item in content_plan_repository.items(db, plan.id)
    ]
    return ContentPlanOut(
        id=plan.id,
        store_id=plan.store_id or "",
        plan_name=plan.plan_name or "",
        goal=plan.goal or "",
        items=items,
    )


class ShootingProjectRepository:
    def create_with_shots(
        self,
        db: Session,
        *,
        store_id: str,
        plan_item_id: str | None,
        industry: str,
        video_goal: str,
        video_topic: str,
        target_audience: str,
        conversion_goal: str,
        required_preparation: list[str],
        shots: list[ShootingShotOut],
    ) -> ShootingProject:
        project = ShootingProject(
            id=f"shoot_{uuid4().hex[:8]}",
            store_id=store_id,
            plan_item_id=plan_item_id,
            industry=industry,
            video_goal=video_goal,
            video_topic=video_topic,
            target_audience=target_audience,
            conversion_goal=conversion_goal,
            total_duration_seconds=sum(shot.duration_seconds for shot in shots),
            shot_count=len(shots),
            required_preparation=required_preparation,
            status="draft",
        )
        db.add(project)
        db.flush()
        for shot in shots:
            db.add(
                ShootingShot(
                    project_id=project.id,
                    shot_order=shot.shot_order,
                    shot_name=shot.shot_name,
                    shoot_location=shot.shoot_location,
                    duration_seconds=shot.duration_seconds,
                    how_to_shoot=shot.how_to_shoot,
                    what_to_say=shot.what_to_say,
                    subtitle_text=shot.subtitle_text,
                    risk_note=shot.risk_note,
                    required_people=[],
                    required_props=[],
                    status=shot.status,
                )
            )
        db.commit()
        db.refresh(project)
        return project

    def get(self, db: Session, project_id: str) -> ShootingProject | None:
        return db.get(ShootingProject, project_id)

    def shots(self, db: Session, project_id: str) -> list[ShootingShot]:
        stmt = select(ShootingShot).where(ShootingShot.project_id == project_id).order_by(ShootingShot.shot_order.asc())
        return list(db.scalars(stmt).all())

    def update_shot_status(self, db: Session, shot_id: int, status: str) -> ShootingShot | None:
        shot = db.get(ShootingShot, shot_id)
        if not shot:
            return None
        shot.status = status
        db.commit()
        db.refresh(shot)
        return shot


shooting_project_repository = ShootingProjectRepository()


def shooting_project_to_schema(db: Session, project: ShootingProject) -> ShootingProjectOut:
    shots = [
        ShootingShotOut(
            id=shot.id,
            shot_order=shot.shot_order,
            shot_name=shot.shot_name or "",
            shoot_location=shot.shoot_location or "",
            duration_seconds=shot.duration_seconds or 0,
            how_to_shoot=shot.how_to_shoot or "",
            what_to_say=shot.what_to_say or "",
            subtitle_text=shot.subtitle_text or "",
            risk_note=shot.risk_note or "",
            status=shot.status or "pending",
        )
        for shot in shooting_project_repository.shots(db, project.id)
    ]
    return ShootingProjectOut(
        id=project.id,
        video_topic=project.video_topic or "",
        total_duration_seconds=project.total_duration_seconds or 0,
        required_preparation=list(project.required_preparation or []),
        shots=shots,
    )
