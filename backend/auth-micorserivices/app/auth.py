from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from models import User
from db import get_db
from schemas import UserCreate, Token, UserConfirmCode
from security import hash_password, verify_password
from jwt_utils import create_access_token
from send_message import send_welcome_email,send_generated_number

router = APIRouter(prefix="/auth", tags=["auth"])


from utils import generate_confirm_token
@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(
    user: UserCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(400, "User already exists")

    number = send_generated_number(background_tasks, user.email)


    background_tasks.add_task(send_welcome_email, background_tasks, user.email, user.name)

    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password),
        name=user.name,
        confirm_number=number,
        active=False,
    )

    db.add(new_user)
    db.commit()

    return {"message": "Check your email"}

# 🔑 Логин
@router.post("/confirm-code", status_code=status.HTTP_200_OK)
async def confirm_code(form_data: UserConfirmCode , db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    print(user.confirm_number,form_data.code)
    if verify_password(form_data.password, user.hashed_password) and int(form_data.code) == user.confirm_number:
        user.active = True
        db.add(user)
        db.commit()
        return {"message": "User confirmed successfully"}

    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password or code")



@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    if not user.active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User is not confirmed yet")

    access_token = create_access_token(
        data={"sub": user.email},
        expires_delta=timedelta(minutes=30)
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
