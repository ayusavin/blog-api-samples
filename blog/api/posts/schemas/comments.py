from datetime import datetime

from pydantic import BaseModel


class RequestCreateComment(BaseModel):
    content: str

class ResponseGetComment(RequestCreateComment):
    id: str
    created_at: datetime
    updated_at: datetime
    created_by: str
    updated_by: str


class Comment(ResponseGetComment):
    post_id: str
