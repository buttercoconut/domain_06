# app/api/routers/safety.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...database import get_db
from ... import models, schemas

router = APIRouter(prefix="/safety", tags=["safety"])

@router.post("", response_model=schemas.SafetyInspectionRead)
def create_inspection(inspection: schemas.SafetyInspectionCreate, db: Session = Depends(get_db)):
    db_inspection = models.SafetyInspection(**inspection.dict())
    db.add(db_inspection)
    db.commit()
    db.refresh(db_inspection)
    return db_inspection

@router.get("", response_model=List[schemas.SafetyInspectionRead])
def read_inspections(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    inspections = db.query(models.SafetyInspection).offset(skip).limit(limit).all()
    return inspections

@router.get("/{inspection_id}", response_model=schemas.SafetyInspectionRead)
def read_inspection(inspection_id: int, db: Session = Depends(get_db)):
    inspection = db.query(models.SafetyInspection).filter(models.SafetyInspection.id == inspection_id).first()
    if inspection is None:
        raise HTTPException(status_code=404, detail="Inspection not found")
    return inspection

@router.put("/{inspection_id}", response_model=schemas.SafetyInspectionRead)
def update_inspection(inspection_id: int, inspection: schemas.SafetyInspectionUpdate, db: Session = Depends(get_db)):
    db_inspection = db.query(models.SafetyInspection).filter(models.SafetyInspection.id == inspection_id).first()
    if db_inspection is None:
        raise HTTPException(status_code=404, detail="Inspection not found")
    for key, value in inspection.dict(exclude_unset=True).items():
        setattr(db_inspection, key, value)
    db.commit()
    db.refresh(db_inspection)
    return db_inspection

@router.delete("/{inspection_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inspection(inspection_id: int, db: Session = Depends(get_db)):
    db_inspection = db.query(models.SafetyInspection).filter(models.SafetyInspection.id == inspection_id).first()
    if db_inspection is None:
        raise HTTPException(status_code=404, detail="Inspection not found")
    db.delete(db_inspection)
    db.commit()
    return None
