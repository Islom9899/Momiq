from typing import Literal

from pydantic import BaseModel, Field

Species = Literal["dog","cat"]
AgeGroup = Literal["young","adult","senior","all"]
Category = Literal["food","toy","care","accessory"]


class Product(BaseModel):
    id:int
    name:str
    species:Species
    category:Category
    age_group:AgeGroup
    price: int = Field(ge=0, description="Narxi, so'mda")
    popularity: int = Field(ge=0, description="O'tgan oyda nechta sotilgani")

class PetCreate(BaseModel):
    """Mijoz yuboradigan ma'lumot: id yo'q, uni server beradi"""
    name:str = Field(min_length=1, max_length=30)
    species:Species
    age_years: float = Field(ge=0, le=30)
    weight_kg: float = Field(ge=0, le=120)

class Pet(PetCreate):
    """Bazada saqlanadigan hayvon: PetCreate + id."""
    id:int

class Recomendation(BaseModel):
    product:Product
    score:float
    reason:str
