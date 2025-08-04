from pydantic import BaseModel

class ProductsModel(BaseModel):
    name: str
    description: str
    price: float
    stock: int