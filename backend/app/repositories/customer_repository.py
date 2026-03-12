from sqlalchemy import select

from app.models.entities import Customer
from app.repositories.base import BaseRepository
from app.schemas.common import CustomerCreate


class CustomerRepository(BaseRepository):
    def list(self) -> list[Customer]:
        return self.db.execute(select(Customer).order_by(Customer.id.desc())).scalars().all()

    def create(self, payload: CustomerCreate) -> Customer:
        customer = Customer(**payload.model_dump())
        self.db.add(customer)
        self.db.commit()
        self.db.refresh(customer)
        return customer
