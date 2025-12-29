from dns.e164 import query
from fastapi import APIRouter, HTTPException
from sqlmodel import select

from ..db import SessionDep
from ..models.customers import Customer
from ..models.transactions import Transaction, TransactionCreate

router = APIRouter()


@router.post('/transactions', tags=["transactions"], response_model=Transaction)
async def transaction_create(transaction_data: TransactionCreate, session: SessionDep):
    transaction_data_dict = transaction_data.model_dump()
    customer_id = session.get(Customer, transaction_data_dict["customer_id"])
    if customer_id is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    new_transaction = Transaction(**transaction_data_dict)
    session.add(new_transaction)
    session.commit()
    session.refresh(new_transaction)
    return new_transaction


@router.get('/transactions', response_model=list[Transaction], tags=["transactions"])
async def transaction_list(session: SessionDep):
    query = select(Transaction)
    return session.exec(query).all()


@router.get('/transactions/{transaction_id}', response_model=Transaction, tags=["transactions"])
async def transaction_detail(transaction_id: int, session: SessionDep):
    transaction = session.get(Transaction, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction
