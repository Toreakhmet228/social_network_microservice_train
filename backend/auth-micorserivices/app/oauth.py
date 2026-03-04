from fastapi import APIRouter, Request, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from db import get_db
from models import User
from jwt_utils import create_access_token
from google_oauth import oauth

router = APIRouter(prefix="/auth/google", tags=["auth"])

@router.get("/login")
async def google_login(request: Request):
    redirect_uri = "http://localhost:8000/auth/google/callback"
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/callback", name="google_callback")
async def google_callback(
    request: Request,
    db: Session = Depends(get_db)
):
    token = await oauth.google.authorize_access_token(request)
    user_info = token["userinfo"]

    email = user_info["email"]
    name = user_info.get("name")
    picture = user_info.get("picture")

    user = db.query(User).filter(User.email == email).first()

    if not user:
        user = User(
            email=email,
            name=name,
            image=picture,
            active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    access_token = create_access_token(
        data={"sub": user.email}
    )

    # 🔹 Редирект на фронтенд с токеном в URL
    frontend_url = f"http://localhost:5173/?token={access_token}"
    return RedirectResponse(url=frontend_url)