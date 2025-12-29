from fastapi import APIRouter
from sqlmodel import select

from ..db import SessionDep
from ..models.invoice import Invoice, InvoiceCreate

router = APIRouter()

@router.post('/invoices', tags=["invoices"], response_model=Invoice)
async def invoice_create(invoice_data: InvoiceCreate, session: SessionDep):
    invoice = Invoice.model_validate(invoice_data)
    session.add(invoice)
    session.commit()
    session.refresh(invoice)
    return invoice

@router.get('/invoices', tags=["invoices"], response_model=list[Invoice])
async def invoice_list(session: SessionDep):
    return session.exec(select(Invoice)).all()
