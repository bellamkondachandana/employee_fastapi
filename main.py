from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas

from database import engine, get_db


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="EMPLOYEE CRUD APPLICATION")


# INSERT EMPLOYEE
@app.post("/insert", response_model=schemas.EmployeeResponse)
def insert_employee(
    emp: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_employee(db=db, emp=emp)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# GET ONE EMPLOYEE
@app.get("/getOne/{eid}", response_model=schemas.EmployeeResponse)
def get_one_employee(
    eid: int,
    db: Session = Depends(get_db)
):
    emp = crud.get_employee(db=db, eid=eid)

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    return emp


# GET ALL EMPLOYEES
@app.get("/getAll", response_model=List[schemas.EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    return crud.get_all_employees(db=db)


# UPDATE EMPLOYEE
@app.put("/update/{eid}", response_model=schemas.EmployeeResponse)
def update_employee(
    eid: int,
    emp: schemas.EmployeeUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated = crud.update_employee(
            db=db,
            eid=eid,
            emp_data=emp
        )

        if not updated:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return updated

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# DELETE EMPLOYEE
@app.delete("/delete/{eid}")
def delete_employee(
    eid: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_employee(db=db, eid=eid)

    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {"message": "Employee deleted successfully"}
