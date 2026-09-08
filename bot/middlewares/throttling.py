"""Anti-flood (throttling) middleware — spamdan himoya."""
import time
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject


class ThrottlingMiddleware(BaseMiddleware):
    """Bir foydalanuvchidan juda tez-tez keladigan xabarlarni bloklaydi."""

    def __init__(self, rate: float = 0.5) -> None:
        super().__init__()
        self.rate = rate
        self._last_time: dict[int, float] = {}

    def _prune(self, now: float) -> None:
        # Xotira o'smasligi uchun eski yozuvlarni tozalaymiz.
        if len(self._last_time) > 10_000:
            cutoff = now - 60
            self._last_time = {
                uid: ts for uid, ts in self._last_time.items() if ts > cutoff
            }

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        user = data.get("event_from_user")
        if user is not None:
            now = time.monotonic()
            last = self._last_time.get(user.id, 0.0)
            if now - last < self.rate:
                # Juda tez — jimgina e'tiborsiz qoldiramiz.
                if isinstance(event, CallbackQuery):
                    try:
                        await event.answer()
                    except Exception:
                        pass
                return None
            self._last_time[user.id] = now
            self._prune(now)
        return await handler(event, data)
