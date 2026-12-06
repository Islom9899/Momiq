from fastapi import APIRouter

from app.config import settings

router = APIRouter(tags=["health"])


@router.get("/")
def root():
    return {"message": f"{settings.app_name}ga xush kelibsiz!"}

@router.get("/health")
def health():
    return {"status": "ok"}

