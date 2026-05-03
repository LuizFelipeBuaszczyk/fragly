from dotenv import load_dotenv

from fastapi import FastAPI

load_dotenv()

from src.routes import router
from src.handler_exception import exception_handler
api = FastAPI()

api.include_router(router)
api.add_exception_handler(Exception, exception_handler)
