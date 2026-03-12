from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import BillOfMaterial, Material, Product
from app.schemas.common import SimulatorInput


class SimulationService:
    def __init__(self, db: Session):
        self.db = db

    def run(self, payload: SimulatorInput) -> dict:
        product = self.db.execute(select(Product).where(Product.id == payload.product_id)).scalar_one()
        bom_rows = self.db.execute(
            select(BillOfMaterial, Material)
            .join(Material, Material.id == BillOfMaterial.material_id)
            .where(BillOfMaterial.product_id == payload.product_id)
        ).all()

        consumption = []
        material_cost = 0.0
        for bom, material in bom_rows:
            qty = payload.quantity * bom.quantity_per_unit * (1 + bom.waste_percent / 100)
            cost = qty * material.avg_unit_cost
            material_cost += cost
            consumption.append({"material": material.name, "quantity": round(qty, 2), "cost": round(cost, 2)})

        labor_cost = payload.quantity * payload.labor_cost_per_unit
        overhead = payload.quantity * payload.overhead_cost_per_unit
        total_cost = material_cost + labor_cost + overhead
        est_minutes = payload.quantity * 6

        return {
            "product": product.name,
            "quantity": payload.quantity,
            "material_consumption": consumption,
            "material_cost": round(material_cost, 2),
            "labor_cost": round(labor_cost, 2),
            "overhead_cost": round(overhead, 2),
            "estimated_total_cost": round(total_cost, 2),
            "estimated_unit_cost": round(total_cost / max(payload.quantity, 1), 2),
            "estimated_time_hours": round(est_minutes / 60, 2),
            "estimated_profit": round((product.base_price * payload.quantity) - total_cost, 2),
        }
