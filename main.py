from fastapi import FastAPI
from app.routers.home import router

app=FastAPI()
app.include_router(router)
