"""Har bir update uchun DB sessiya ochib, foydalanuvchi va tilni yuklaydigan middleware."""
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from sqlalchemy.ext.asyncio import async_sessionmaker

from database import crud
from locales.texts import DEFAULT_LANG


class DbSessionMiddleware(BaseMiddleware):
    def __init__(self, session_maker: async_sessionmaker) -> None:
        super().__init__()
        self.session_maker = session_maker

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        async with self.session_maker() as session:
            data["session"] = session

            tg_user = data.get("event_from_user")
            user = None
            if tg_user is not None and not tg_user.is_bot:
                user = await crud.get_user(session, tg_user.id)

            data["user"] = user
            data["lang"] = user.language if (user and user.language) else DEFAULT_LANG

            return await handler(event, data)
