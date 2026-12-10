from fastapi import FastAPI
from src.main.routes.users import users

app = FastAPI()
app.include_router(users)
