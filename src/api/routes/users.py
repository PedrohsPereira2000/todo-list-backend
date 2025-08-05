from fastapi import APIRouter
from fastapi.responses import JSONResponse, Response

router = APIRouter(
    tags=["Users"],
)

@router.post("/registration/user")
async def create_user(
    user: str,
    password: str
):
    print(user)
    print(password)
    
@router.get("/users")
async def get_users(
    page: int,
    size: int,
    filter: str
):
    print("usuário buscado no banco")
    
@router.get("/login")
async def login(
    user: str,
    password: str
):
    print(user)
    print(password)