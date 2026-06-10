from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.stores.schemas import StoreCreate, StoreOut
from app.modules.stores.service import store_service

router = APIRouter(prefix="/stores", tags=["stores"])


@router.post("", response_model=StoreOut)
def create_store(payload: StoreCreate, db: Session = Depends(get_db)) -> StoreOut:
    return store_service.create(db, payload)


@router.get("", response_model=list[StoreOut])
def list_stores(db: Session = Depends(get_db)) -> list[StoreOut]:
    return store_service.list(db)


@router.get("/{store_id}", response_model=StoreOut)
def get_store(store_id: str, db: Session = Depends(get_db)) -> StoreOut:
    return store_service.get(db, store_id)
