from fastapi import APIRouter, Depends
from app.schemas.material import MaterialCreate, MaterialRead
from app.services.material_service import MaterialService

router = APIRouter()

@router.post("/", response_model=MaterialRead)
def create_material(material: MaterialCreate, service: MaterialService = Depends()):
    return service.create_material(material)

@router.get("/{material_id}", response_model=MaterialRead)
def get_material(material_id: int, service: MaterialService = Depends()):
    return service.get_material(material_id)
