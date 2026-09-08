# 🚕 Shaharlararo — Telegram taksi bot

Shaharlararo taksi buyurtma boti. Yo'lovchi bot orqali yo'nalish, telefon va
ketish vaqtini yuboradi → buyurtma adminlarga boradi → admin haydovchi
biriktiradi → yo'lovchiga haydovchi ma'lumoti keladi.

To'lov manzilga yetib borgach, haydovchi bilan kelishilgan holda amalga oshiriladi
(botda online to'lov yo'q).

## ✨ Imkoniyatlar

- 🌐 **3 til**: O'zbekcha / Ruscha / Inglizcha
- 🧭 **2 bosqichli yo'nalish tanlash**: Toshkentga / Toshkentdan → shahar
- 📞 Telefon raqamni tugma yoki qo'lda kiritish
- 🕐 Ketish vaqtini kiritish (`SS:DD`, masalan `16:21`)
- ✅ Admin buyurtmani tasdiqlab, **haydovchi ma'lumotini** (ism, mashina, tel)
  yo'lovchiga yuboradi
- 👑 **Rollar**: bitta **staff** (bosh admin) + bir nechta **admin**
- ➕ Staff adminlarni Telegram ID orqali qo'shadi/o'chiradi
- 📢 Staff barcha foydalanuvchilarga **reklama** (rasm + matn) tarqatadi

## 📁 Struktura

```
bot/
├── bot.py              # kirish nuqtasi
├── config.py           # .env sozlamalari
├── requirements.txt
├── .env.example
├── database/           # models, engine, crud
├── handlers/           # user, admin, staff
├── keyboards/          # reply + inline tugmalar
├── states/             # FSM holatlari
├── middlewares/        # DB sessiya + til
├── utils/              # matn formatlash
└── locales/            # 3 tilli matnlar + shaharlar
```

## 🚀 O'rnatish

### 1. Talablar
- Python 3.10+
- PostgreSQL 13+

### 2. Loyihani tayyorlash
```bash
cd bot
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Sozlamalar
```bash
cp .env.example .env
```
`.env` faylini to'ldiring:
- `BOT_TOKEN` — [@BotFather](https://t.me/BotFather) dan olingan token
- `STAFF_ID` — bosh adminning Telegram ID'si ([@userinfobot](https://t.me/userinfobot))
- `DB_*` — PostgreSQL ulanish ma'lumotlari

### 4. Bazani yaratish
```bash
createdb shaharlararo
```
Jadvallar bot birinchi ishga tushganda avtomatik yaratiladi.

### 5. Ishga tushirish
```bash
python bot.py
```

## 👤 Foydalanish

**Yo'lovchi:** `/start` → tilni tanlaydi → «🚕 Buyurtma berish» → yo'nalish →
shahar → telefon → vaqt → «Mashina qidirilmoqda».

**Admin:** buyurtma xabarini oladi → «✅ Tasdiqlash» → haydovchi ma'lumotini
kiritadi (3 qator: ism, mashina raqami, telefon) → yo'lovchiga yuboriladi.
`/panel` — statistika.

**Staff (bosh admin):** `/panel` → statistika, adminlar ro'yxati, admin qo'shish,
reklama yuborish.

## 🌍 Yangi shahar qo'shish

`locales/texts.py` faylida:
1. `CITIES` ga shahar nomini 3 tilda qo'shing
2. `TERMINAL_CITIES` ro'yxatiga kodini qo'shing

Boshqa hech qanday joyni o'zgartirish shart emas.

## 📝 Eslatma

- FSM storage hozircha `MemoryStorage` (deploy oson). Ishlab chiqarish (production)
  uchun `RedisStorage`'ga o'tish tavsiya etiladi.
- `.env` fayli hech qachon git'ga qo'shilmaydi (`.gitignore` da).
