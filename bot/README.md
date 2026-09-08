# 🚕 Shaharlararo — Telegram taksi bot

Shaharlararo taksi buyurtma boti. Yo'lovchi bot orqali yo'nalish, sana, telefon va
ketish vaqtini yuboradi → buyurtma adminlarga boradi → admin haydovchi
biriktiradi → yo'lovchiga haydovchi ma'lumoti keladi.

To'lov manzilga yetib borgach, haydovchi bilan kelishilgan holda amalga oshiriladi
(botda online to'lov yo'q).

## ✨ Imkoniyatlar

- 🛰 **Futuristik `/start`** — "boot" animatsiyasi + aqlli tizim dizayni
- 🌐 **3 til**: O'zbekcha / Ruscha / Inglizcha (to'liq i18n)
- 🧭 **2 bosqichli yo'nalish**: Toshkentga / Toshkentdan → shahar
- 🗓 **Sana tanlash**: Bugun / Ertaga / Boshqa kun (KK.OO)
- 📞 Telefon (kontakt yoki qo'lda) + 🕐 vaqt (`SS:DD`)
- 🧾 **Tasdiqlash ekrani** + har bosqichda **⬅️ Orqaga**
- ✅ Admin buyurtmani tasdiqlab, **haydovchi ma'lumotini** yo'lovchiga yuboradi
- 👑 **Rollar**: bitta **staff** (bosh admin) + bir nechta **admin**
- ➕ Staff adminlarni Telegram ID orqali qo'shadi/o'chiradi
- 📢 Staff barcha foydalanuvchilarga **reklama** (rasm + matn) tarqatadi

## 🔒 Xavfsizlik va ishonchlilik

- 🛡 **HTML-escaping** — barcha foydalanuvchi matni ekranlanadi (injection'dan himoya)
- 🚦 **Anti-flood (throttling)** middleware — spamdan himoya
- 1️⃣ Bir foydalanuvchida bir vaqtda **bitta faol buyurtma** (o'zi bekor qila oladi)
- ⚛️ **Atomik** buyurtma tasdiqlash/rad etish (race condition yo'q)
- 📉 Reklamada faqat botni **bloklagan** userlar belgilanadi (vaqtinchalik xatolar emas)
- 🧯 **Global error-handler** + logging

## 📁 Struktura

```
bot/
├── bot.py                 # kirish nuqtasi
├── config.py              # .env sozlamalari
├── requirements.txt
├── .env.example
├── Dockerfile
├── docker-compose.yml     # bot + PostgreSQL + Redis
├── database/              # models, engine, crud (async SQLAlchemy 2)
├── handlers/              # user, admin, staff
├── keyboards/             # reply + inline
├── states/                # FSM holatlari
├── middlewares/           # db (sessiya+til) + throttling
├── utils/                 # format (escaping) + animation (boot)
└── locales/               # 3 tilli matnlar + shaharlar
```

## 🚀 O'rnatish (2 yo'l)

### A) Docker orqali (tavsiya etiladi) 🐳

`.env` faylini to'ldiring (`BOT_TOKEN`, `STAFF_ID`), so'ng:
```bash
cd bot
cp .env.example .env      # BOT_TOKEN va STAFF_ID ni yozing
docker compose up -d --build
```
Bu bot + PostgreSQL + Redis'ni birga ishga tushiradi. Loglar:
```bash
docker compose logs -f bot
```

### B) Qo'lda

**Talablar:** Python 3.10+, PostgreSQL 13+ (ixtiyoriy: Redis)
```bash
cd bot
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env       # BOT_TOKEN, STAFF_ID, DB_* to'ldiring
createdb shaharlararo
python bot.py
```
Jadvallar bot birinchi ishga tushganda avtomatik yaratiladi.

## ⚙️ .env sozlamalari

| O'zgaruvchi | Tavsif |
|-------------|--------|
| `BOT_TOKEN` | [@BotFather](https://t.me/BotFather) tokeni |
| `STAFF_ID` | Bosh admin Telegram ID ([@userinfobot](https://t.me/userinfobot)) |
| `DB_*` yoki `DATABASE_URL` | PostgreSQL ulanishi |
| `REDIS_URL` | *(ixtiyoriy)* FSM'ni Redis'da saqlash |
| `THROTTLE_RATE` | Anti-flood intervali (soniya, standart 0.5) |

> 💡 `REDIS_URL` berilmasa `MemoryStorage` ishlatiladi (bot qayta ishga tushsa
> yarim buyurtmalar yo'qoladi). Ishlab chiqarish uchun Redis tavsiya etiladi.

## 👤 Foydalanish

**Yo'lovchi:** `/start` → til → «🚕 Buyurtma berish» → yo'nalish → shahar →
sana → telefon → vaqt → **tasdiqlash** → «Mashina qidirilmoqda».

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

- Loyiha jadvallarga `departure_date` ustuni qo'shdi. Agar **eski** baza bo'lsa,
  jadvallarni qayta yarating (yoki migratsiya qo'shing). Yangi bazada avtomatik.
- `.env` fayli hech qachon git'ga qo'shilmaydi (`.gitignore` da).
