from fastapi import FastAPI

from app.config import settings
from app.routers import health,pets,products
from app.routers import recommendations

app = FastAPI(title=settings.app_name, version="0.1.0")

app.include_router(health.router)
app.include_router(pets.router)
app.include_router(products.router)
app.include_router(recommendations.router)