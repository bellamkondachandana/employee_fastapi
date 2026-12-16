from sqlalchemy import Column, Integer, String, Float, Date
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    eid = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    salary = Column(Float, nullable=False)
    designation = Column(String(100), nullable=False)
    dob = Column(Date, nullable=False)
    doj = Column(Date, nullable=False)
    companyname = Column(String(150), nullable=False)
    address = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
