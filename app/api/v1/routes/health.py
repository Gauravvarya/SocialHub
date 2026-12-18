from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def root():
    return {"message": "Welcome to SocialHub API!"}

@ router.get("/health")
def health_check():
    return {"status": "healthy"}