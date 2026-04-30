from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Payroll(Base):
    __tablename__ = 'payroll'

    id = Column(Integer, primary_key=True, autoincrement=True)
    employee_id = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)
    basic_salary = Column(Float, nullable=False)
    allowances = Column(Float, nullable=True)
    deductions = Column(Float, nullable=True)
    gross_salary = Column(Float, nullable=False)
    net_salary = Column(Float, nullable=False)
    status = Column(String(20), nullable=False, default='draft')  # options: draft/processed/paid
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Payroll(id={self.id}, employee_id={self.employee_id}, month={self.month}, year={self.year})>'
