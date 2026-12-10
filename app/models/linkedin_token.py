from sqlalchemy import Column, Integer, String
from app.database import Base

class LinkedInToken(Base):
    __tablename__ = "linkedin_tokens"

    id = Column(Integer, primary_key=True, index=True)
    access_token = Column(String, nullable=False)