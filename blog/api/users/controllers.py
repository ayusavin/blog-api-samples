from blog.api.users.schemas import PublicCreateUser, PublicLoginUser, Session, User
from blog.api.users.models import SessionModel, UserModel

user_model = UserModel()
session_model = SessionModel()


async def login_user(user: PublicLoginUser) -> User:
    existing_users = user_model.list(filter={"username": user.username, "password": user.password})
    if not existing_users:
        raise Exception("Invalid username or password")
    session = Session(user_id=existing_users[0].id)
    session_model.create(session)
    return session

async def create_user(user: PublicCreateUser) -> User:
    user = User(**user.model_dump())
    existing_users_with_username = user_model.list(filter={"username": user.username})
    existing_users_with_email = user_model.list(filter={"email": user.email})
    existing_users = existing_users_with_username + existing_users_with_email
    if existing_users:
        raise Exception("User already exists")
    return user_model.create(user)

async def get_user(id: str) -> User:
    return user_model.get(id)

async def update_user(user_id: str, user: PublicCreateUser) -> User:
    return user_model.update(user_id, user)

async def get_users() -> list[User]:
    return user_model.list()
