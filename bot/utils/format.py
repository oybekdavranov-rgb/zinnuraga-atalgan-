"""Xabar matnlarini shakllantiruvchi yordamchi funksiyalar."""
import html as _html

from aiogram.types import User as TgUser

from database.models import Admin, Order
from locales.texts import city_name, t


def esc(text: object) -> str:
    """Foydalanuvchi kiritgan matnni HTML uchun xavfsiz qiladi (injection'dan himoya)."""
    if text is None:
        return ""
    return _html.escape(str(text), quote=False)


def order_route(order: Order, lang: str) -> str:
    """Yo'nalishni 'A → B' ko'rinishida qaytaradi."""
    return f"{city_name(order.from_city, lang)} → {city_name(order.to_city, lang)}"


def user_mention(tg_user: TgUser) -> str:
    """Adminga ko'rsatiladigan foydalanuvchi ko'rinishi (xavfsiz)."""
    if tg_user.username:
        return f"@{esc(tg_user.username)}"
    return esc(tg_user.full_name) or str(tg_user.id)


def order_summary_text(
    route: str, date: str, time_: str, phone: str, lang: str
) -> str:
    """Yo'lovchiga tasdiqlashdan oldin ko'rsatiladigan xulosa."""
    return t(
        "order_summary",
        lang,
        route=route,
        date=esc(date),
        time=esc(time_),
        phone=esc(phone),
    )


def admin_order_text(order: Order, tg_user: TgUser, lang: str) -> str:
    """Adminga yuboriladigan yangi buyurtma matni."""
    return t(
        "new_order_admin",
        lang,
        id=order.id,
        route=order_route(order, lang),
        date=esc(order.departure_date),
        time=esc(order.departure_time),
        phone=esc(order.phone),
        user=user_mention(tg_user),
    )


def user_confirmed_text(order: Order, lang: str) -> str:
    """Yo'lovchiga yuboriladigan tasdiq (haydovchi) matni."""
    return t(
        "order_confirmed_user",
        lang,
        route=order_route(order, lang),
        date=esc(order.departure_date),
        time=esc(order.departure_time),
        name=esc(order.driver_name),
        car=esc(order.driver_car),
        phone=esc(order.driver_phone),
    )


def active_order_text(order: Order, lang: str) -> str:
    """Foydalanuvchida faol buyurtma borligi haqidagi matn."""
    return t(
        "active_order_exists",
        lang,
        id=order.id,
        route=order_route(order, lang),
        date=esc(order.departure_date),
        time=esc(order.departure_time),
    )


def admins_list_text(admins: list[Admin], lang: str) -> str:
    """Adminlar ro'yxati matni (xavfsiz)."""
    lines = [t("admins_list_title", lang)]
    for a in admins:
        badge = "👑" if a.role == "staff" else "👤"
        name = esc(a.full_name) or str(a.telegram_id)
        lines.append(f"{badge} {name} — <code>{a.telegram_id}</code>")
    return "\n".join(lines)
