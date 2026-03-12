from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.repositories.material_repository import MaterialRepository
from app.routers.deps import get_current_user
from app.schemas.common import MaterialCreate, MaterialOut

router = APIRouter(prefix="/materials", tags=["Materials"])


@router.get("", response_model=list[MaterialOut])
def list_materials(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return MaterialRepository(db).list()


@router.post("", response_model=MaterialOut)
def create_material(payload: MaterialCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    return MaterialRepository(db).create(payload)
