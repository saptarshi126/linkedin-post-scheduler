from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime

from app.database import get_db
from app.models.scheduled_post import ScheduledPost


router = APIRouter()


class PostCreate(BaseModel):
    content: str
    scheduled_time: datetime


@router.post("/posts")
def create_post(post: PostCreate, db: Session = Depends(get_db)):

    if not post.content.strip():
        raise HTTPException(
            status_code=400,
            detail="Post content cannot be empty"
        )

    new_post = ScheduledPost(
        content=post.content,
        scheduled_time=post.scheduled_time,
        status="scheduled"
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return {
        "message": "Post scheduled successfully",
        "post_id": new_post.id,
        "status": new_post.status
    }


@router.get("/posts")
def get_posts(db: Session = Depends(get_db)):

    posts = db.query(ScheduledPost).all()

    return posts
