# app/api/routers/phase.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...database import get_db
from ... import models, schemas

router = APIRouter(prefix="/phases", tags=["phases"])

@router.post("", response_model=schemas.PhaseRead)
def create_phase(phase: schemas.PhaseCreate, db: Session = Depends(get_db)):
    db_phase = models.Phase(**phase.dict())
    db.add(db_phase)
    db.commit()
    db.refresh(db_phase)
    return db_phase

@router.get("", response_model=List[schemas.PhaseRead])
def read_phases(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    phases = db.query(models.Phase).offset(skip).limit(limit).all()
    return phases

@router.get("/{phase_id}", response_model=schemas.PhaseRead)
def read_phase(phase_id: int, db: Session = Depends(get_db)):
    phase = db.query(models.Phase).filter(models.Phase.id == phase_id).first()
    if phase is None:
        raise HTTPException(status_code=404, detail="Phase not found")
    return phase

@router.put("/{phase_id}", response_model=schemas.PhaseRead)
def update_phase(phase_id: int, phase: schemas.PhaseUpdate, db: Session = Depends(get_db)):
    db_phase = db.query(models.Phase).filter(models.Phase.id == phase_id).first()
    if db_phase is None:
        raise HTTPException(status_code=404, detail="Phase not found")
    for key, value in phase.dict(exclude_unset=True).items():
        setattr(db_phase, key, value)
    db.commit()
    db.refresh(db_phase)
    return db_phase

@router.delete("/{phase_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_phase(phase_id: int, db: Session = Depends(get_db)):
    db_phase = db.query(models.Phase).filter(models.Phase.id == phase_id).first()
    if db_phase is None:
        raise HTTPException(status_code=404, detail="Phase not found")
    db.delete(db_phase)
    db.commit()
    return None
