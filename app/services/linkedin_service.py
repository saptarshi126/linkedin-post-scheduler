import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_access_token(code):
    url = "https://www.linkedin.com/oauth/v2/accessToken"

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "client_id": os.getenv("LINKEDIN_CLIENT_ID"),
        "client_secret": os.getenv("LINKEDIN_CLIENT_SECRET"),
        "redirect_uri": os.getenv("LINKEDIN_REDIRECT_URI")
    }

    response = requests.post(url, data=data)
    response.raise_for_status()

    return response.json()["access_token"]


def publish_post(token, person_id, content):
    url = "https://api.linkedin.com/rest/posts"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0",
        "Linkedin-Version": "202610"
    }

    data = {
        "author": f"urn:li:person:{person_id}",
        "commentary": content,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED"
        },
        "lifecycleState": "PUBLISHED"
    }

    response = requests.post(url, headers=headers, json=data)
    return response
