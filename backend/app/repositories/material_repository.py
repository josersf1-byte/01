from sqlalchemy import select

from app.models.entities import Material
from app.repositories.base import BaseRepository
from app.schemas.common import MaterialCreate


class MaterialRepository(BaseRepository):
    def list(self) -> list[Material]:
        return self.db.execute(select(Material).order_by(Material.id.desc())).scalars().all()

    def create(self, payload: MaterialCreate) -> Material:
        material = Material(**payload.model_dump())
        self.db.add(material)
        self.db.commit()
        self.db.refresh(material)
        return material
