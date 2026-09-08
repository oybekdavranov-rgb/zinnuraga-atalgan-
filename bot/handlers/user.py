"""Yo'lovchi (foydalanuvchi) bilan ishlovchi handlerlar."""
import re
from datetime import date, timedelta

from aiogram import Bot, F, Router
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from database import crud
from keyboards import inline, reply
from locales.texts import t, values
from states.forms import OrderForm
from utils.animation import boot_sequence
from utils.format import active_order_text, admin_order_text, esc, order_summary_text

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
        await boot_sequence(message, None)
        await message.answer(t("choose_language"), reply_markup=inline.language_kb())
        return
    await boot_sequence(message, user.language)
    await message.answer(
        t("welcome", user.language, name=esc(tg.full_name)),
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
        t("welcome", lang, name=esc(tg.full_name)),
        reply_markup=reply.main_menu(lang),
    )
    await call.answer()


# ------------------------------ Menyu -------------------------------------

@router.message(StateFilter(None), F.text.in_(values("menu_language")))
async def menu_language(message: Message, lang: str):
    await message.answer(t("choose_language", lang), reply_markup=inline.language_kb())


@router.message(Command("help"))
@router.message(StateFilter(None), F.text.in_(values("menu_help")))
async def menu_help(message: Message, lang: str):
    await message.answer(t("help_text", lang))


@router.message(Command("cancel"))
async def cancel_cmd(message: Message, state: FSMContext, lang: str):
    await _cancel(message, state, lang)


async def _cancel(message: Message, state: FSMContext, lang: str):
    await state.clear()
    await message.answer(t("flow_cancelled", lang), reply_markup=reply.main_menu(lang))


# --------------------------- Buyurtma oqimi -------------------------------

@router.message(StateFilter(None), F.text.in_(values("menu_order")))
async def start_order(
    message: Message, state: FSMContext, session: AsyncSession, lang: str
):
    # Bir vaqtda faqat bitta faol buyurtma.
    active = await crud.get_active_order(session, message.from_user.id)
    if active:
        await message.answer(
            active_order_text(active, lang),
            reply_markup=inline.active_order_kb(lang, active.id),
        )
        return
    await state.set_state(OrderForm.direction)
    await message.answer(t("ask_direction", lang), reply_markup=inline.direction_kb(lang))


# --- Foydalanuvchi o'z faol buyurtmasini bekor qilishi ---

@router.callback_query(F.data.startswith("myorder:cancel:"))
async def cancel_my_order(call: CallbackQuery, session: AsyncSession, lang: str):
    order_id = int(call.data.split(":")[2])
    ok = await crud.cancel_own_order(session, order_id, call.from_user.id)
    if ok:
        try:
            await call.message.edit_text(t("my_order_cancelled", lang))
        except Exception:
            await call.message.answer(t("my_order_cancelled", lang))
    else:
        await call.answer(t("my_order_not_found", lang), show_alert=True)
    await call.answer()


@router.callback_query(F.data == "myorder:close")
async def close_my_order(call: CallbackQuery):
    try:
        await call.message.delete()
    except Exception:
        pass
    await call.answer()


# --- 1) Yo'nalish ---

@router.callback_query(OrderForm.direction, F.data.startswith("dir:"))
async def choose_direction(call: CallbackQuery, state: FSMContext, lang: str):
    await state.update_data(direction=call.data.split(":")[1])
    await state.set_state(OrderForm.city)
    await call.message.edit_text(t("ask_city", lang), reply_markup=inline.city_kb(lang))
    await call.answer()


# --- 2) Shahar ---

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
    await state.set_state(OrderForm.date)
    await call.message.edit_text(t("ask_date", lang), reply_markup=inline.date_kb(lang))
    await call.answer()


# --- 3) Sana ---

@router.callback_query(OrderForm.date, F.data == "back:city")
async def back_to_city(call: CallbackQuery, state: FSMContext, lang: str):
    await state.set_state(OrderForm.city)
    await call.message.edit_text(t("ask_city", lang), reply_markup=inline.city_kb(lang))
    await call.answer()


@router.callback_query(OrderForm.date, F.data.in_({"date:today", "date:tomorrow"}))
async def choose_date_quick(call: CallbackQuery, state: FSMContext, lang: str):
    day = date.today()
    if call.data == "date:tomorrow":
        day += timedelta(days=1)
    await _set_date_and_ask_phone(call.message, state, lang, day.strftime("%d.%m.%Y"))
    await call.answer()


@router.callback_query(OrderForm.date, F.data == "date:manual")
async def choose_date_manual(call: CallbackQuery, lang: str):
    await call.message.edit_text(t("ask_date_manual", lang))
    await call.answer()


@router.message(OrderForm.date, F.text)
async def date_manual_input(message: Message, state: FSMContext, lang: str):
    text = message.text.strip()
    if text in values("btn_cancel"):
        await _cancel(message, state, lang)
        return
    parsed = _parse_manual_date(text)
    if parsed is None:
        await message.answer(t("invalid_date", lang))
        return
    if parsed < date.today():
        await message.answer(t("date_past", lang))
        return
    await _set_date_and_ask_phone(message, state, lang, parsed.strftime("%d.%m.%Y"))


async def _set_date_and_ask_phone(
    message: Message, state: FSMContext, lang: str, date_str: str
):
    await state.update_data(date=date_str)
    await state.set_state(OrderForm.phone)
    await message.answer(t("ask_phone", lang), reply_markup=reply.phone_keyboard(lang))


def _parse_manual_date(text: str):
    """KK.OO yoki KK.OO.YYYY ni date obyektiga aylantiradi (aks holda None)."""
    cleaned = text.replace("/", ".").replace("-", ".").strip()
    parts = [p for p in cleaned.split(".") if p != ""]
    try:
        if len(parts) == 2:
            day, month = int(parts[0]), int(parts[1])
            year = date.today().year
            parsed = date(year, month, day)
            # Yilsiz kiritilib, sana o'tib ketgan bo'lsa — keyingi yil.
            if parsed < date.today():
                parsed = parsed.replace(year=year + 1)
            return parsed
        if len(parts) == 3:
            day, month, year = int(parts[0]), int(parts[1]), int(parts[2])
            if year < 100:
                year += 2000
            return date(year, month, day)
    except (ValueError, TypeError):
        return None
    return None


# --- 4) Telefon ---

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
    if text in values("btn_back"):
        await state.set_state(OrderForm.date)
        await message.answer(t("ask_date", lang), reply_markup=inline.date_kb(lang))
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
    await message.answer(t("ask_time", lang), reply_markup=reply.nav_keyboard(lang))


# --- 5) Vaqt ---

@router.message(OrderForm.time, F.text)
async def order_time(message: Message, state: FSMContext, lang: str):
    text = message.text.strip()
    if text in values("btn_cancel"):
        await _cancel(message, state, lang)
        return
    if text in values("btn_back"):
        await state.set_state(OrderForm.phone)
        await message.answer(t("ask_phone", lang), reply_markup=reply.phone_keyboard(lang))
        return
    if not TIME_RE.match(text):
        await message.answer(t("invalid_time", lang))
        return
    await state.update_data(time=text)
    await state.set_state(OrderForm.confirm)
    await _show_summary(message, state, lang)


async def _show_summary(message: Message, state: FSMContext, lang: str):
    from locales.texts import city_name

    data = await state.get_data()
    route = (
        f"{city_name(data['from_city'], lang)} → {city_name(data['to_city'], lang)}"
    )
    await message.answer(
        order_summary_text(route, data["date"], data["time"], data["phone"], lang),
        reply_markup=reply.confirm_keyboard(lang),
    )


# --- 6) Tasdiqlash ---

@router.message(OrderForm.confirm, F.text)
async def order_confirm(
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
    if text in values("btn_back"):
        await state.set_state(OrderForm.time)
        await message.answer(t("ask_time", lang), reply_markup=reply.nav_keyboard(lang))
        return
    if text not in values("btn_submit"):
        return  # boshqa matnlarni e'tiborsiz qoldiramiz

    data = await state.get_data()
    order = await crud.create_order(
        session,
        user_id=message.from_user.id,
        from_city=data["from_city"],
        to_city=data["to_city"],
        phone=data["phone"],
        departure_date=data["date"],
        departure_time=data["time"],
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
            continue
