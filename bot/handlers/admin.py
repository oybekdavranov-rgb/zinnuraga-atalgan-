"""Admin handlerlari — buyurtmani tasdiqlash/rad etish, haydovchi biriktirish."""
from aiogram import Bot, F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from database import crud
from keyboards import inline
from locales.texts import t
from states.forms import DriverForm
from utils.format import user_confirmed_text

router = Router()


# ------------------------------- Panel ------------------------------------

@router.message(Command("panel"))
async def open_panel(message: Message, session: AsyncSession, lang: str):
    if not await crud.is_admin(session, message.from_user.id):
        return  # oddiy foydalanuvchilar uchun jim
    if await crud.is_staff(session, message.from_user.id):
        markup = inline.staff_panel_kb(lang)
    else:
        markup = inline.admin_panel_kb(lang)
    await message.answer(t("panel_title", lang), reply_markup=markup)


@router.callback_query(F.data == "panel:stats")
async def panel_stats(call: CallbackQuery, session: AsyncSession, lang: str):
    if not await crud.is_admin(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    stats = await crud.get_stats(session)
    await call.message.answer(t("stats_text", lang, **stats))
    await call.answer()


# ------------------------ Buyurtmani tasdiqlash ---------------------------

@router.callback_query(F.data.startswith("order:confirm:"))
async def confirm_order(
    call: CallbackQuery, session: AsyncSession, state: FSMContext, lang: str
):
    if not await crud.is_admin(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    order_id = int(call.data.split(":")[2])
    order = await crud.get_order(session, order_id)
    if not order or order.status != "searching":
        await call.answer(t("order_taken", lang), show_alert=True)
        return

    await state.set_state(DriverForm.info)
    await state.update_data(
        order_id=order_id,
        panel_chat_id=call.message.chat.id,
        panel_message_id=call.message.message_id,
    )
    await call.message.answer(t("ask_driver_info", lang))
    await call.answer()


@router.message(DriverForm.info, F.text)
async def driver_info(
    message: Message,
    session: AsyncSession,
    state: FSMContext,
    lang: str,
    bot: Bot,
):
    lines = [ln.strip() for ln in message.text.strip().splitlines() if ln.strip()]
    if len(lines) < 3:
        await message.answer(t("invalid_driver_info", lang))
        return

    name, car, phone = lines[0], lines[1], lines[2]
    data = await state.get_data()
    order_id = data.get("order_id")

    # Atomik biriktirish — boshqa admin oldin olgan bo'lsa None qaytadi.
    order = await crud.assign_driver(
        session, order_id, message.from_user.id, name, car, phone
    )
    await state.clear()
    if order is None:
        await message.answer(t("order_taken", lang))
        return

    # Yo'lovchini o'z tilida xabardor qilamiz.
    passenger = await crud.get_user(session, order.user_id)
    plang = passenger.language if (passenger and passenger.language) else "uz"
    try:
        await bot.send_message(order.user_id, user_confirmed_text(order, plang))
    except Exception:
        pass

    # Buyurtma xabaridagi tugmalarni olib tashlaymiz.
    try:
        await bot.edit_message_reply_markup(
            chat_id=data.get("panel_chat_id"),
            message_id=data.get("panel_message_id"),
            reply_markup=None,
        )
    except Exception:
        pass

    await message.answer(t("driver_saved", lang, id=order.id))


@router.message(DriverForm.info)
async def driver_info_invalid(message: Message, lang: str):
    await message.answer(t("invalid_driver_info", lang))


# ------------------------- Buyurtmani rad etish ---------------------------

@router.callback_query(F.data.startswith("order:cancel:"))
async def reject_order(call: CallbackQuery, session: AsyncSession, lang: str, bot: Bot):
    if not await crud.is_admin(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    order_id = int(call.data.split(":")[2])
    order = await crud.get_order(session, order_id)
    if not order or order.status != "searching":
        await call.answer(t("order_taken", lang), show_alert=True)
        return

    # Atomik rad etish.
    ok = await crud.cancel_order(session, order_id, call.from_user.id)
    if not ok:
        await call.answer(t("order_taken", lang), show_alert=True)
        return

    passenger = await crud.get_user(session, order.user_id)
    plang = passenger.language if (passenger and passenger.language) else "uz"
    try:
        await bot.send_message(order.user_id, t("order_cancelled_user", plang))
    except Exception:
        pass

    try:
        await call.message.edit_reply_markup(reply_markup=None)
    except Exception:
        pass
    await call.answer(t("order_rejected_admin", lang), show_alert=True)
