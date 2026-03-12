from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.routers.deps import get_current_user
from app.services.planning_service import PlanningService

router = APIRouter(prefix="/planning", tags=["Planning"])


@router.get("/suggestions")
def production_suggestions(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return PlanningService(db).suggest_production()
