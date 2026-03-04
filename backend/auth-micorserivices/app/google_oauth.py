from authlib.integrations.starlette_client import OAuth
from fastapi import Request
import os
from config import settings

oauth = OAuth()

oauth.register(
    name="google",
    client_id=settings.CLIENT_GOOGLE_ID,
    client_secret=settings.CLIENT_GOOGLE_SECRET,
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={
        "scope": "openid email profile"
    },
)
