from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .customers import Customer


class TransactionBase(SQLModel):
    description: str | None = Field(default=None)
    amount: float | None = Field(default=None)


class Transaction(TransactionBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    customer_id: Optional[int] = Field(foreign_key="customer.id")
    customer: Optional["Customer"] = Relationship(back_populates="transactions")


class TransactionCreate(TransactionBase):
    customer_id: int
