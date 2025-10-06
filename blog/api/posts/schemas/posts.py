from datetime import datetime
from .comments import Comment

from pydantic import BaseModel


class RequestCreatePost(BaseModel):
    title: str
    content: str

class ResponseListPost(RequestCreatePost):
    id: str
    created_at: datetime
    updated_at: datetime

class ResponseGetPost(ResponseListPost):
    comments: list[Comment]
    

class Post(ResponseGetPost):
    ...