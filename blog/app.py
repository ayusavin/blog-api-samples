from fastapi import FastAPI

from blog.api.posts import router as posts_router

routers = {
    "/posts": posts_router,
}

app = FastAPI()

for path, router in routers.items():
    app.include_router(router, prefix=path)


__all__ = ["app"]
