from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from app.data import PRODUCTS
from app.schemas import Product, Species, Category

router = APIRouter(prefix="/products", tags=["products"])

@router.get("")
def list_products(
    species: Species | None = None,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
) -> list[Product]:
    items = PRODUCTS
    if species is not None:
        items = [p for p in items if p.species==species]
    return items[:limit]

@router.get("/category")
def get_category(
    category: Category | None = None,
    limit: Annotated[int, Query(ge=1, le=50)]= 10,
) ->list[Product]:
    items = PRODUCTS
    if category is not None:
        items = [p for p in items if p.category==category]
    return items[:limit]

@router.get("/{product_id}")
def get_product(product_id:int) -> Product:
    for product in PRODUCTS:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404,detail="Bunday mahsulot topilmadi.")


