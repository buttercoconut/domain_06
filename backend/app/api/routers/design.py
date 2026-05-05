# app/api/routers/design.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...database import get_db
from ... import models, schemas

router = APIRouter(prefix="/design", tags=["design"])

@router.post("", response_model=schemas.DesignChangeRead)
def create_design(dc: schemas.DesignChangeCreate, db: Session = Depends(get_db)):
    db_dc = models.DesignChange(**dc.dict())
    db.add(db_dc)
    db.commit()
    db.refresh(db_dc)
    return db_dc

@router.get("", response_model=List[schemas.DesignChangeRead])
def read_design(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    dcs = db.query(models.DesignChange).offset(skip).limit(limit).all()
    return dcs

@router.get("/{dc_id}", response_model=schemas.DesignChangeRead)
def read_dc(dc_id: int, db: Session = Depends(get_db)):
    dc = db.query(models.DesignChange).filter(models.DesignChange.id == dc_id).first()
    if dc is None:
        raise HTTPException(status_code=404, detail="Design change not found")
    return dc

@router.put("/{dc_id}", response_model=schemas.DesignChangeRead)
def update_dc(dc_id: int, dc: schemas.DesignChangeUpdate, db: Session = Depends(get_db)):
    db_dc = db.query(models.DesignChange).filter(models.DesignChange.id == dc_id).first()
    if db_dc is None:
        raise HTTPException(status_code=404, detail="Design change not found")
    for key, value in dc.dict(exclude_unset=True).items():
        setattr(db_dc, key, value)
    db.commit()
    db.refresh(db_dc)
    return db_dc

@router.delete("/{dc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dc(dc_id: int, db: Session = Depends(get_db)):
    db_dc = db.query(models.DesignChange).filter(models.DesignChange.id == dc_id).first()
    if db_dc is None:
        raise HTTPException(status_code=404, detail="Design change not found")
    db.delete(db_dc)
    db.commit()
    return None
