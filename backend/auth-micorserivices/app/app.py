from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from friends import router as friends_router
from config import settings
from auth import router as auth_router
from starlette.middleware.sessions import SessionMiddleware
from oauth import router as oauth_router
from messages import router as messages_router
app=FastAPI()


app.include_router(auth_router)
app.include_router(oauth_router)
app.include_router(friends_router)
app.include_router(messages_router)

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SECRET_KEY,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins="*",      # или ["*"] для всех (только на dev!)
    allow_credentials=True,
    allow_methods=["*"],        # GET, POST, PUT, DELETE, OPTIONS...
    allow_headers=["*"],
)

@app.get("/test")
def test():
    return {"test":"hello world"}

if __name__=="__main__":
    from db import Base, engine

    Base.metadata.create_all(engine)
    uvicorn.run(app=app,port=8000,host="localhost")
