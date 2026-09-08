"""FSM holatlari (dialog bosqichlari)."""
from aiogram.fsm.state import State, StatesGroup


class OrderForm(StatesGroup):
    """Yo'lovchi buyurtma berish bosqichlari."""

    direction = State()  # Toshkentga / Toshkentdan
    city = State()       # shahar tanlash
    date = State()       # ketish sanasi
    phone = State()      # telefon raqam
    time = State()       # ketish vaqti
    confirm = State()    # yakuniy tasdiqlash


class DriverForm(StatesGroup):
    """Admin haydovchi ma'lumotini kiritish bosqichi."""

    info = State()


class AddAdminForm(StatesGroup):
    """Staff yangi admin qo'shish bosqichi."""

    telegram_id = State()


class BroadcastForm(StatesGroup):
    """Staff reklama (broadcast) yuborish bosqichlari."""

    content = State()   # reklama xabari
    confirm = State()   # tasdiqlash
