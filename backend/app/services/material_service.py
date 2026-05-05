from typing import Dict
from app.models.material import Material
from app.schemas.material import MaterialCreate, MaterialRead

class MaterialService:
    _db: Dict[int, Material] = {}
    _id_counter: int = 1

    def create_material(self, material_create: MaterialCreate) -> MaterialRead:
        material = Material(
            id=self._id_counter,
            name=material_create.name,
            quantity=material_create.quantity,
            unit=material_create.unit,
            cost=material_create.cost,
        )
        self._db[self._id_counter] = material
        self._id_counter += 1
        return MaterialRead(**material.dict())

    def get_material(self, material_id: int) -> MaterialRead:
        material = self._db.get(material_id)
        if not material:
            raise ValueError("Material not found")
        return MaterialRead(**material.dict())
