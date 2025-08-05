import config.database
from fastapi import FastAPI
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware
from api.routes.users import router as user_router

app = FastAPI(
    title="Todo-List",
    description="API para o sistema Todo-List do Pedro",
    version="1.0.0",
    middleware=[
        Middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_methods=["*"],
            allow_headers=["*"],
            allow_credentials=True,
        )
    ],
)

app.include_router(user_router)