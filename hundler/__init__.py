from aiogram import Router
from . import start, post, get, patch, delete

def hund_messages():
    router = Router()
    router.include_router(start.router)
    router.include_router(post.router)
    router.include_router(get.router)
    router.include_router(patch.router)
    router.include_router(delete.router)

    return router