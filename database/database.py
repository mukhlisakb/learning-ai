import os
from sqlmodel import SQLModel, Field, Session, create_engine
from dotenv import load_dotenv

load_dotenv(override=True)

engine = create_engine(os.environ.get("DATABASE_URL", "sqlite:///./database/test.db"))

def get_db_session():
    with Session(engine) as session:
        yield session


class Product_db(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    description: str
    price: float
    stock: int