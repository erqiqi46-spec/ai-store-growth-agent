from pydantic import BaseModel, Field


class StoreCreate(BaseModel):
    name: str
    industry: str
    city: str
    district: str | None = None
    address: str | None = None
    avg_order_value: float | None = None
    main_products: list[str] = Field(default_factory=list)
    target_audience: str | None = None
    business_goal: str | None = None
    ip_type: str | None = None


class StoreOut(StoreCreate):
    id: str
    tenant_id: str = "demo-tenant"
