from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from starlette.status import HTTP_404_NOT_FOUND

from database.database import Product_db, get_db_session
from models.products_schema import ProductsModel



product_router = APIRouter(prefix="/products")



@product_router.get("/")
async def get_all_products(db: Session = Depends(get_db_session)):
    product = db.exec(select(Product_db)).all()
    if product is None:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Product not found")
    return {
        "status": "ok",
        "message": "All products retrieved successfully",
        "data": product
    }


@product_router.post("/", response_model=ProductsModel)
async def create_product(product: ProductsModel, db: Session = Depends(get_db_session)):
    products = Product_db(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock
    )
    db.add(products)
    db.commit()
    db.refresh(products)
    return products


@product_router.put("/{product_id}")
async def update_product(product_id: int, product: ProductsModel, db: Session = Depends(get_db_session)):
    product_db = db.get(Product_db, product_id)
    if product_db is None:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Product not found")
    product_db.name = product.name
    product_db.description = product.description
    product_db.price = product.price
    product_db.stock = product.stock
    db.commit()
    db.refresh(product_db)
    return product_db

@product_router.delete("/{product_id}")
async def delete_product(product_id: int, db: Session = Depends(get_db_session)):
    product_db = db.get(Product_db, product_id)
    if product_db is None:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Product not found")
    db.delete(product_db)
    db.commit()
    return {"message": "Product deleted successfully"}