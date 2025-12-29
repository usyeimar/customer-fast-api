from fastapi import APIRouter, HTTPException
from sqlmodel import select

from ..models.plan import Plan, CustomerPlan
from ..db import SessionDep
from ..models.customers import Customer

router = APIRouter()


@router.post('/plans', tags=["plans"], response_model=Plan)
async def plan_create(plan_data: Plan, session: SessionDep):
    plan_data_dict = Plan.model_validate(plan_data.model_dump())
    
    # Check if plan with same ID exists (if ID provided)
    if plan_data.id:
        plan_db = session.get(Plan, plan_data.id)
        if plan_db:
             raise HTTPException(
                status_code=400, detail="Plan already exists"
            )

    session.add(plan_data_dict)
    session.commit()
    session.refresh(plan_data_dict)
    return plan_data_dict


@router.get('/plans', tags=["plans"], response_model=list[Plan])
async def plans(session: SessionDep):
    plans = session.exec(select(Plan)).all()
    return plans


@router.get('/plans/{plan_id}', tags=["plans"], response_model=Plan)
async def plan(plan_id: int, session: SessionDep):
    plan_db = session.get(Plan, plan_id)
    if not plan_db:
        raise HTTPException(status_code=404, detail="Plan not found")
    return plan_db


@router.get('/plans/{plan_id}/customers', tags=["plans"], response_model=list[Customer])
async def plan_customers(plan_id: int, session: SessionDep):
    plan_db = session.get(Plan, plan_id)
    if not plan_db:
        raise HTTPException(status_code=404, detail="Plan not found")
    
    statement = select(Customer).join(CustomerPlan).where(CustomerPlan.plan_id == plan_id)
    customers = session.exec(statement).all()
    return customers
