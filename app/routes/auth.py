import app.config
from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from urllib.parse import urlencode

from app.database import get_db
from app.models.linkedin_token import LinkedInToken
from app.services.linkedin_service import get_access_token
from app.services.token_service import encrypt_token
from app.config import CLIENT_ID, REDIRECT_URI

router = APIRouter()


@router.get("/auth/linkedin")
def linkedin_login():
    params = {
        "response_type": "code",
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": "w_member_social openid profile"
    }

    url = "https://www.linkedin.com/oauth/v2/authorization?" + urlencode(params)
    return RedirectResponse(url)


@router.get("/auth/linkedin/callback")
def linkedin_callback(code: str, db: Session = Depends(get_db)):
    try:
        token = get_access_token(code)

        new_token = LinkedInToken(access_token=encrypt_token(token))
        db.add(new_token)
        db.commit()

        return {"message": "LinkedIn connected successfully"}

    except Exception as error:
        return {"message": "LinkedIn login failed", "error": str(error)}
