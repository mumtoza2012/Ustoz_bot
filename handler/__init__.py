from aiogram import Router
from handler import start, user,user2,user3,user4,user5

router = Router()


def setup_message_router():
    router.include_router(start.router)
    router.include_router(user.router)
    router.include_router(user2.router)
    router.include_router(user3.router)
    router.include_router(user4.router)
    router.include_router(user5.router)

    return router