from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import models
import schemas


# INSERT EMPLOYEE
def create_employee(db: Session, emp: schemas.EmployeeCreate):
    existing = db.query(models.Employee).filter(
        models.Employee.email == emp.email
    ).first()

    if existing:
        raise ValueError("Email already exists")

    new_emp = models.Employee(
        name=emp.name,
        salary=emp.salary,
        designation=emp.designation,
        dob=emp.dob,
        doj=emp.doj,
        companyname=emp.companyname,
        address=emp.address,
        email=emp.email,
        password=emp.password
    )

    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)

    return new_emp


# GET ONE EMPLOYEE
def get_employee(db: Session, eid: int):
    return db.query(models.Employee).filter(
        models.Employee.eid == eid
    ).first()


# GET ALL EMPLOYEES
def get_all_employees(db: Session):
    return db.query(models.Employee).all()


# UPDATE EMPLOYEE
def update_employee(db: Session, eid: int, emp_data: schemas.EmployeeUpdate):
    emp = get_employee(db, eid)

    if not emp:
        return None

    existing = db.query(models.Employee).filter(
        models.Employee.email == emp_data.email,
        models.Employee.eid != eid
    ).first()

    if existing:
        raise ValueError("Email already exists")

    for key, value in emp_data.model_dump().items():
        setattr(emp, key, value)

    db.commit()
    db.refresh(emp)

    return emp


# DELETE EMPLOYEE
def delete_employee(db: Session, eid: int):
    emp = get_employee(db, eid)

    if not emp:
        return None

    db.delete(emp)
    db.commit()

    return emp
