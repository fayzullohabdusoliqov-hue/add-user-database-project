from aiogram import Router
from . import start

def hund_messages():
    router = Router()
    router.include_router(start.router)

    return router