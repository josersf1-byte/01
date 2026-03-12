from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.routers.deps import get_current_user
from app.schemas.common import SimulatorInput
from app.services.simulation_service import SimulationService

router = APIRouter(prefix="/simulation", tags=["Simulation"])


@router.post("/production")
def run_simulation(payload: SimulatorInput, db: Session = Depends(get_db), _=Depends(get_current_user)):
    return SimulationService(db).run(payload)
