from typing import Any
from blog.api.posts.schemas.comments import RequestCreateComment, ResponseGetComment
from blog.api.posts.schemas.posts import RequestCreatePost, ResponseGetPost, ResponseListPost


def get_posts() -> list[ResponseListPost]:
    ...

def create_post(post: RequestCreatePost) -> ResponseGetPost:
    ...

def get_post(id: str) -> ResponseGetPost:
    ...

def delete_post(id: str) -> None:
    ...

def update_post(id: str, update: dict[str, Any]) -> ResponseGetPost:
    ...

def create_comment(id: str, comment: RequestCreateComment) -> ResponseGetComment:
    ...

def get_comments(id: str) -> list[ResponseGetComment]:
    ...

def update_comment(post_id: str, comment_id: str, update: dict[str, Any]) -> ResponseGetComment:
    ...
    