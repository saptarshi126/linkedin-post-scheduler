from datetime import datetime
import logging
import requests

from app.database import SessionLocal
from app.models.scheduled_post import ScheduledPost
from app.models.linkedin_token import LinkedInToken
from app.services.linkedin_service import publish_post
from app.services.token_service import decrypt_token
from app.services.retry_service import retry_publish

logging.basicConfig(level=logging.INFO)


def check_scheduled_posts():
    db = SessionLocal()

    try:
        posts = db.query(ScheduledPost).filter(
            ScheduledPost.status == "scheduled",
            ScheduledPost.scheduled_time <= datetime.now()
        ).all()

        for post in posts:
            post.status = "processing"
            db.commit()

            try:
                saved_token = db.query(LinkedInToken).first()

                if not saved_token:
                    post.status = "failed"
                    db.commit()
                    logging.error("LinkedIn token not found")
                    continue

                token = decrypt_token(saved_token.access_token)

                user = requests.get(
                    "https://api.linkedin.com/v2/userinfo",
                    headers={"Authorization": f"Bearer {token}"},
                    timeout=10
                )
                user.raise_for_status()

                person_id = user.json()["sub"]

                response = retry_publish(
                    lambda: publish_post(token, person_id, post.content)
                )

                if response:
                    post.linkedin_post_id = response.headers.get("x-restli-id")
                    post.status = "published"
                    logging.info("Post published successfully")
                else:
                    post.status = "failed"
                    logging.error("Post publishing failed")

            except Exception as error:
                post.status = "failed"
                logging.error("Error publishing post: %s", error)

            db.commit()

    finally:
        db.close()
