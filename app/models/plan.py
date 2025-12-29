from enum import Enum

from sqlmodel import SQLModel, Field, Relationship, Column, JSON

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .customers import Customer


class StatusEnum(str, Enum):
    ACTIVE = "active"
    CANCELLED = "cancelled"
    EXPIRED = "expired"


class CustomerPlan(SQLModel, table=True):
    id: int = Field(primary_key=True, index=True)
    customer_id: int = Field(foreign_key="customer.id")
    plan_id: int = Field(foreign_key="plan.id")
    status: StatusEnum = Field(default=StatusEnum.ACTIVE)


class Plan(SQLModel, table=True):
    id: int = Field(primary_key=True, index=True)
    name: str = Field(default=None)
    price: float = Field(default=0.0)
    duration: int = Field(default=0)
    features: list[str] = Field(
        default_factory=list,
        sa_column=Column(JSON)
    )
    customers: list["Customer"] = Relationship(back_populates="plans", link_model=CustomerPlan)
