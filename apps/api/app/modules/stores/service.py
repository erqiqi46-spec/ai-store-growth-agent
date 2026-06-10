from sqlalchemy.orm import Session

from app.core.exceptions import not_found
from app.db.repositories import store_repository, store_to_schema
from app.modules.stores.schemas import StoreCreate, StoreOut


class StoreService:
    def create(self, db: Session, payload: StoreCreate) -> StoreOut:
        store = store_repository.create(db, payload)
        return store_to_schema(store)

    def list(self, db: Session) -> list[StoreOut]:
        stores = store_repository.list(db)
        if not stores:
            self.create(
                db,
                StoreCreate(
                    name="Demo Hotpot",
                    industry="hotpot",
                    city="chengdu",
                    district="jinjiang",
                    address="near chunxi road",
                    avg_order_value=118,
                    main_products=["beef tallow broth", "fresh sliced beef", "tripe"],
                    target_audience="young diners within 3km looking for group meals",
                    business_goal="group-buying",
                    ip_type="sincere owner",
                ),
            )
            stores = store_repository.list(db)
        return [store_to_schema(store) for store in stores]

    def get(self, db: Session, store_id: str) -> StoreOut:
        store = store_repository.get(db, store_id)
        if not store:
            raise not_found("Store not found")
        return store_to_schema(store)


store_service = StoreService()
