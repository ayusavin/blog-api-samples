from datetime import datetime, timedelta
from pydantic import BaseModel, EmailStr, Field, HttpUrl

from uuid import uuid4

class PublicGetUser(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    username: str
    full_name: str
    email: EmailStr
    avatar_url: HttpUrl | None = None


class PublicLoginUser(BaseModel):
    username: str
    password: str

class PublicCreateUser(PublicLoginUser):
    full_name: str
    email: EmailStr

class User(PublicGetUser, PublicCreateUser):
    created_at: datetime = Field(default_factory=lambda: datetime.now())


SESSION_EXPIRATION_TIME = timedelta(days=1)

class PublicSession(BaseModel):
    value: str = Field(default_factory=lambda: str(uuid4()))

class Session(PublicSession):
    id: str = Field(default_factory=lambda: str(uuid4()))
    user_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    expires_at: datetime = Field(default_factory=lambda: datetime.now() + SESSION_EXPIRATION_TIME)
