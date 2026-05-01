from fastapi import FastAPI

from routes import router

api = FastAPI()

api.include_router(router)

