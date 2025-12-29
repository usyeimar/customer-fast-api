from typing import List

from fastapi import APIRouter, HTTPException, Query
from sqlmodel import select

from ..db import SessionDep
from ..models.customers import Customer, CustomerCreate, CustomerUpdate
from ..models.plan import Plan, CustomerPlan, StatusEnum

router = APIRouter()


@router.post("/customer", response_model=Customer, tags=["customers"])
async def customer_create(customer_data: CustomerCreate, session: SessionDep):
    customer = Customer.model_validate(customer_data.model_dump())
    session.add(customer)
    session.commit()
    session.refresh(customer)

    return customer


@router.get("/customer", response_model=List[Customer], tags=["customers"])
async def customer_list(session: SessionDep):
    return session.exec(select(Customer)).all()


@router.get("/customer/{id}", response_model=Customer, tags=["customers"])
async def customer_detail(id: int, session: SessionDep):
    customer_db = session.get(Customer, id)
    if customer_db is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer_db


@router.delete("/customer/{id}", status_code=204, tags=["customers"])
async def customer_delete(id: int, session: SessionDep):
    customer_db = session.get(Customer, id)
    if customer_db is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    session.delete(customer_db)
    session.commit()
    return {"message": f"Customer {id} deleted"}


@router.patch("/customer/{id}", response_model=Customer, tags=["customers"])
async def customer_update(id: int, customer_data: CustomerUpdate, session: SessionDep):
    customer_db = session.get(Customer, id)
    if customer_db is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    customer_data_dict = customer_data.model_dump(exclude_unset=True)
    customer_db.sqlmodel_update(customer_data_dict)
    session.add(customer_db)
    session.commit()
    session.refresh(customer_db)
    return customer_db


@router.post("/customer/{customer_id}/plans/{plan_id}", tags=["customers"])
async def customer_add_plan(
        customer_id: int,
        plan_id: int,
        session: SessionDep,
        status: StatusEnum = Query()
):
    customer_db = session.get(Customer, customer_id)
    plan_db = session.get(Plan, plan_id)

    if not customer_db or not plan_db:
        raise HTTPException(status_code=404, detail="Customer or plan not found")

    customer_plan_db = CustomerPlan(plan_id=plan_db.id, customer_id=customer_db.id, status=status)
    session.add(customer_plan_db)
    session.commit()
    return customer_db


@router.get("/customer/{customer_id}/plans", tags=["customers"])
async def get_customer_plans(
        customer_id: int,
        session: SessionDep,
        status: StatusEnum = Query(None)
):
    customer_db = session.get(Customer, customer_id)

    if not customer_db:
        raise HTTPException(status_code=404, detail="Customer not found")

    query = (
        select(CustomerPlan)
        .where(CustomerPlan.customer_id == customer_id)
        .where(CustomerPlan.status == status)
    )

    plans = session.exec(query).all()

    return plans
