from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.database import Base


class ScheduledPost(Base):
    __tablename__ = "scheduled_posts"

    id = Column(Integer, primary_key=True, index=True)

    content = Column(Text, nullable=False)

    scheduled_time = Column(DateTime, nullable=False)

    status = Column(String, default="scheduled")

    attempts = Column(Integer, default=0)

    linkedin_post_id = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.now)
