# app/models/design.py
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class DesignChange(Base):
    __tablename__ = "design_changes"

    id = Column(Integer, primary_key=True, index=True)
    phase_id = Column(Integer, ForeignKey("phases.id"), nullable=False)
    change_description = Column(String, nullable=False)
    requested_by = Column(String, nullable=False)
    date_requested = Column(Date, nullable=False)
    status = Column(String, default="pending")

    phase = relationship("Phase", back_populates="design_changes")

    def __repr__(self):
        return f"\u003cDesignChange {self.id} {self.requested_by}\u003e"
