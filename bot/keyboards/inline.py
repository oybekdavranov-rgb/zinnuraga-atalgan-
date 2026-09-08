"""Inline klaviaturalar (callback tugmalar)."""
from collections.abc import Sequence

from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from database.models import Admin
from locales.texts import TERMINAL_CITIES, city_name, t


def language_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text="🇺🇿 O'zbekcha", callback_data="lang:uz")
    b.button(text="🇷🇺 Русский", callback_data="lang:ru")
    b.button(text="🇬🇧 English", callback_data="lang:en")
    b.adjust(1)
    return b.as_markup()


def direction_kb(lang: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_to_tashkent", lang), callback_data="dir:to")
    b.button(text=t("btn_from_tashkent", lang), callback_data="dir:from")
    b.adjust(1)
    return b.as_markup()


def city_kb(lang: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    for code in TERMINAL_CITIES:
        b.button(text=city_name(code, lang), callback_data=f"city:{code}")
    b.button(text=t("btn_back", lang), callback_data="back:direction")
    b.adjust(2, 2, 1)
    return b.as_markup()


def date_kb(lang: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_today", lang), callback_data="date:today")
    b.button(text=t("btn_tomorrow", lang), callback_data="date:tomorrow")
    b.button(text=t("btn_date_manual", lang), callback_data="date:manual")
    b.button(text=t("btn_back", lang), callback_data="back:city")
    b.adjust(2, 1, 1)
    return b.as_markup()


def active_order_kb(lang: str, order_id: int) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_cancel_my_order", lang), callback_data=f"myorder:cancel:{order_id}")
    b.button(text=t("btn_close", lang), callback_data="myorder:close")
    b.adjust(1)
    return b.as_markup()


def order_actions_kb(lang: str, order_id: int) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_confirm", lang), callback_data=f"order:confirm:{order_id}")
    b.button(text=t("btn_cancel_order", lang), callback_data=f"order:cancel:{order_id}")
    b.adjust(2)
    return b.as_markup()


def staff_panel_kb(lang: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_stats", lang), callback_data="panel:stats")
    b.button(text=t("btn_admins_list", lang), callback_data="panel:admins")
    b.button(text=t("btn_add_admin", lang), callback_data="panel:addadmin")
    b.button(text=t("btn_broadcast", lang), callback_data="panel:broadcast")
    b.adjust(1)
    return b.as_markup()


def admin_panel_kb(lang: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_stats", lang), callback_data="panel:stats")
    b.adjust(1)
    return b.as_markup()


def admins_list_kb(lang: str, admins: Sequence[Admin]) -> InlineKeyboardMarkup:
    """Har bir oddiy admin yonida o'chirish tugmasi."""
    b = InlineKeyboardBuilder()
    for a in admins:
        if a.role == "staff":
            continue
        label = a.full_name or str(a.telegram_id)
        b.button(text=f"❌ {label}", callback_data=f"rmadmin:{a.telegram_id}")
    b.adjust(1)
    return b.as_markup()


def broadcast_confirm_kb(lang: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=t("btn_bc_send", lang), callback_data="bc:send")
    b.button(text=t("btn_bc_cancel", lang), callback_data="bc:cancel")
    b.adjust(2)
    return b.as_markup()
