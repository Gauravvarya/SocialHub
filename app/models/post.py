from sqlalchemy import Column,Integer, String, Text,DateTime
from sqlalchemy.sql import func
from app.db.database import Base
class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    user_id = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())