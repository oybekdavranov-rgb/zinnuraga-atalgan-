"""Ko'p tilli matnlar (uz / ru / en) va shahar nomlari."""

# Terminal shaharlar (Toshkentdan tashqari). Kelajakda shu yerga qo'shsangiz kifoya.
TERMINAL_CITIES = ["bogdod", "buvayda", "uchkoprik", "yangibozor"]

# Shahar nomlari — har bir tilda.
CITIES = {
    "toshkent": {"uz": "Toshkent", "ru": "Ташкент", "en": "Tashkent"},
    "bogdod": {"uz": "Bog'dod", "ru": "Багдад", "en": "Bogdod"},
    "buvayda": {"uz": "Buvayda", "ru": "Бувайда", "en": "Buvayda"},
    "uchkoprik": {"uz": "Uch ko'prik", "ru": "Уч-Куприк", "en": "Uch-koprik"},
    "yangibozor": {"uz": "Yangi bozor", "ru": "Янги базар", "en": "Yangi bozor"},
}

DEFAULT_LANG = "uz"
LANGUAGES = ("uz", "ru", "en")


TEXTS: dict[str, dict[str, str]] = {
    "uz": {
        # --- Boot / futuristik ---
        "boot_connecting": "Tizimga ulanmoqda...",
        "boot_syncing": "Yo'nalishlar yuklanmoqda...",
        "boot_ready": "✅ Tizim tayyor",
        "choose_language": "🌐 Tilni tanlang / Выберите язык / Choose your language:",
        "language_set": "✅ Til o'rnatildi.",
        "welcome": (
            "🛰 <b>SHAHARLARARO</b>\n"
            "<i>— kelajak yo'llari —</i>\n"
            "━━━━━━━━━━━━━━━\n"
            "Assalomu alaykum, {name}! 👋\n\n"
            "Siz <b>aqlli taksi tizimi</b>ga ulandingiz.\n"
            "Bir necha soniyada yo'nalish tanlab, mashina buyurtma qiling. 🚀\n\n"
            "Quyidagi menyudan boshlang 👇"
        ),
        "menu_order": "🚕 Buyurtma berish",
        "menu_language": "🌐 Til",
        "menu_help": "ℹ️ Yordam",
        "help_text": (
            "🚕 <b>Shaharlararo</b> — shaharlararo taksi buyurtma boti.\n\n"
            "1️⃣ «🚕 Buyurtma berish» tugmasini bosing\n"
            "2️⃣ Yo'nalish va shaharni tanlang\n"
            "3️⃣ Ketish sanasini tanlang\n"
            "4️⃣ Telefon raqamingizni yuboring\n"
            "5️⃣ Ketish vaqtini yozing va tasdiqlang\n\n"
            "So'ng operator siz uchun mashina topadi va haydovchi ma'lumotini yuboradi.\n\n"
            "💵 To'lov manzilga yetib borgach, haydovchi bilan kelishilgan holda amalga oshiriladi."
        ),
        "ask_direction": "📍 Qayerga yo'l olmoqchisiz?",
        "btn_to_tashkent": "🏙 Toshkentga",
        "btn_from_tashkent": "🚗 Toshkentdan",
        "ask_city": "🏘 Shaharni tanlang:",
        "ask_date": "🗓 Ketish sanasini tanlang:",
        "btn_today": "📅 Bugun",
        "btn_tomorrow": "📅 Ertaga",
        "btn_date_manual": "🗓 Boshqa kun",
        "ask_date_manual": "🗓 Sanani <b>KK.OO</b> ko'rinishida yozing (masalan 25.09):",
        "invalid_date": "❌ Sana noto'g'ri. Iltimos, <b>KK.OO</b> ko'rinishida yozing (masalan 25.09).",
        "date_past": "❌ O'tib ketgan sanani tanlab bo'lmaydi. Bugun yoki keyingi kunni tanlang.",
        "btn_back": "⬅️ Orqaga",
        "btn_cancel": "❌ Bekor qilish",
        "ask_phone": (
            "📞 Telefon raqamingizni yuboring.\n"
            "Pastdagi tugmani bosing yoki qo'lda yozing (masalan +998901234567):"
        ),
        "btn_send_phone": "📱 Raqamni yuborish",
        "invalid_phone": (
            "❌ Telefon raqam noto'g'ri. Iltimos, qaytadan yuboring "
            "(masalan +998901234567)."
        ),
        "ask_time": "🕐 Ketish vaqtini yozing (masalan <b>16:21</b>):",
        "invalid_time": (
            "❌ Vaqt noto'g'ri. Iltimos, <b>SS:DD</b> ko'rinishida yozing "
            "(masalan 16:21)."
        ),
        "order_summary": (
            "🧾 <b>Buyurtma tafsilotlari</b>\n"
            "━━━━━━━━━━━━━━━\n"
            "📍 Yo'nalish: {route}\n"
            "🗓 Sana: {date}\n"
            "🕐 Vaqt: {time}\n"
            "📞 Telefon: {phone}\n"
            "━━━━━━━━━━━━━━━\n"
            "Hammasi to'g'rimi?"
        ),
        "btn_submit": "✅ Tasdiqlash",
        "searching": (
            "🔎 <b>Mashina qidirilmoqda...</b>\n\n"
            "Buyurtmangiz qabul qilindi. Operator tez orada siz uchun mashina topadi "
            "va haydovchi ma'lumotini yuboradi. ⏳"
        ),
        "order_confirmed_user": (
            "✅ <b>Mashina topildi!</b>\n\n"
            "📍 Yo'nalish: {route}\n"
            "🗓 Sana: {date}\n"
            "🕐 Vaqt: {time}\n\n"
            "🚗 Haydovchi: <b>{name}</b>\n"
            "🔢 Mashina: <b>{car}</b>\n"
            "📞 Tel: <b>{phone}</b>\n\n"
            "Haydovchi siz bilan bog'lanadi. Yaxshi yo'l! 🚕"
        ),
        "order_cancelled_user": (
            "😔 Kechirasiz, hozircha bu yo'nalishda mashina yo'q.\n"
            "Iltimos, birozdan so'ng qayta urinib ko'ring."
        ),
        "flow_cancelled": "❌ Bekor qilindi.",
        "active_order_exists": (
            "⏳ Sizda faol buyurtma bor:\n\n"
            "📍 {route}\n🗓 {date}\n🕐 {time}\n\n"
            "Yangi buyurtma berish uchun avval uni bekor qiling."
        ),
        "btn_cancel_my_order": "❌ Buyurtmani bekor qilish",
        "btn_close": "🔙 Yopish",
        "my_order_cancelled": "✅ Buyurtmangiz bekor qilindi.",
        "my_order_not_found": "ℹ️ Buyurtma topilmadi yoki allaqachon yakunlangan.",
        "error_generic": "⚠️ Xatolik yuz berdi. Iltimos, /start bosib qaytadan urinib ko'ring.",
        # --- Admin / staff ---
        "new_order_admin": (
            "🆕 <b>Yangi buyurtma #{id}</b>\n\n"
            "📍 {route}\n"
            "🗓 {date}\n"
            "🕐 {time}\n"
            "📞 {phone}\n"
            "👤 {user}"
        ),
        "btn_confirm": "✅ Tasdiqlash",
        "btn_cancel_order": "❌ Rad etish",
        "order_taken": "ℹ️ Bu buyurtma allaqachon ko'rib chiqilgan.",
        "ask_driver_info": (
            "🚗 Haydovchi ma'lumotini yuboring (har birini yangi qatordan):\n\n"
            "<code>Ism\nMashina raqami\nTelefon</code>\n\n"
            "Masalan:\n<code>Akmal\n01A123BC\n+998901234567</code>"
        ),
        "invalid_driver_info": (
            "❌ Ma'lumot to'liq emas. Iltimos, 3 qatorda yuboring:\n"
            "Ism, Mashina raqami, Telefon."
        ),
        "driver_saved": "✅ Haydovchi biriktirildi va yo'lovchiga yuborildi (#{id}).",
        "order_rejected_admin": "Buyurtma rad etildi, yo'lovchiga xabar berildi.",
        "panel_title": "⚙️ <b>Boshqaruv paneli</b>",
        "btn_stats": "📊 Statistika",
        "btn_admins_list": "📋 Adminlar",
        "btn_add_admin": "➕ Admin qo'shish",
        "btn_broadcast": "📢 Reklama yuborish",
        "stats_text": (
            "📊 <b>Statistika</b>\n\n"
            "👥 Foydalanuvchilar: {users}\n"
            "📦 Jami buyurtmalar: {orders}\n"
            "🔎 Qidirilmoqda: {searching}\n"
            "✅ Tasdiqlangan: {confirmed}\n"
            "❌ Bekor qilingan: {cancelled}\n"
            "👮 Adminlar: {admins}"
        ),
        "no_permission": "⛔️ Sizda ruxsat yo'q.",
        "ask_admin_id": (
            "➕ Yangi adminning Telegram ID raqamini yuboring.\n"
            "(Foydalanuvchi @userinfobot orqali o'z ID'sini bilib olishi mumkin.)"
        ),
        "invalid_admin_id": "❌ ID noto'g'ri. Faqat raqam yuboring.",
        "admin_added": "✅ Admin qo'shildi (ID: <code>{id}</code>).",
        "already_admin": "ℹ️ Bu foydalanuvchi allaqachon admin.",
        "new_admin_notify": (
            "🎉 Tabriklaymiz! Siz <b>Shaharlararo</b> botida admin etib "
            "tayinlandingiz.\n/panel buyrug'i orqali panelga kiring."
        ),
        "admins_list_title": "📋 <b>Adminlar ro'yxati:</b>",
        "admin_removed": "✅ Admin o'chirildi.",
        "cannot_remove_staff": "⛔️ Bosh adminni o'chirib bo'lmaydi.",
        "ask_broadcast": (
            "📢 Reklama xabarini yuboring (rasm + matn yoki oddiy matn).\n"
            "U barcha foydalanuvchilarga aynan shu ko'rinishda yuboriladi."
        ),
        "broadcast_preview": "Yuqoridagi xabar barcha foydalanuvchilarga yuborilsinmi?",
        "btn_bc_send": "✅ Yuborish",
        "btn_bc_cancel": "❌ Bekor qilish",
        "broadcast_started": "📤 Yuborish boshlandi... Tugagach hisobot beraman.",
        "broadcast_done": (
            "✅ Reklama yuborildi.\n\n📨 Yuborildi: {sent}\n⚠️ Yuborilmadi: {failed}"
        ),
        "broadcast_cancelled": "❌ Reklama bekor qilindi.",
        "please_start": "Iltimos, /start buyrug'ini bosing.",
    },
    "ru": {
        "boot_connecting": "Подключение к системе...",
        "boot_syncing": "Загрузка маршрутов...",
        "boot_ready": "✅ Система готова",
        "choose_language": "🌐 Tilni tanlang / Выберите язык / Choose your language:",
        "language_set": "✅ Язык установлен.",
        "welcome": (
            "🛰 <b>SHAHARLARARO</b>\n"
            "<i>— дороги будущего —</i>\n"
            "━━━━━━━━━━━━━━━\n"
            "Здравствуйте, {name}! 👋\n\n"
            "Вы подключились к <b>умной системе такси</b>.\n"
            "За несколько секунд выберите маршрут и закажите машину. 🚀\n\n"
            "Начните с меню ниже 👇"
        ),
        "menu_order": "🚕 Заказать такси",
        "menu_language": "🌐 Язык",
        "menu_help": "ℹ️ Помощь",
        "help_text": (
            "🚕 <b>Shaharlararo</b> — бот заказа междугороднего такси.\n\n"
            "1️⃣ Нажмите «🚕 Заказать такси»\n"
            "2️⃣ Выберите направление и город\n"
            "3️⃣ Выберите дату поездки\n"
            "4️⃣ Отправьте номер телефона\n"
            "5️⃣ Укажите время и подтвердите\n\n"
            "Затем оператор найдёт для вас машину и пришлёт данные водителя.\n\n"
            "💵 Оплата — по прибытии, по договорённости с водителем."
        ),
        "ask_direction": "📍 Куда вы хотите поехать?",
        "btn_to_tashkent": "🏙 В Ташкент",
        "btn_from_tashkent": "🚗 Из Ташкента",
        "ask_city": "🏘 Выберите город:",
        "ask_date": "🗓 Выберите дату поездки:",
        "btn_today": "📅 Сегодня",
        "btn_tomorrow": "📅 Завтра",
        "btn_date_manual": "🗓 Другой день",
        "ask_date_manual": "🗓 Введите дату в формате <b>ДД.ММ</b> (например 25.09):",
        "invalid_date": "❌ Неверная дата. Пожалуйста, введите в формате <b>ДД.ММ</b> (например 25.09).",
        "date_past": "❌ Нельзя выбрать прошедшую дату. Выберите сегодня или позже.",
        "btn_back": "⬅️ Назад",
        "btn_cancel": "❌ Отмена",
        "ask_phone": (
            "📞 Отправьте свой номер телефона.\n"
            "Нажмите кнопку ниже или введите вручную (например +998901234567):"
        ),
        "btn_send_phone": "📱 Отправить номер",
        "invalid_phone": (
            "❌ Неверный номер телефона. Пожалуйста, отправьте ещё раз "
            "(например +998901234567)."
        ),
        "ask_time": "🕐 Укажите время отправления (например <b>16:21</b>):",
        "invalid_time": (
            "❌ Неверное время. Пожалуйста, введите в формате <b>ЧЧ:ММ</b> "
            "(например 16:21)."
        ),
        "order_summary": (
            "🧾 <b>Детали заказа</b>\n"
            "━━━━━━━━━━━━━━━\n"
            "📍 Направление: {route}\n"
            "🗓 Дата: {date}\n"
            "🕐 Время: {time}\n"
            "📞 Телефон: {phone}\n"
            "━━━━━━━━━━━━━━━\n"
            "Всё верно?"
        ),
        "btn_submit": "✅ Подтвердить",
        "searching": (
            "🔎 <b>Идёт поиск машины...</b>\n\n"
            "Ваш заказ принят. Оператор скоро найдёт машину и пришлёт данные "
            "водителя. ⏳"
        ),
        "order_confirmed_user": (
            "✅ <b>Машина найдена!</b>\n\n"
            "📍 Направление: {route}\n"
            "🗓 Дата: {date}\n"
            "🕐 Время: {time}\n\n"
            "🚗 Водитель: <b>{name}</b>\n"
            "🔢 Машина: <b>{car}</b>\n"
            "📞 Тел: <b>{phone}</b>\n\n"
            "Водитель свяжется с вами. Счастливого пути! 🚕"
        ),
        "order_cancelled_user": (
            "😔 Извините, на данный момент по этому направлению машин нет.\n"
            "Пожалуйста, попробуйте чуть позже."
        ),
        "flow_cancelled": "❌ Отменено.",
        "active_order_exists": (
            "⏳ У вас есть активный заказ:\n\n"
            "📍 {route}\n🗓 {date}\n🕐 {time}\n\n"
            "Чтобы оформить новый, сначала отмените его."
        ),
        "btn_cancel_my_order": "❌ Отменить заказ",
        "btn_close": "🔙 Закрыть",
        "my_order_cancelled": "✅ Ваш заказ отменён.",
        "my_order_not_found": "ℹ️ Заказ не найден или уже завершён.",
        "error_generic": "⚠️ Произошла ошибка. Пожалуйста, нажмите /start и попробуйте снова.",
        "new_order_admin": (
            "🆕 <b>Новый заказ #{id}</b>\n\n"
            "📍 {route}\n"
            "🗓 {date}\n"
            "🕐 {time}\n"
            "📞 {phone}\n"
            "👤 {user}"
        ),
        "btn_confirm": "✅ Подтвердить",
        "btn_cancel_order": "❌ Отклонить",
        "order_taken": "ℹ️ Этот заказ уже обработан.",
        "ask_driver_info": (
            "🚗 Отправьте данные водителя (каждое с новой строки):\n\n"
            "<code>Имя\nНомер машины\nТелефон</code>\n\n"
            "Например:\n<code>Акмаль\n01A123BC\n+998901234567</code>"
        ),
        "invalid_driver_info": (
            "❌ Данные неполные. Пожалуйста, отправьте в 3 строки:\n"
            "Имя, Номер машины, Телефон."
        ),
        "driver_saved": "✅ Водитель назначен и отправлен пассажиру (#{id}).",
        "order_rejected_admin": "Заказ отклонён, пассажир уведомлён.",
        "panel_title": "⚙️ <b>Панель управления</b>",
        "btn_stats": "📊 Статистика",
        "btn_admins_list": "📋 Админы",
        "btn_add_admin": "➕ Добавить админа",
        "btn_broadcast": "📢 Рассылка",
        "stats_text": (
            "📊 <b>Статистика</b>\n\n"
            "👥 Пользователи: {users}\n"
            "📦 Всего заказов: {orders}\n"
            "🔎 В поиске: {searching}\n"
            "✅ Подтверждено: {confirmed}\n"
            "❌ Отменено: {cancelled}\n"
            "👮 Админы: {admins}"
        ),
        "no_permission": "⛔️ У вас нет прав.",
        "ask_admin_id": (
            "➕ Отправьте Telegram ID нового админа.\n"
            "(Пользователь может узнать свой ID через @userinfobot.)"
        ),
        "invalid_admin_id": "❌ Неверный ID. Отправьте только число.",
        "admin_added": "✅ Админ добавлен (ID: <code>{id}</code>).",
        "already_admin": "ℹ️ Этот пользователь уже админ.",
        "new_admin_notify": (
            "🎉 Поздравляем! Вы назначены админом в боте <b>Shaharlararo</b>.\n"
            "Откройте панель командой /panel."
        ),
        "admins_list_title": "📋 <b>Список админов:</b>",
        "admin_removed": "✅ Админ удалён.",
        "cannot_remove_staff": "⛔️ Нельзя удалить главного админа.",
        "ask_broadcast": (
            "📢 Отправьте рекламное сообщение (фото + текст или просто текст).\n"
            "Оно будет разослано всем пользователям в том же виде."
        ),
        "broadcast_preview": "Разослать это сообщение всем пользователям?",
        "btn_bc_send": "✅ Отправить",
        "btn_bc_cancel": "❌ Отмена",
        "broadcast_started": "📤 Рассылка началась... По завершении пришлю отчёт.",
        "broadcast_done": (
            "✅ Рассылка завершена.\n\n📨 Отправлено: {sent}\n⚠️ Не доставлено: {failed}"
        ),
        "broadcast_cancelled": "❌ Рассылка отменена.",
        "please_start": "Пожалуйста, нажмите /start.",
    },
    "en": {
        "boot_connecting": "Connecting to the system...",
        "boot_syncing": "Loading routes...",
        "boot_ready": "✅ System ready",
        "choose_language": "🌐 Tilni tanlang / Выберите язык / Choose your language:",
        "language_set": "✅ Language set.",
        "welcome": (
            "🛰 <b>SHAHARLARARO</b>\n"
            "<i>— roads of the future —</i>\n"
            "━━━━━━━━━━━━━━━\n"
            "Hello, {name}! 👋\n\n"
            "You are now connected to the <b>smart taxi system</b>.\n"
            "In a few seconds, pick a route and book a car. 🚀\n\n"
            "Start from the menu below 👇"
        ),
        "menu_order": "🚕 Book a ride",
        "menu_language": "🌐 Language",
        "menu_help": "ℹ️ Help",
        "help_text": (
            "🚕 <b>Shaharlararo</b> — an intercity taxi booking bot.\n\n"
            "1️⃣ Tap «🚕 Book a ride»\n"
            "2️⃣ Choose the direction and city\n"
            "3️⃣ Choose the departure date\n"
            "4️⃣ Share your phone number\n"
            "5️⃣ Enter the time and confirm\n\n"
            "Then an operator finds a car for you and sends the driver's details.\n\n"
            "💵 Payment is made on arrival, as agreed with the driver."
        ),
        "ask_direction": "📍 Where do you want to go?",
        "btn_to_tashkent": "🏙 To Tashkent",
        "btn_from_tashkent": "🚗 From Tashkent",
        "ask_city": "🏘 Choose a city:",
        "ask_date": "🗓 Choose the departure date:",
        "btn_today": "📅 Today",
        "btn_tomorrow": "📅 Tomorrow",
        "btn_date_manual": "🗓 Another day",
        "ask_date_manual": "🗓 Enter the date as <b>DD.MM</b> (e.g. 25.09):",
        "invalid_date": "❌ Invalid date. Please use the <b>DD.MM</b> format (e.g. 25.09).",
        "date_past": "❌ You can't pick a past date. Choose today or later.",
        "btn_back": "⬅️ Back",
        "btn_cancel": "❌ Cancel",
        "ask_phone": (
            "📞 Please share your phone number.\n"
            "Tap the button below or type it manually (e.g. +998901234567):"
        ),
        "btn_send_phone": "📱 Share phone number",
        "invalid_phone": (
            "❌ Invalid phone number. Please send it again "
            "(e.g. +998901234567)."
        ),
        "ask_time": "🕐 Enter the departure time (e.g. <b>16:21</b>):",
        "invalid_time": (
            "❌ Invalid time. Please use the <b>HH:MM</b> format "
            "(e.g. 16:21)."
        ),
        "order_summary": (
            "🧾 <b>Order details</b>\n"
            "━━━━━━━━━━━━━━━\n"
            "📍 Route: {route}\n"
            "🗓 Date: {date}\n"
            "🕐 Time: {time}\n"
            "📞 Phone: {phone}\n"
            "━━━━━━━━━━━━━━━\n"
            "Is everything correct?"
        ),
        "btn_submit": "✅ Confirm",
        "searching": (
            "🔎 <b>Looking for a car...</b>\n\n"
            "Your order has been received. An operator will find a car for you "
            "shortly and send the driver's details. ⏳"
        ),
        "order_confirmed_user": (
            "✅ <b>A car has been found!</b>\n\n"
            "📍 Route: {route}\n"
            "🗓 Date: {date}\n"
            "🕐 Time: {time}\n\n"
            "🚗 Driver: <b>{name}</b>\n"
            "🔢 Car: <b>{car}</b>\n"
            "📞 Phone: <b>{phone}</b>\n\n"
            "The driver will contact you. Have a good trip! 🚕"
        ),
        "order_cancelled_user": (
            "😔 Sorry, there are no cars available on this route right now.\n"
            "Please try again a bit later."
        ),
        "flow_cancelled": "❌ Cancelled.",
        "active_order_exists": (
            "⏳ You already have an active order:\n\n"
            "📍 {route}\n🗓 {date}\n🕐 {time}\n\n"
            "To place a new one, please cancel it first."
        ),
        "btn_cancel_my_order": "❌ Cancel the order",
        "btn_close": "🔙 Close",
        "my_order_cancelled": "✅ Your order has been cancelled.",
        "my_order_not_found": "ℹ️ Order not found or already completed.",
        "error_generic": "⚠️ Something went wrong. Please tap /start and try again.",
        "new_order_admin": (
            "🆕 <b>New order #{id}</b>\n\n"
            "📍 {route}\n"
            "🗓 {date}\n"
            "🕐 {time}\n"
            "📞 {phone}\n"
            "👤 {user}"
        ),
        "btn_confirm": "✅ Confirm",
        "btn_cancel_order": "❌ Reject",
        "order_taken": "ℹ️ This order has already been handled.",
        "ask_driver_info": (
            "🚗 Send the driver's details (each on a new line):\n\n"
            "<code>Name\nCar number\nPhone</code>\n\n"
            "For example:\n<code>Akmal\n01A123BC\n+998901234567</code>"
        ),
        "invalid_driver_info": (
            "❌ The details are incomplete. Please send 3 lines:\n"
            "Name, Car number, Phone."
        ),
        "driver_saved": "✅ Driver assigned and sent to the passenger (#{id}).",
        "order_rejected_admin": "Order rejected, the passenger has been notified.",
        "panel_title": "⚙️ <b>Control panel</b>",
        "btn_stats": "📊 Statistics",
        "btn_admins_list": "📋 Admins",
        "btn_add_admin": "➕ Add admin",
        "btn_broadcast": "📢 Broadcast",
        "stats_text": (
            "📊 <b>Statistics</b>\n\n"
            "👥 Users: {users}\n"
            "📦 Total orders: {orders}\n"
            "🔎 Searching: {searching}\n"
            "✅ Confirmed: {confirmed}\n"
            "❌ Cancelled: {cancelled}\n"
            "👮 Admins: {admins}"
        ),
        "no_permission": "⛔️ You don't have permission.",
        "ask_admin_id": (
            "➕ Send the Telegram ID of the new admin.\n"
            "(A user can find their ID via @userinfobot.)"
        ),
        "invalid_admin_id": "❌ Invalid ID. Send a number only.",
        "admin_added": "✅ Admin added (ID: <code>{id}</code>).",
        "already_admin": "ℹ️ This user is already an admin.",
        "new_admin_notify": (
            "🎉 Congratulations! You have been appointed as an admin in the "
            "<b>Shaharlararo</b> bot.\nOpen the panel with /panel."
        ),
        "admins_list_title": "📋 <b>Admins list:</b>",
        "admin_removed": "✅ Admin removed.",
        "cannot_remove_staff": "⛔️ The main admin cannot be removed.",
        "ask_broadcast": (
            "📢 Send the advertisement message (photo + text or plain text).\n"
            "It will be sent to all users exactly as it looks."
        ),
        "broadcast_preview": "Send this message to all users?",
        "btn_bc_send": "✅ Send",
        "btn_bc_cancel": "❌ Cancel",
        "broadcast_started": "📤 Broadcast started... I'll report when it's done.",
        "broadcast_done": (
            "✅ Broadcast finished.\n\n📨 Sent: {sent}\n⚠️ Failed: {failed}"
        ),
        "broadcast_cancelled": "❌ Broadcast cancelled.",
        "please_start": "Please tap /start.",
    },
}


def t(key: str, lang: str = DEFAULT_LANG, **kwargs) -> str:
    """Kalit bo'yicha tarjimani qaytaradi (topilmasa uz'ga qaytadi)."""
    lang = lang if lang in TEXTS else DEFAULT_LANG
    template = TEXTS[lang].get(key) or TEXTS[DEFAULT_LANG].get(key) or key
    return template.format(**kwargs) if kwargs else template


def values(key: str) -> list[str]:
    """Barcha tillardagi shu kalit qiymatlari (tugma matnini aniqlash uchun)."""
    return [TEXTS[lang][key] for lang in TEXTS if key in TEXTS[lang]]


def city_name(code: str, lang: str = DEFAULT_LANG) -> str:
    """Shahar kodini tanlangan tildagi nomga aylantiradi."""
    entry = CITIES.get(code, {})
    return entry.get(lang) or entry.get(DEFAULT_LANG) or code
