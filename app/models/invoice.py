from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .customers import Customer

class InvoiceBase(SQLModel):
    customer_id: int = Field(foreign_key="customer.id")
    total: int = Field(default=0)

class Invoice(InvoiceBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    # customer: Optional["Customer"] = Relationship(back_populates="invoices") # Requires update in Customer

class InvoiceCreate(InvoiceBase):
    pass
