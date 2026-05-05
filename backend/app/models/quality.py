# app/models/quality.py
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class QualityCheck(Base):
    __tablename__ = "quality_checks"

    id = Column(Integer, primary_key=True, index=True)
    phase_id = Column(Integer, ForeignKey("phases.id"), nullable=False)
    inspector = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    result = Column(String, nullable=False)
    remarks = Column(String, nullable=True)

    phase = relationship("Phase", back_populates="quality_checks")

    def __repr__(self):
        return f"\u003cQualityCheck {self.id} {self.inspector}\u003e"
