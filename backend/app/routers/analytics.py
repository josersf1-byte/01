from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.routers.deps import get_current_user
from app.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/forecast")
def demand_forecast(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return AnalyticsService(db).demand_forecast()


@router.get("/sales-summary")
def sales_summary(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return AnalyticsService(db).sales_summary()
