"""SQLAlchemy models generated from the source entities."""
from sqlalchemy import Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, String, Table, Text
from sqlalchemy.orm import relationship

from app.database import Base

class ModernizedAppRecord(Base):
    __tablename__ = "modernizedapp_records"
    id = Column(Integer, primary_key=True, index=True)

    @property
    def new(self):
        return self.id is None

    code = Column(String(50), nullable=False, unique=True)
    name = Column(String(150), nullable=False)
    status = Column(String(30), nullable=True)