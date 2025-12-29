from typing import Annotated
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.params import Depends
from sqlmodel import Session, create_engine, SQLModel
from contextlib import asynccontextmanager

engine = create_engine("sqlite:///./customers.db")


def get_session():
    with Session(engine) as session:
        yield session


@asynccontextmanager
async def create_all(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


SessionDep = Annotated[Session, Depends(get_session)]
