# app/api/routers/quality.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...database import get_db
from ... import models, schemas

router = APIRouter(prefix="/quality", tags=["quality"])

@router.post("", response_model=schemas.QualityCheckRead)
def create_quality(qc: schemas.QualityCheckCreate, db: Session = Depends(get_db)):
    db_qc = models.QualityCheck(**qc.dict())
    db.add(db_qc)
    db.commit()
    db.refresh(db_qc)
    return db_qc

@router.get("", response_model=List[schemas.QualityCheckRead])
def read_quality(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    qcs = db.query(models.QualityCheck).offset(skip).limit(limit).all()
    return qcs

@router.get("/{qc_id}", response_model=schemas.QualityCheckRead)
def read_qc(qc_id: int, db: Session = Depends(get_db)):
    qc = db.query(models.QualityCheck).filter(models.QualityCheck.id == qc_id).first()
    if qc is None:
        raise HTTPException(status_code=404, detail="Quality check not found")
    return qc

@router.put("/{qc_id}", response_model=schemas.QualityCheckRead)
def update_qc(qc_id: int, qc: schemas.QualityCheckUpdate, db: Session = Depends(get_db)):
    db_qc = db.query(models.QualityCheck).filter(models.QualityCheck.id == qc_id).first()
    if db_qc is None:
        raise HTTPException(status_code=404, detail="Quality check not found")
    for key, value in qc.dict(exclude_unset=True).items():
        setattr(db_qc, key, value)
    db.commit()
    db.refresh(db_qc)
    return db_qc

@router.delete("/{qc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_qc(qc_id: int, db: Session = Depends(get_db)):
    db_qc = db.query(models.QualityCheck).filter(models.QualityCheck.id == qc_id).first()
    if db_qc is None:
        raise HTTPException(status_code=404, detail="Quality check not found")
    db.delete(db_qc)
    db.commit()
    return None
