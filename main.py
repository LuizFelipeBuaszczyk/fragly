from dotenv import load_dotenv

from fastapi import FastAPI

load_dotenv()

from src.routes import router
api = FastAPI()

api.include_router(router)

