from fastapi import APIRouter

from blog.api.users.controllers import login_user, create_user, get_user, update_user, get_users
from blog.api.users.schemas import PublicCreateUser, PublicGetUser, PublicLoginUser, PublicSession, Session, User

router = APIRouter()

@router.get("/")
async def list_users() -> list[PublicGetUser]:
    return await get_users()


@router.get("/{user_id}")
async def get_specific_user(user_id: str) -> PublicGetUser:
    return await get_user(user_id)

@router.post("/login")
async def login_specific_user(user: PublicLoginUser) -> PublicSession:
    return await login_user(user)

@router.post("/register")
async def create_specific_user(user: PublicCreateUser) -> PublicGetUser:
    return await create_user(user)

@router.patch("/{user_id}")
async def update_specific_user(user_id: str, user: PublicCreateUser) -> PublicGetUser:
    return await update_user(user_id, user)
