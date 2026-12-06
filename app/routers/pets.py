from fastapi import APIRouter, HTTPException

from app import data
from app.schemas import Pet,PetCreate

router = APIRouter(prefix="/pets", tags=["pets"])

def find_pet(pet_id: int) -> Pet:
    """Hayvon topadi,topilmasa 404 qaytaradi."""
    if pet_id not in data.PETS:
        raise HTTPException(status_code=404, detail="Bunday hayvon topilmadi")
    return data.PETS[pet_id]

@router.post("", status_code=201)
def create_pet(payload: PetCreate) -> Pet:
    pet = Pet(id = data.next_pet_id(), **payload.model_dump())
    data.PETS[pet.id] = pet
    return pet

@router.get("/{pet_id}")
def get_pet(pet_id: int) -> Pet:
    return find_pet(pet_id)
