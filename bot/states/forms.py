"""FSM holatlari (dialog bosqichlari)."""
from aiogram.fsm.state import State, StatesGroup


class OrderForm(StatesGroup):
    """Yo'lovchi buyurtma berish bosqichlari."""

    direction = State()  # Toshkentga / Toshkentdan
    city = State()       # shahar tanlash
    phone = State()      # telefon raqam
    time = State()       # ketish vaqti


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
