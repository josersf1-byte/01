from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import InventoryProduct, OrderItem, Product
from app.schemas.common import ProductionPlanSuggestion


class PlanningService:
    def __init__(self, db: Session):
        self.db = db

    def suggest_production(self) -> list[ProductionPlanSuggestion]:
        stock_rows = self.db.execute(
            select(InventoryProduct.product_id, func.sum(InventoryProduct.quantity)).group_by(InventoryProduct.product_id)
        ).all()
        demand_rows = self.db.execute(
            select(OrderItem.product_id, func.avg(OrderItem.quantity)).group_by(OrderItem.product_id)
        ).all()
        stock = {pid: int(qty or 0) for pid, qty in stock_rows}
        avg_demand = {pid: float(qty or 0) for pid, qty in demand_rows}

        products = self.db.execute(select(Product)).scalars().all()
        suggestions: list[ProductionPlanSuggestion] = []
        for product in products:
            target_stock = max(20, int(avg_demand.get(product.id, 0) * 2))
            current = stock.get(product.id, 0)
            delta = max(0, target_stock - current)
            if delta > 0:
                suggestions.append(
                    ProductionPlanSuggestion(
                        product_id=product.id,
                        product_name=product.name,
                        current_stock=current,
                        target_stock=target_stock,
                        suggested_production_qty=delta,
                    )
                )
        return suggestions
