# app/models/phase.py
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class Phase(Base):
    __tablename__ = "phases"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    name = Column(String, nullable=False)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    status = Column(String, default="planned")

    project = relationship("Project", back_populates="phases")
    materials = relationship("Material", back_populates="phase", cascade="all, delete-orphan")
    safety_inspections = relationship("SafetyInspection", back_populates="phase", cascade="all, delete-orphan")
    quality_checks = relationship("QualityCheck", back_populates="phase", cascade="all, delete-orphan")
    design_changes = relationship("DesignChange", back_populates="phase", cascade="all, delete-orphan")

    def __repr__(self):
        return f"\u003cPhase {self.id} {self.name}\u003e"
