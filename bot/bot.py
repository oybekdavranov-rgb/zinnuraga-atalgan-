"""Shaharlararo — Telegram bot. Kirish nuqtasi."""
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import settings
from database import crud
from database.engine import init_db, session_maker
from handlers import admin, staff, user
from middlewares.db import DbSessionMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger("shaharlararo")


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
    dp = Dispatcher(storage=MemoryStorage())

    # 3. Middleware — har bir update uchun DB sessiya + til.
    dp.update.middleware(DbSessionMiddleware(session_maker))

    # 4. Routerlar (staff -> admin -> user tartibida).
    dp.include_router(staff.router)
    dp.include_router(admin.router)
    dp.include_router(user.router)

    # 5. Ishga tushirish.
    await bot.delete_webhook(drop_pending_updates=True)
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
