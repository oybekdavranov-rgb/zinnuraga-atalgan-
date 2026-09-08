"""Staff (bosh admin) handlerlari — adminlarni boshqarish va reklama."""
import asyncio

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramForbiddenError, TelegramRetryAfter
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from database import crud
from keyboards import inline
from locales.texts import t
from states.forms import AddAdminForm, BroadcastForm
from utils.format import admins_list_text

router = Router()


# --------------------------- Adminlar ro'yxati ----------------------------

@router.callback_query(F.data == "panel:admins")
async def panel_admins(call: CallbackQuery, session: AsyncSession, lang: str):
    if not await crud.is_staff(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    admins = await crud.list_admins(session)
    await call.message.answer(
        admins_list_text(list(admins), lang),
        reply_markup=inline.admins_list_kb(lang, admins),
    )
    await call.answer()


@router.callback_query(F.data.startswith("rmadmin:"))
async def remove_admin_cb(call: CallbackQuery, session: AsyncSession, lang: str):
    if not await crud.is_staff(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    telegram_id = int(call.data.split(":")[1])
    ok = await crud.remove_admin(session, telegram_id)
    if not ok:
        await call.answer(t("cannot_remove_staff", lang), show_alert=True)
        return
    await call.answer(t("admin_removed", lang), show_alert=True)
    admins = await crud.list_admins(session)
    try:
        await call.message.edit_text(
            admins_list_text(list(admins), lang),
            reply_markup=inline.admins_list_kb(lang, admins),
        )
    except Exception:
        pass


# ----------------------------- Admin qo'shish -----------------------------

@router.callback_query(F.data == "panel:addadmin")
async def panel_add_admin(
    call: CallbackQuery, session: AsyncSession, state: FSMContext, lang: str
):
    if not await crud.is_staff(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    await state.set_state(AddAdminForm.telegram_id)
    await call.message.answer(t("ask_admin_id", lang))
    await call.answer()


@router.message(AddAdminForm.telegram_id, F.text)
async def add_admin_id(
    message: Message,
    session: AsyncSession,
    state: FSMContext,
    lang: str,
    bot: Bot,
):
    text = message.text.strip()
    if not text.lstrip("-").isdigit():
        await message.answer(t("invalid_admin_id", lang))
        return

    telegram_id = int(text)
    # Yangi admin allaqachon botdan foydalangan bo'lsa, ismini olamiz.
    existing_user = await crud.get_user(session, telegram_id)
    full_name = existing_user.full_name if existing_user else None

    ok = await crud.add_admin(session, telegram_id, message.from_user.id, full_name)
    await state.clear()
    if not ok:
        await message.answer(t("already_admin", lang))
        return

    await message.answer(t("admin_added", lang, id=telegram_id))
    # Yangi adminni xabardor qilamiz (imkoni bo'lsa).
    nlang = existing_user.language if (existing_user and existing_user.language) else "uz"
    try:
        await bot.send_message(telegram_id, t("new_admin_notify", nlang))
    except Exception:
        pass


# ------------------------------- Reklama ----------------------------------

@router.callback_query(F.data == "panel:broadcast")
async def panel_broadcast(
    call: CallbackQuery, session: AsyncSession, state: FSMContext, lang: str
):
    if not await crud.is_staff(session, call.from_user.id):
        await call.answer(t("no_permission", lang), show_alert=True)
        return
    await state.set_state(BroadcastForm.content)
    await call.message.answer(t("ask_broadcast", lang))
    await call.answer()


@router.message(BroadcastForm.content)
async def broadcast_content(message: Message, state: FSMContext, lang: str):
    # Xabarni aynan nusxalash uchun manzilini eslab qolamiz.
    await state.update_data(
        from_chat_id=message.chat.id, message_id=message.message_id
    )
    await state.set_state(BroadcastForm.confirm)
    await message.answer(
        t("broadcast_preview", lang), reply_markup=inline.broadcast_confirm_kb(lang)
    )


@router.callback_query(BroadcastForm.confirm, F.data == "bc:cancel")
async def broadcast_cancel(call: CallbackQuery, state: FSMContext, lang: str):
    await state.clear()
    await call.message.answer(t("broadcast_cancelled", lang))
    await call.answer()


@router.callback_query(BroadcastForm.confirm, F.data == "bc:send")
async def broadcast_send(
    call: CallbackQuery,
    session: AsyncSession,
    state: FSMContext,
    lang: str,
    bot: Bot,
):
    data = await state.get_data()
    await state.clear()
    await call.message.answer(t("broadcast_started", lang))
    await call.answer()

    users = await crud.get_all_users(session)
    sent, failed = 0, 0
    for user in users:
        try:
            await bot.copy_message(
                chat_id=user.telegram_id,
                from_chat_id=data["from_chat_id"],
                message_id=data["message_id"],
            )
            sent += 1
        except TelegramForbiddenError:
            # Faqat shu holatda user botni bloklagan/o'chirgan — belgilaymiz.
            failed += 1
            await crud.mark_blocked(session, user.telegram_id, True)
        except TelegramRetryAfter as e:
            # Flood limit — kutamiz va bir marta qayta urinamiz.
            await asyncio.sleep(e.retry_after)
            try:
                await bot.copy_message(
                    chat_id=user.telegram_id,
                    from_chat_id=data["from_chat_id"],
                    message_id=data["message_id"],
                )
                sent += 1
            except Exception:
                failed += 1
        except Exception:
            # Vaqtinchalik xato — userni bloklangan deb belgilamaymiz.
            failed += 1
        # Telegram flood limitidan saqlanish uchun kichik pauza.
        await asyncio.sleep(0.05)

    await bot.send_message(
        call.from_user.id, t("broadcast_done", lang, sent=sent, failed=failed)
    )
