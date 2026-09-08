"""Xabar matnlarini shakllantiruvchi yordamchi funksiyalar."""
from aiogram.types import User as TgUser

from database.models import Admin, Order
from locales.texts import city_name, t


def order_route(order: Order, lang: str) -> str:
    """Yo'nalishni 'A → B' ko'rinishida qaytaradi."""
    return f"{city_name(order.from_city, lang)} → {city_name(order.to_city, lang)}"


def user_mention(tg_user: TgUser) -> str:
    """Adminga ko'rsatiladigan foydalanuvchi ko'rinishi."""
    if tg_user.username:
        return f"@{tg_user.username}"
    return tg_user.full_name or str(tg_user.id)


def admin_order_text(order: Order, tg_user: TgUser, lang: str) -> str:
    """Adminga yuboriladigan yangi buyurtma matni."""
    return t(
        "new_order_admin",
        lang,
        id=order.id,
        route=order_route(order, lang),
        time=order.departure_time,
        phone=order.phone,
        user=user_mention(tg_user),
    )


def user_confirmed_text(order: Order, lang: str) -> str:
    """Yo'lovchiga yuboriladigan tasdiq (haydovchi) matni."""
    return t(
        "order_confirmed_user",
        lang,
        route=order_route(order, lang),
        time=order.departure_time,
        name=order.driver_name,
        car=order.driver_car,
        phone=order.driver_phone,
    )


def admins_list_text(admins: list[Admin], lang: str) -> str:
    """Adminlar ro'yxati matni."""
    lines = [t("admins_list_title", lang)]
    for a in admins:
        badge = "👑" if a.role == "staff" else "👤"
        name = a.full_name or str(a.telegram_id)
        lines.append(f"{badge} {name} — <code>{a.telegram_id}</code>")
    return "\n".join(lines)
