from fastapi import FastAPI
from dotenv import load_dotenv

from src.routes import router

load_dotenv()

api = FastAPI()

api.include_router(router)

