from sqlalchemy import func, select

from app.models.entities import InventoryProduct, Product
from app.repositories.base import BaseRepository
from app.schemas.common import ProductCreate


class ProductRepository(BaseRepository):
    def list(self) -> list[Product]:
        return self.db.execute(select(Product).order_by(Product.id.desc())).scalars().all()

    def create(self, payload: ProductCreate) -> Product:
        product = Product(**payload.model_dump())
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def stock_snapshot(self) -> dict[int, int]:
        rows = self.db.execute(
            select(InventoryProduct.product_id, func.sum(InventoryProduct.quantity)).group_by(InventoryProduct.product_id)
        ).all()
        return {pid: int(qty or 0) for pid, qty in rows}
