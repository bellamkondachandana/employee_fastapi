from pydantic import BaseModel, ConfigDict
from datetime import date


class EmployeeBase(BaseModel):
    name: str
    salary: float
    designation: str
    dob: date
    doj: date
    companyname: str
    address: str
    email: str


class EmployeeCreate(EmployeeBase):
    password: str


class EmployeeUpdate(EmployeeBase):
    password: str


class EmployeeResponse(EmployeeBase):
    eid: int

    model_config = ConfigDict(from_attributes=True)
