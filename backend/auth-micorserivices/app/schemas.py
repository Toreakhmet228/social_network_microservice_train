from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email: EmailStr
    name:str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class UserConfirmCode(BaseModel):
    code: str
    email: EmailStr
    password:str