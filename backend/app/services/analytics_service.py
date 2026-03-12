from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import OrderItem, Product, Sale
from app.schemas.common import DemandForecastPoint


class AnalyticsService:
    def __init__(self, db: Session):
        self.db = db

    def demand_forecast(self) -> list[DemandForecastPoint]:
        product_rows = self.db.execute(select(Product)).scalars().all()
        demand_rows = self.db.execute(
            select(OrderItem.product_id, func.avg(OrderItem.quantity)).group_by(OrderItem.product_id)
        ).all()
        demand_map = {pid: float(avg_qty or 0) for pid, avg_qty in demand_rows}
        result = []
        for p in product_rows:
            avg = demand_map.get(p.id, 0)
            result.append(
                DemandForecastPoint(
                    product_id=p.id,
                    product_name=p.name,
                    avg_monthly_demand=round(avg, 2),
                    next_month_forecast=round(avg * 1.1, 2),
                )
            )
        return result

    def sales_summary(self) -> dict:
        total_sales = self.db.execute(select(func.coalesce(func.sum(Sale.total_amount), 0))).scalar_one()
        avg_ticket = self.db.execute(select(func.coalesce(func.avg(Sale.total_amount), 0))).scalar_one()
        return {"total_sales": float(total_sales), "avg_ticket": float(avg_ticket)}
