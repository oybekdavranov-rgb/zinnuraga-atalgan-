# 🚀 VPS'ga deploy qilish (24/7 ishlashi uchun)

Bu qo'llanma botni **Ubuntu VPS**da Docker orqali doimiy ishga tushirishni ko'rsatadi.
Docker allaqachon sozlangan (`Dockerfile` + `docker-compose.yml`), shuning uchun bot,
PostgreSQL va Redis birga, bitta buyruq bilan ishga tushadi.

---

## 0. Kerakli narsalar

1. **VPS** — Ubuntu 22.04 yoki 24.04 (masalan: Hetzner, Contabo, DigitalOcean, Vultr —
   eng arzon tarif ($4–6/oy) yetarli).
2. **Bot tokeni** — [@BotFather](https://t.me/BotFather) → `/newbot` → token oling.
3. **STAFF_ID** — [@userinfobot](https://t.me/userinfobot) ga yozing → o'z Telegram
   ID raqamingizni beradi (bu bosh admin bo'ladi).

---

## 1. Serverga ulanish

Kompyuteringiz terminalidan (Windows'da: PowerShell yoki PuTTY):
```bash
ssh root@SERVER_IP
```

## 2. Docker o'rnatish (bir marta)

```bash
curl -fsSL https://get.docker.com | sh
```
Tekshirish:
```bash
docker --version && docker compose version
```

## 3. Kodni serverga olib kelish

**A variant — ZIP orqali (eng oson):**
Kompyuteringizdagi `shaharlararo-bot.zip` ni serverga yuklang (o'z kompyuteringiz
terminalidan):
```bash
scp shaharlararo-bot.zip root@SERVER_IP:/root/
```
So'ng serverda:
```bash
apt install -y unzip
unzip shaharlararo-bot.zip     # 'bot/' papkasi chiqadi
cd bot
```

**B variant — Git orqali** (repozitoriy shaxsiy, shuning uchun GitHub login/token
so'raladi):
```bash
git clone -b claude/telegram-bot-project-tb6w5l https://github.com/oybekdavranov-rgb/zinnuraga-atalgan-.git
cd zinnuraga-atalgan-/bot
```

## 4. Sozlamalar (.env)

`.env` faylini yarating:
```bash
cp .env.example .env
nano .env
```
Faqat shu ikki qatorni to'ldiring (qolganini Docker o'zi bog'laydi):
```
BOT_TOKEN=BotFather_bergan_token
STAFF_ID=sizning_telegram_id
```
Saqlash: `Ctrl+O` → `Enter` → `Ctrl+X`.

> 🔐 `.env` maxfiy — hech kimga bermang, git'ga tushmaydi.

## 5. Ishga tushirish 🚀

```bash
docker compose up -d --build
```
Bu bot + PostgreSQL + Redis'ni birga ishga tushiradi. Tamom!

Endi Telegram'da botingizga `/start` bosing — futuristik boot animatsiyasi
va menyu chiqishi kerak. ✅

---

## 📋 Boshqaruv buyruqlari

```bash
docker compose logs -f bot      # jonli loglarni ko'rish (chiqish: Ctrl+C)
docker compose restart bot      # botni qayta ishga tushirish
docker compose down             # to'xtatish
docker compose up -d            # qayta yoqish
docker compose ps               # holatni ko'rish
```

Server o'chib-yonsa ham bot avtomatik qayta ishga tushadi
(`restart: unless-stopped`). Docker'ni tizim yuklanishida yoqish:
```bash
systemctl enable docker
```

## 🔄 Kodni yangilash

Yangi versiya chiqsa:
```bash
# ZIP variant: yangi zip'ni yuklab, ustiga unzip qiling, so'ng:
cd bot
docker compose up -d --build
```

## 🩺 Muammolarni hal qilish

| Muammo | Yechim |
|--------|--------|
| Bot javob bermayapti | `docker compose logs -f bot` — xatoni ko'ring |
| `Unauthorized` xatosi | `.env` dagi `BOT_TOKEN` noto'g'ri — qayta tekshiring |
| Panel ochilmayapti | `.env` dagi `STAFF_ID` sizning ID emas — to'g'rilang |
| Baza xatosi | `docker compose down && docker compose up -d --build` |

## 💾 Ma'lumotlar

PostgreSQL ma'lumotlari `pgdata` Docker volume'da saqlanadi — bot yangilansa ham
buyurtmalar/foydalanuvchilar yo'qolmaydi. To'liq tozalash (ehtiyot bo'ling!):
```bash
docker compose down -v
```
