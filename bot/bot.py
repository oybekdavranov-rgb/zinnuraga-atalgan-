"""Shaharlararo — Telegram bot. Kirish nuqtasi."""
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.base import BaseStorage
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand, ErrorEvent

from config import settings
from database import crud
from database.engine import init_db, session_maker
from handlers import admin, staff, user
from middlewares.db import DbSessionMiddleware
from middlewares.throttling import ThrottlingMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger("shaharlararo")


def build_storage() -> BaseStorage:
    """Redis mavjud bo'lsa RedisStorage, aks holda MemoryStorage."""
    if settings.redis_url:
        from aiogram.fsm.storage.redis import RedisStorage

        logger.info("FSM storage: Redis")
        return RedisStorage.from_url(settings.redis_url)
    logger.info("FSM storage: Memory (ishlab chiqarish uchun Redis tavsiya etiladi)")
    return MemoryStorage()


async def set_commands(bot: Bot) -> None:
    """Telegram menyusidagi buyruqlar ro'yxati."""
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="🚀 Boshlash / Start / Начать"),
            BotCommand(command="help", description="ℹ️ Yordam / Help / Помощь"),
            BotCommand(command="cancel", description="❌ Bekor qilish / Cancel / Отмена"),
        ]
    )


async def main() -> None:
    # 1. Bazani tayyorlash va bosh adminni (staff) kafolatlash.
    await init_db()
    async with session_maker() as session:
        await crud.ensure_staff(session, settings.staff_id)

    # 2. Bot va dispatcher.
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=build_storage())

    # 3. Middleware'lar.
    #    - throttling: spamdan himoya (message + callback darajasida)
    #    - db: har bir update uchun DB sessiya + til
    dp.message.middleware(ThrottlingMiddleware(settings.throttle_rate))
    dp.callback_query.middleware(ThrottlingMiddleware(settings.throttle_rate))
    dp.update.middleware(DbSessionMiddleware(session_maker))

    # 4. Global xatoliklar handleri.
    @dp.errors()
    async def on_error(event: ErrorEvent) -> bool:
        logger.exception("Handler xatosi: %s", event.exception)
        return True  # xato ushlangan deb belgilaymiz

    # 5. Routerlar (staff -> admin -> user tartibida).
    dp.include_router(staff.router)
    dp.include_router(admin.router)
    dp.include_router(user.router)

    # 6. Ishga tushirish.
    await bot.delete_webhook(drop_pending_updates=True)
    await set_commands(bot)
    me = await bot.get_me()
    logger.info("Bot ishga tushdi: @%s", me.username)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot to'xtatildi.")
