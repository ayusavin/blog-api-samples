from typing import Any
from fastapi import APIRouter

from blog.api.posts.controllers import create_comment, create_post, get_comments, get_post, get_posts, delete_post, update_comment, update_post


router = APIRouter()

router.get("/")(get_posts)
router.post("/")(create_post)
router.delete("/{id}")(delete_post)
router.patch("/{id}")(update_post)
router.get("/{id}")(get_post)

router.post("/{id}/comments")(create_comment)
router.get("/{id}/comments")(get_comments)
router.patch("/{post_id}/comments/{comment_id}")(update_comment)
