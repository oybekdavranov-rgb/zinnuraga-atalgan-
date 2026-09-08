"""Ma'lumotlar bazasi bilan ishlash funksiyalari (CRUD)."""
from collections.abc import Sequence

from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from database.models import Admin, Order, User


# ----------------------------- Users --------------------------------------

async def get_user(session: AsyncSession, telegram_id: int) -> User | None:
    res = await session.execute(select(User).where(User.telegram_id == telegram_id))
    return res.scalar_one_or_none()


async def get_or_create_user(
    session: AsyncSession,
    telegram_id: int,
    full_name: str | None = None,
    username: str | None = None,
) -> User:
    user = await get_user(session, telegram_id)
    if user is None:
        user = User(telegram_id=telegram_id, full_name=full_name, username=username)
        session.add(user)
        await session.commit()
        await session.refresh(user)
    else:
        # Ism/username o'zgargan bo'lsa yangilaymiz.
        changed = False
        if full_name and user.full_name != full_name:
            user.full_name = full_name
            changed = True
        if username != user.username:
            user.username = username
            changed = True
        if changed:
            await session.commit()
    return user


async def set_language(session: AsyncSession, telegram_id: int, lang: str) -> None:
    user = await get_user(session, telegram_id)
    if user:
        user.language = lang
        await session.commit()


async def set_phone(session: AsyncSession, telegram_id: int, phone: str) -> None:
    user = await get_user(session, telegram_id)
    if user:
        user.phone = phone
        await session.commit()


async def get_all_users(session: AsyncSession) -> Sequence[User]:
    res = await session.execute(select(User).where(User.is_blocked.is_(False)))
    return res.scalars().all()


async def mark_blocked(
    session: AsyncSession, telegram_id: int, blocked: bool = True
) -> None:
    user = await get_user(session, telegram_id)
    if user:
        user.is_blocked = blocked
        await session.commit()


# ----------------------------- Orders -------------------------------------

async def create_order(
    session: AsyncSession,
    user_id: int,
    from_city: str,
    to_city: str,
    phone: str,
    departure_date: str,
    departure_time: str,
) -> Order:
    order = Order(
        user_id=user_id,
        from_city=from_city,
        to_city=to_city,
        phone=phone,
        departure_date=departure_date,
        departure_time=departure_time,
    )
    session.add(order)
    await session.commit()
    await session.refresh(order)
    return order


async def get_order(session: AsyncSession, order_id: int) -> Order | None:
    res = await session.execute(select(Order).where(Order.id == order_id))
    return res.scalar_one_or_none()


async def get_active_order(session: AsyncSession, user_id: int) -> Order | None:
    """Foydalanuvchining tugallanmagan (qidirilayotgan) buyurtmasi."""
    res = await session.execute(
        select(Order)
        .where(Order.user_id == user_id, Order.status == "searching")
        .order_by(Order.id.desc())
    )
    return res.scalars().first()


async def assign_driver(
    session: AsyncSession,
    order_id: int,
    admin_id: int,
    name: str,
    car: str,
    phone: str,
) -> Order | None:
    """Haydovchini atomik biriktiradi. Buyurtma allaqachon olingan bo'lsa None."""
    stmt = (
        update(Order)
        .where(Order.id == order_id, Order.status == "searching")
        .values(
            status="confirmed",
            admin_id=admin_id,
            driver_name=name,
            driver_car=car,
            driver_phone=phone,
        )
    )
    res = await session.execute(stmt)
    await session.commit()
    if res.rowcount and res.rowcount > 0:
        return await get_order(session, order_id)
    return None


async def cancel_order(
    session: AsyncSession, order_id: int, admin_id: int
) -> bool:
    """Admin buyurtmani atomik rad etadi. Muvaffaqiyat bo'lsa True."""
    stmt = (
        update(Order)
        .where(Order.id == order_id, Order.status == "searching")
        .values(status="cancelled", admin_id=admin_id)
    )
    res = await session.execute(stmt)
    await session.commit()
    return bool(res.rowcount and res.rowcount > 0)


async def cancel_own_order(
    session: AsyncSession, order_id: int, user_id: int
) -> bool:
    """Foydalanuvchi o'z buyurtmasini bekor qiladi (atomik)."""
    stmt = (
        update(Order)
        .where(
            Order.id == order_id,
            Order.user_id == user_id,
            Order.status == "searching",
        )
        .values(status="cancelled")
    )
    res = await session.execute(stmt)
    await session.commit()
    return bool(res.rowcount and res.rowcount > 0)


# ----------------------------- Admins -------------------------------------

async def get_admin(session: AsyncSession, telegram_id: int) -> Admin | None:
    res = await session.execute(select(Admin).where(Admin.telegram_id == telegram_id))
    return res.scalar_one_or_none()


async def is_admin(session: AsyncSession, telegram_id: int) -> bool:
    return await get_admin(session, telegram_id) is not None


async def is_staff(session: AsyncSession, telegram_id: int) -> bool:
    admin = await get_admin(session, telegram_id)
    return admin is not None and admin.role == "staff"


async def ensure_staff(session: AsyncSession, staff_id: int) -> None:
    """Bosh adminni (staff) bazada mavjudligini kafolatlaydi."""
    admin = await get_admin(session, staff_id)
    if admin is None:
        session.add(Admin(telegram_id=staff_id, role="staff"))
        await session.commit()
    elif admin.role != "staff":
        admin.role = "staff"
        await session.commit()


async def add_admin(
    session: AsyncSession,
    telegram_id: int,
    added_by: int,
    full_name: str | None = None,
) -> bool:
    """Yangi admin qo'shadi. Allaqachon mavjud bo'lsa False qaytaradi."""
    if await get_admin(session, telegram_id) is not None:
        return False
    session.add(
        Admin(
            telegram_id=telegram_id,
            role="admin",
            added_by=added_by,
            full_name=full_name,
        )
    )
    await session.commit()
    return True


async def remove_admin(session: AsyncSession, telegram_id: int) -> bool:
    """Adminni o'chiradi. Staff yoki topilmasa False qaytaradi."""
    admin = await get_admin(session, telegram_id)
    if admin is None or admin.role == "staff":
        return False
    await session.delete(admin)
    await session.commit()
    return True


async def list_admins(session: AsyncSession) -> Sequence[Admin]:
    res = await session.execute(
        select(Admin).order_by(Admin.role.desc(), Admin.created_at)
    )
    return res.scalars().all()


async def get_admin_ids(session: AsyncSession) -> list[int]:
    res = await session.execute(select(Admin.telegram_id))
    return [row[0] for row in res.all()]


# ----------------------------- Stats --------------------------------------

async def get_stats(session: AsyncSession) -> dict[str, int]:
    async def count(stmt) -> int:
        return await session.scalar(stmt) or 0

    return {
        "users": await count(select(func.count()).select_from(User)),
        "orders": await count(select(func.count()).select_from(Order)),
        "searching": await count(
            select(func.count()).select_from(Order).where(Order.status == "searching")
        ),
        "confirmed": await count(
            select(func.count()).select_from(Order).where(Order.status == "confirmed")
        ),
        "cancelled": await count(
            select(func.count()).select_from(Order).where(Order.status == "cancelled")
        ),
        "admins": await count(select(func.count()).select_from(Admin)),
    }
