"""Yo'lovchi (foydalanuvchi) bilan ishlovchi handlerlar."""
import re

from aiogram import Bot, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from database import crud
from keyboards import inline, reply
from locales.texts import t, values
from states.forms import OrderForm
from utils.format import admin_order_text

router = Router()

TIME_RE = re.compile(r"^([01]?\d|2[0-3]):([0-5]\d)$")
PHONE_RE = re.compile(r"^\+?\d{7,15}$")


# ------------------------- /start va til tanlash --------------------------

@router.message(CommandStart())
async def cmd_start(message: Message, session: AsyncSession, state: FSMContext):
    await state.clear()
    tg = message.from_user
    user = await crud.get_or_create_user(session, tg.id, tg.full_name, tg.username)
    if not user.language:
        await message.answer(t("choose_language"), reply_markup=inline.language_kb())
        return
    await message.answer(
        t("welcome", user.language, name=tg.full_name),
        reply_markup=reply.main_menu(user.language),
    )


@router.callback_query(F.data.startswith("lang:"))
async def set_language(call: CallbackQuery, session: AsyncSession):
    lang = call.data.split(":")[1]
    tg = call.from_user
    await crud.get_or_create_user(session, tg.id, tg.full_name, tg.username)
    await crud.set_language(session, tg.id, lang)
    try:
        await call.message.edit_reply_markup(reply_markup=None)
    except Exception:
        pass
    await call.message.answer(t("language_set", lang))
    await call.message.answer(
        t("welcome", lang, name=tg.full_name),
        reply_markup=reply.main_menu(lang),
    )
    await call.answer()


# ------------------------------ Menyu -------------------------------------

@router.message(F.text.in_(values("menu_language")))
async def menu_language(message: Message, lang: str):
    await message.answer(t("choose_language", lang), reply_markup=inline.language_kb())


@router.message(F.text.in_(values("menu_help")))
async def menu_help(message: Message, lang: str):
    await message.answer(t("help_text", lang))


@router.message(Command("cancel"))
async def cancel_cmd(message: Message, state: FSMContext, lang: str):
    await _cancel(message, state, lang)


async def _cancel(message: Message, state: FSMContext, lang: str):
    await state.clear()
    await message.answer(t("flow_cancelled", lang), reply_markup=reply.main_menu(lang))


# --------------------------- Buyurtma oqimi -------------------------------

@router.message(F.text.in_(values("menu_order")))
async def start_order(message: Message, state: FSMContext, lang: str):
    await state.set_state(OrderForm.direction)
    await message.answer(t("ask_direction", lang), reply_markup=inline.direction_kb(lang))


@router.callback_query(OrderForm.direction, F.data.startswith("dir:"))
async def choose_direction(call: CallbackQuery, state: FSMContext, lang: str):
    direction = call.data.split(":")[1]  # 'to' | 'from'
    await state.update_data(direction=direction)
    await state.set_state(OrderForm.city)
    await call.message.edit_text(t("ask_city", lang), reply_markup=inline.city_kb(lang))
    await call.answer()


@router.callback_query(OrderForm.city, F.data == "back:direction")
async def back_to_direction(call: CallbackQuery, state: FSMContext, lang: str):
    await state.set_state(OrderForm.direction)
    await call.message.edit_text(
        t("ask_direction", lang), reply_markup=inline.direction_kb(lang)
    )
    await call.answer()


@router.callback_query(OrderForm.city, F.data.startswith("city:"))
async def choose_city(call: CallbackQuery, state: FSMContext, lang: str):
    code = call.data.split(":")[1]
    data = await state.get_data()
    if data.get("direction") == "to":
        from_city, to_city = code, "toshkent"
    else:
        from_city, to_city = "toshkent", code
    await state.update_data(from_city=from_city, to_city=to_city)
    await state.set_state(OrderForm.phone)
    try:
        await call.message.delete()
    except Exception:
        pass
    await call.message.answer(t("ask_phone", lang), reply_markup=reply.phone_keyboard(lang))
    await call.answer()


@router.message(OrderForm.phone, F.contact)
async def phone_via_contact(
    message: Message, state: FSMContext, session: AsyncSession, lang: str
):
    await _save_phone(message, state, session, lang, message.contact.phone_number)


@router.message(OrderForm.phone, F.text)
async def phone_via_text(
    message: Message, state: FSMContext, session: AsyncSession, lang: str
):
    text = message.text.strip()
    if text in values("btn_cancel"):
        await _cancel(message, state, lang)
        return
    phone = re.sub(r"[ \-()]", "", text)
    if not PHONE_RE.match(phone):
        await message.answer(t("invalid_phone", lang))
        return
    await _save_phone(message, state, session, lang, phone)


async def _save_phone(
    message: Message, state: FSMContext, session: AsyncSession, lang: str, phone: str
):
    await crud.set_phone(session, message.from_user.id, phone)
    await state.update_data(phone=phone)
    await state.set_state(OrderForm.time)
    await message.answer(t("ask_time", lang), reply_markup=reply.remove())


@router.message(OrderForm.time, F.text)
async def order_time(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    lang: str,
    bot: Bot,
):
    text = message.text.strip()
    if text in values("btn_cancel"):
        await _cancel(message, state, lang)
        return
    if not TIME_RE.match(text):
        await message.answer(t("invalid_time", lang))
        return

    data = await state.get_data()
    order = await crud.create_order(
        session,
        user_id=message.from_user.id,
        from_city=data["from_city"],
        to_city=data["to_city"],
        phone=data["phone"],
        departure_time=text,
    )
    await state.clear()
    await message.answer(t("searching", lang), reply_markup=reply.main_menu(lang))
    await _notify_admins(bot, session, order, message)


async def _notify_admins(bot: Bot, session: AsyncSession, order, message: Message):
    """Buyurtmani barcha adminlarga yuboradi (har biri o'z tilida)."""
    admin_ids = await crud.get_admin_ids(session)
    for admin_id in admin_ids:
        admin_user = await crud.get_user(session, admin_id)
        alang = admin_user.language if (admin_user and admin_user.language) else "uz"
        try:
            await bot.send_message(
                admin_id,
                admin_order_text(order, message.from_user, alang),
                reply_markup=inline.order_actions_kb(alang, order.id),
            )
        except Exception:
            # Admin botni bloklagan yoki hali /start bosmagan bo'lishi mumkin.
            continue
