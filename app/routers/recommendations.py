from typing import Annotated

from fastapi import APIRouter, Query

from app import data
from app.config import settings
from app.recommender import recommend
from app.routers.pets import find_pet
from app.schemas import Recomendation

router = APIRouter(prefix="/pets", tags=["recommendations"])

@router.get("/{pet_id}/recommendations")
def get_recomendations(
    pet_id:int,
    k: Annotated[int, Query(ge=1, le=20)]=5,
)-> list[Recomendation]:

    pet = find_pet(pet_id)
    return recommend(
        pet,
        data.PRODUCTS,
        k=k,
        age_match_bonus=settings.age_match_bonus
    )