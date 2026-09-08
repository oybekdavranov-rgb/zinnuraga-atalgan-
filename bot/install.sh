#!/usr/bin/env bash
#
# Shaharlararo bot — avtomatik o'rnatuvchi.
# Ubuntu VPS'da bot papkasi ichida ishga tushiring:
#     bash install.sh
#
set -euo pipefail

CYAN='\033[0;36m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; RED='\033[0;31m'; NC='\033[0m'
say()  { echo -e "${CYAN}▸ $*${NC}"; }
ok()   { echo -e "${GREEN}✅ $*${NC}"; }
warn() { echo -e "${YELLOW}⚠️  $*${NC}"; }
err()  { echo -e "${RED}❌ $*${NC}"; }

# sudo kerak bo'lsa aniqlaymiz
SUDO=""
if [ "$(id -u)" -ne 0 ]; then
  if command -v sudo >/dev/null 2>&1; then SUDO="sudo"; else
    err "root emassiz va sudo yo'q. root sifatida ishga tushiring."; exit 1
  fi
fi

echo -e "${CYAN}"
echo "🛰  SHAHARLARARO — o'rnatish"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo -e "${NC}"

# 1) docker-compose.yml shu papkada ekanini tekshiramiz
if [ ! -f docker-compose.yml ]; then
  err "docker-compose.yml topilmadi. Iltimos, skriptni 'bot' papkasi ichida ishga tushiring."
  exit 1
fi

# 2) Docker o'rnatilganmi?
if ! command -v docker >/dev/null 2>&1; then
  say "Docker topilmadi — o'rnatilmoqda..."
  curl -fsSL https://get.docker.com | $SUDO sh
  ok "Docker o'rnatildi"
else
  ok "Docker allaqachon mavjud"
fi

# 3) docker compose plagini bormi?
if ! docker compose version >/dev/null 2>&1; then
  err "'docker compose' topilmadi. Docker'ni yangilang yoki compose plaginini o'rnating."
  exit 1
fi

# 4) .env — bor bo'lsa saqlaymiz, yo'q bo'lsa so'raymiz
if [ -f .env ] && grep -q '^BOT_TOKEN=..*' .env && grep -q '^STAFF_ID=..*' .env; then
  ok ".env allaqachon to'ldirilgan (o'zgartirilmadi)"
else
  say "Sozlamalarni kiritamiz (faqat 2 ta qiymat):"
  echo

  # BOT_TOKEN — ekranga chiqmaydi
  while true; do
    read -rsp "  🔑 BOT_TOKEN (@BotFather): " BOT_TOKEN; echo
    if [ -n "${BOT_TOKEN// }" ]; then break; fi
    warn "Bo'sh bo'lishi mumkin emas."
  done

  # STAFF_ID — faqat raqam
  while true; do
    read -rp "  👑 STAFF_ID (@userinfobot bergan raqam): " STAFF_ID
    if [[ "$STAFF_ID" =~ ^[0-9]+$ ]]; then break; fi
    warn "STAFF_ID faqat raqam bo'lishi kerak."
  done

  umask 077
  cat > .env <<EOF
BOT_TOKEN=$BOT_TOKEN
STAFF_ID=$STAFF_ID
EOF
  ok ".env yaratildi (himoyalangan, git'ga tushmaydi)"
fi

# 5) Ishga tushirish
echo
say "Bot + PostgreSQL + Redis ishga tushirilmoqda (birinchi marta biroz vaqt oladi)..."
$SUDO docker compose up -d --build

echo
ok "Tayyor! Bot ishga tushdi. 🚀"
echo
echo -e "${CYAN}Endi Telegram'da botingizga /start bosing.${NC}"
echo
echo "Foydali buyruqlar:"
echo "  docker compose logs -f bot     # jonli loglar (chiqish: Ctrl+C)"
echo "  docker compose restart bot     # qayta ishga tushirish"
echo "  docker compose ps              # holat"
echo "  docker compose down            # to'xtatish"
