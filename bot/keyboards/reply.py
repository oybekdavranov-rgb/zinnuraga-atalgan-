"""Reply (pastki) klaviaturalar."""
from aiogram.types import ReplyKeyboardMarkup, ReplyKeyboardRemove
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from locales.texts import t


def main_menu(lang: str) -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    b.button(text=t("menu_order", lang))
    b.button(text=t("menu_language", lang))
    b.button(text=t("menu_help", lang))
    b.adjust(1, 2)
    return b.as_markup(resize_keyboard=True)


def phone_keyboard(lang: str) -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    b.button(text=t("btn_send_phone", lang), request_contact=True)
    b.button(text=t("btn_back", lang))
    b.button(text=t("btn_cancel", lang))
    b.adjust(1, 2)
    return b.as_markup(resize_keyboard=True, one_time_keyboard=True)


def nav_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Orqaga / Bekor qilish — vaqt bosqichi uchun."""
    b = ReplyKeyboardBuilder()
    b.button(text=t("btn_back", lang))
    b.button(text=t("btn_cancel", lang))
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def confirm_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Tasdiqlash / Orqaga / Bekor qilish — yakuniy bosqich uchun."""
    b = ReplyKeyboardBuilder()
    b.button(text=t("btn_submit", lang))
    b.button(text=t("btn_back", lang))
    b.button(text=t("btn_cancel", lang))
    b.adjust(1, 2)
    return b.as_markup(resize_keyboard=True)


def remove() -> ReplyKeyboardRemove:
    return ReplyKeyboardRemove()
