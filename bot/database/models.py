"""Ma'lumotlar bazasi modellari (SQLAlchemy 2.0)."""
from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, Integer, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    """Botga /start bosgan har bir foydalanuvchi."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True)
    full_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    username: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(32), nullable=True)
    # Tanlangan til: 'uz' | 'ru' | 'en'. None — hali tanlanmagan.
    language: Mapped[str | None] = mapped_column(String(4), nullable=True, default=None)
    is_blocked: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class Admin(Base):
    """Adminlar va bosh admin (staff)."""

    __tablename__ = "admins"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True)
    full_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    # 'staff' — bosh admin (bitta), 'admin' — oddiy admin.
    role: Mapped[str] = mapped_column(String(16), default="admin")
    added_by: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class Order(Base):
    """Taksi buyurtmasi."""

    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    # Buyurtma bergan foydalanuvchining Telegram ID'si.
    user_id: Mapped[int] = mapped_column(BigInteger, index=True)
    from_city: Mapped[str] = mapped_column(String(64))
    to_city: Mapped[str] = mapped_column(String(64))
    phone: Mapped[str] = mapped_column(String(32))
    # Ketish sanasi (DD.MM.YYYY) va vaqti (SS:DD).
    departure_date: Mapped[str] = mapped_column(String(16), default="")
    departure_time: Mapped[str] = mapped_column(String(16))
    # searching | confirmed | cancelled
    status: Mapped[str] = mapped_column(String(16), default="searching", index=True)
    # Haydovchi ma'lumotlari (admin tasdiqlaganda to'ldiriladi).
    driver_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    driver_car: Mapped[str | None] = mapped_column(String(64), nullable=True)
    driver_phone: Mapped[str | None] = mapped_column(String(32), nullable=True)
    # Buyurtmani ko'rgan adminning Telegram ID'si.
    admin_id: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
