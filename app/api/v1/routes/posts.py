from fastapi import APIRouter, Depends 
from app.schemas.post import postcreate
from sqlalchemy.orm import Session
from app.db.database import get_db
from sqlalchemy import text

router = APIRouter()

@router.post("/")
def create_post(post: postcreate):
    return {"message": "Post created successfully", "content": post.content}

@router.get("/db-check")
def database_check(db: Session = Depends(get_db)):
   result = db.execute(text("SELECT 1")).scalar()     
   return {"message": "Database connection successful", "result": [result]}

