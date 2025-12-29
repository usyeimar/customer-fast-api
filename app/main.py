from fastapi import FastAPI

from .routers import customers, invoice, timers, transactions, plans
from .db import create_all

app = FastAPI(lifespan=create_all)
app.include_router(customers.router)
app.include_router(invoice.router)
app.include_router(timers.router)
app.include_router(transactions.router)
app.include_router(plans.router)
