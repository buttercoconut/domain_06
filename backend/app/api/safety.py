from fastapi import APIRouter, Depends
from app.schemas.safety import SafetyCheckCreate, SafetyCheckRead
from app.services.safety_service import SafetyService

router = APIRouter()

@router.post("/", response_model=SafetyCheckRead)
def create_safety_check(check: SafetyCheckCreate, service: SafetyService = Depends()):
    return service.create_safety_check(check)

@router.get("/{check_id}", response_model=SafetyCheckRead)
def get_safety_check(check_id: int, service: SafetyService = Depends()):
    return service.get_safety_check(check_id)
