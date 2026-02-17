from fastapi import APIRouter
from pydantic import BaseModel



router = APIRouter(prefix="/products",
                    tags=["products"],
                    responses={404: {"message": "Product not found"}})

class Product(BaseModel):
    id: int
    name: str
    price: float

product_list = [Product(id=1, name="Product 1", price=10.0), Product(id=2, name="Product 2", price=20.0)]

@router.get("/")
async def products():
    return product_list

@router.get("/{id}")
async def product(id: int):
    return search_product(id)

def search_product(id: int):
    product = filter(lambda product: product.id == id, product_list)
    try:
        return list(product)[0]
    except:
        return {"error": "Product not found"}