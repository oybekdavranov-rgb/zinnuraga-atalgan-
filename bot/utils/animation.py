"""Futuristik "boot" animatsiyasi — /start bosilganda aqlli tizim hissi."""
import asyncio

from aiogram.types import Message

from locales.texts import t

_BAR_LEN = 12


def _render(pct: int, label: str) -> str:
    filled = round(_BAR_LEN * pct / 100)
    bar = "▰" * filled + "▱" * (_BAR_LEN - filled)
    text = (
        "🛰 <b>SHAHARLARARO</b>\n"
        "<i>— kelajak yo'llari —</i>\n"
        "━━━━━━━━━━━━━━━\n"
        f"<code>{bar}</code>  {pct}%"
    )
    if label:
        text += f"\n<i>{label}</i>"
    return text


async def boot_sequence(message: Message, lang: str | None = None) -> None:
    """Progress-bar animatsiyasini bir xabarni tahrirlab ko'rsatadi.

    lang=None bo'lsa (birinchi start, til hali tanlanmagan) — yozuvsiz,
    neytral animatsiya.
    """
    frames = [
        (12, t("boot_connecting", lang) if lang else ""),
        (58, t("boot_syncing", lang) if lang else ""),
        (100, t("boot_ready", lang) if lang else ""),
    ]
    try:
        await message.bot.send_chat_action(message.chat.id, "typing")
    except Exception:
        pass

    try:
        msg = await message.answer(_render(*frames[0]))
    except Exception:
        return

    for pct, label in frames[1:]:
        await asyncio.sleep(0.45)
        try:
            await msg.edit_text(_render(pct, label))
        except Exception:
            break
    await asyncio.sleep(0.3)
