import os
import uvicorn
import logging
from fastapi.logger import logger as fastapi_logger
from dotenv import load_dotenv

gunicorn_error_logger = logging.getLogger("gunicorn.error")
gunicorn_logger = logging.getLogger("gunicorn")
uvicorn_access_logger = logging.getLogger("uvicorn.access")
uvicorn_access_logger.handlers = gunicorn_error_logger.handlers

fastapi_logger.handlers = gunicorn_error_logger.handlers

_ = load_dotenv()

if __name__ == "__main__":
    uvicorn.run("api.app:app", host=os.getenv("APP_URL"), port=int(os.getenv("APP_PORT")), reload=True)