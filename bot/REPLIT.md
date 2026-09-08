# 🟢 Replit'da ishga tushirish

Bot Replit'da **SQLite** bilan ishlaydi — hech qanday tashqi baza sozlash shart emas.

## Qadamlar

### 1. Replit'ga yuklash
- [replit.com](https://replit.com) ga kiring → **Create Repl** → **Python** (yoki
  "Import from ZIP" bo'lsa, zip'ni yuklang).
- Agar Python repl yaratgan bo'lsangiz: bu zip ichidagi **barcha fayllarni**
  (bot.py, requirements.txt, .replit, replit.nix, ...) repl ichiga tashlang.

> ⚠️ Fayllar repl'ning **ildizida** bo'lsin (bot.py eng yuqorida). Zip ichidagi
> fayllar allaqachon shunday joylashgan.

### 2. Secrets (maxfiy kalitlar) qo'shish
Chap paneldagi 🔒 **Secrets** (yoki **Tools → Secrets**) bo'limiga kiring va
qo'shing:

| Key | Value |
|-----|-------|
| `BOT_TOKEN` | @BotFather bergan token |
| `STAFF_ID` | @userinfobot bergan Telegram ID raqamingiz |

> `DATABASE_URL` allaqachon `.replit` faylida SQLite'ga sozlangan — qo'shish shart
> emas. (Xohlasangiz Secret sifatida ham qo'shsangiz bo'ladi.)

### 3. Run 🚀
Yuqoridagi **Run** tugmasini bosing. Birinchi marta kutubxonalar o'rnatiladi
(biroz vaqt oladi), so'ng bot ishga tushadi.

Konsolda `Bot ishga tushdi: @...` chiqsa — tayyor! Telegram'da botingizga
**`/start`** bosing. 🛰

---

## ⚠️ Muhim: "Always On" (doimiy ishlash)

Replit bepul rejada repl bir muddat ishlatilmasa **uxlab qoladi** va bot to'xtaydi.
Doimiy (24/7) ishlashi uchun:
- Replit'ning **Reserved VM** / **Always On** funksiyasi (pullik), yoki
- Repl'ni tashqi "ping" xizmati bilan uyg'oq tutish.

> 💡 Agar 24/7 muhim bo'lsa, arzon VPS (Docker bilan) ancha barqarorroq —
> `DEPLOY.md` ga qarang.

## 🩺 Muammolar

| Muammo | Yechim |
|--------|--------|
| `Field required: bot_token` | Secrets'ga `BOT_TOKEN` qo'shilmagan |
| `Field required: staff_id` | Secrets'ga `STAFF_ID` qo'shilmagan |
| Run ishlamasa | Shell'da qo'lda: `pip install -r requirements.txt && python bot.py` |
| Kutubxona xatosi | Shell: `pip install -r requirements.txt` |
