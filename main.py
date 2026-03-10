from fastapi import FastAPI
from routes.chat_routes import router,history_router
from routes.auth_routes import router_signup

app = FastAPI()

from .database import engine
from .models import Base

Base.metadata.create_all(bind=engine)

app.include_router(router)
app.include_router(router_signup)

app.include_router(history_router)
