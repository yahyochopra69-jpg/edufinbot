import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes
)

# === SOZLAMALAR ===
BOT_TOKEN = "8711537798:AAGj63W257IXrXeLgn7qKzYqRqt8aVnGMhs"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ===================== /start =====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [
        [InlineKeyboardButton("📊 Crypto Analiz", callback_data="menu_analis"),
         InlineKeyboardButton("💰 Iqtisodiy Bilim", callback_data="menu_iqtisod")],
        [InlineKeyboardButton("🔐 Kiber Xavfsizlik", callback_data="menu_kiber"),
         InlineKeyboardButton("ℹ️ Ma'lumot", callback_data="menu_info")],
        [InlineKeyboardButton("📞 Aloqa", callback_data="menu_contact"),
         InlineKeyboardButton("❓ Yordam", callback_data="menu_help")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        f"👋 Salom, *{user.first_name}*!\n\n"
        "🤖 Men — *EduFinBot*, sizning shaxsiy:\n"
        "📊 Crypto tahlilchingiz\n"
        "💰 Iqtisod o'qituvchingiz\n"
        "🔐 Kiber xavfsizlik murabbiyingiz\n\n"
        "Quyidagi bo'limlardan birini tanlang 👇",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

# ===================== /help =====================
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ *Yordam — Buyruqlar ro'yxati*\n\n"
        "▫️ /start — Bosh menyu\n"
        "▫️ /help — Yordam\n"
        "▫️ /info — Bot haqida\n"
        "▫️ /contact — Aloqa\n"
        "▫️ /analis — Crypto analiz (BTC, ETH, SOL...)\n"
        "▫️ /iqtisodiy — Iqtisodiy bilimlar darslari\n\n"
        "💡 *Qanday foydalanish:*\n"
        "Buyruqni yozing yoki menyu tugmalarini bosing.\n"
        "Crypto analiz uchun: `/analis BTC` yoki `/analis ETH`",
        parse_mode="Markdown"
    )

# ===================== /info =====================
async def info_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🔙 Bosh menyu", callback_data="back_main")]]
    await update.message.reply_text(
        "ℹ️ *Bot haqida*\n\n"
        "🤖 *EduFinBot* — ta'lim va moliya boti\n\n"
        "📌 *Imkoniyatlar:*\n"
        "• 📊 Crypto bozor tahlili (BTC, ETH, BNB, SOL...)\n"
        "• 💰 Iqtisodiy bilimlar (makro, mikro, investitsiya)\n"
        "• 🔐 Kiber xavfsizlik darslari\n"
        "• 📈 Bozor ko'rsatkichlari\n"
        "• 🎓 Interaktiv testlar\n\n"
        "🔄 *Versiya:* 1.0.0\n"
        "👨‍💻 *Ishlab chiqildi:* EduFin Team",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ===================== /contact =====================
async def contact_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🔙 Bosh menyu", callback_data="back_main")]]
    await update.message.reply_text(
        "📞 *Aloqa*\n\n"
        "📧 Email: edufinbot@gmail.com\n"
        "💬 Telegram: @edufinbot_support\n"
        "🌐 Kanal: @edufinbot_news\n\n"
        "⏰ Ish vaqti: Har kuni 09:00 — 22:00\n"
        "📝 Taklif yoki muammo bo'lsa, bemalol yozing!",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ===================== /analis =====================
async def analis_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    if args:
        coin = args[0].upper()
        await show_coin_analysis(update, context, coin)
    else:
        keyboard = [
            [InlineKeyboardButton("₿ Bitcoin (BTC)", callback_data="coin_BTC"),
             InlineKeyboardButton("Ξ Ethereum (ETH)", callback_data="coin_ETH")],
            [InlineKeyboardButton("◎ Solana (SOL)", callback_data="coin_SOL"),
             InlineKeyboardButton("🔸 BNB", callback_data="coin_BNB")],
            [InlineKeyboardButton("💲 USDT", callback_data="coin_USDT"),
             InlineKeyboardButton("🔵 XRP", callback_data="coin_XRP")],
            [InlineKeyboardButton("🐕 Dogecoin (DOGE)", callback_data="coin_DOGE"),
             InlineKeyboardButton("📊 Barchasi", callback_data="coin_ALL")],
            [InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")],
        ]
        await update.message.reply_text(
            "📊 *Crypto Analiz*\n\n"
            "Qaysi kriptovalyutani tahlil qilishni xohlaysiz?\n"
            "Yoki: `/analis BTC` deb yozing",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

# ===================== /iqtisodiy =====================
async def iqtisodiy_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📚 Makroiqtisodiyot", callback_data="edu_makro"),
         InlineKeyboardButton("🏪 Mikroiqtisodiyot", callback_data="edu_mikro")],
        [InlineKeyboardButton("📈 Investitsiya", callback_data="edu_invest"),
         InlineKeyboardButton("💱 Valyuta bozori", callback_data="edu_forex")],
        [InlineKeyboardButton("🏦 Markaziy bank", callback_data="edu_bank"),
         InlineKeyboardButton("💡 Moliyaviy savodxonlik", callback_data="edu_moliya")],
        [InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")],
    ]
    await update.message.reply_text(
        "💰 *Iqtisodiy Bilimlar*\n\n"
        "Qaysi mavzuni o'rganmoqchisiz? 👇",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ===================== COIN ANALYSIS =====================
async def show_coin_analysis(update_or_query, context, coin):
    coin_data = {
        "BTC": {
            "name": "Bitcoin", "emoji": "₿",
            "trend": "📈 Yuqoriga", "signal": "🟢 BUY",
            "support": "$58,000", "resistance": "$72,000",
            "rsi": "58 (neytral)",
            "ma": "50-MA: $61,200 | 200-MA: $52,400",
            "info": "Bitcoin — eng yirik va eng mashhur kriptovalyuta. Cheklangan taklif: 21 mln BTC. Yarim qisqarish (halving) narxga ijobiy ta'sir qiladi.",
            "tavsiya": "⚠️ Qisqa muddatda $60K qo'llab-quvvatlash muhim. Uning ustida ushlab tursa — BUY imkoni bor."
        },
        "ETH": {
            "name": "Ethereum", "emoji": "Ξ",
            "trend": "📈 Neytral-Yuqori", "signal": "🟡 HOLD",
            "support": "$2,800", "resistance": "$3,800",
            "rsi": "52 (neytral)",
            "ma": "50-MA: $3,100 | 200-MA: $2,700",
            "info": "Ethereum — aqlli shartnomalar platformasi. ETF tasdiqlangandan keyin narx o'sishi kutilmoqda. Staking daromadi: ~4% yillik.",
            "tavsiya": "⚠️ $3,000 ni ushlab tursa — kuchli signal. DeFi va NFT bozori jonlanishi kutilmoqda."
        },
        "SOL": {
            "name": "Solana", "emoji": "◎",
            "trend": "📈 Kuchli o'sish", "signal": "🟢 BUY",
            "support": "$130", "resistance": "$200",
            "rsi": "62 (neytral-yuqori)",
            "ma": "50-MA: $155 | 200-MA: $98",
            "info": "Solana — tez va arzon tranzaktsiyalar bilan mashhur. Yirik ekosistem: DeFi, NFT, meme coinlar. Raqobatchi: ETH, AVAX.",
            "tavsiya": "⚠️ $150 qo'llab-quvvatlash — kuchli zona. O'rta muddatda o'sish potensiali bor."
        },
        "BNB": {
            "name": "BNB", "emoji": "🔸",
            "trend": "📊 Neytral", "signal": "🟡 HOLD",
            "support": "$480", "resistance": "$620",
            "rsi": "50 (neytral)",
            "ma": "50-MA: $540 | 200-MA: $420",
            "info": "BNB — Binance birjasining asosiy tokeni. Binance ekosistemi bilan bog'liq. Har kvartal token yoqib yuborish (burn) amalga oshiriladi.",
            "tavsiya": "⚠️ Binance regulyatorlik xavflari bor. Uzoq muddatli ushlab turish — o'rta xavf."
        },
        "XRP": {
            "name": "XRP (Ripple)", "emoji": "🔵",
            "trend": "📊 Kutish", "signal": "🟡 WAIT",
            "support": "$0.45", "resistance": "$0.75",
            "rsi": "48 (neytral)",
            "ma": "50-MA: $0.55 | 200-MA: $0.48",
            "info": "XRP — banklararo to'lov tizimi. SEC bilan sud tugagach, narx keskin o'sdi. Hozir konsolidatsiya bosqichida.",
            "tavsiya": "⚠️ $0.55 ni sinab ko'rish muhim. Yuqori o'tsa — kuchli signal."
        },
        "DOGE": {
            "name": "Dogecoin", "emoji": "🐕",
            "trend": "📊 Spekulyativ", "signal": "🔴 RISKY",
            "support": "$0.09", "resistance": "$0.18",
            "rsi": "45 (neytral-past)",
            "ma": "50-MA: $0.12 | 200-MA: $0.10",
            "info": "DOGE — meme coin, Elon Musk ta'siri kuchli. Fundamental qiymati past, lekin katta jamoa bor.",
            "tavsiya": "⚠️ Faqat spekulyativ savdo uchun. Pulningizning 5% dan oshirmasligingizni tavsiya qilamiz."
        },
        "USDT": {
            "name": "Tether (USDT)", "emoji": "💲",
            "trend": "➡️ Barqaror", "signal": "⚪ STABLE",
            "support": "$0.999", "resistance": "$1.001",
            "rsi": "50 (neytral)",
            "ma": "$1.00 atrofida",
            "info": "USDT — eng katta stablecoin. USD ga 1:1 bog'liq. Xavfli bozorda xavfsiz joy. Tether auditi haqida munozaralar mavjud.",
            "tavsiya": "✅ Bozor noaniqligida USDT saqlash — to'g'ri qaror. Yillik daromad uchun lending platformalarida foydalaning."
        },
    }

    data = coin_data.get(coin)
    if not data:
        text = f"❌ *{coin}* — ma'lumot topilmadi.\n\nQuyidagilarni sinab ko'ring: BTC, ETH, SOL, BNB, XRP, DOGE, USDT"
    else:
        text = (
            f"{data['emoji']} *{data['name']} ({coin}) Tahlili*\n"
            f"{'─'*30}\n"
            f"📊 *Trend:* {data['trend']}\n"
            f"🎯 *Signal:* {data['signal']}\n\n"
            f"🔻 *Qo'llab-quvvatlash:* {data['support']}\n"
            f"🔺 *Qarshilik:* {data['resistance']}\n\n"
            f"📉 *RSI:* {data['rsi']}\n"
            f"📐 *MA:* {data['ma']}\n\n"
            f"💡 *Asosiy ma'lumot:*\n{data['info']}\n\n"
            f"📝 *Tavsiya:*\n{data['tavsiya']}\n\n"
            f"⚠️ _Bu moliyaviy maslahat emas. O'zingiz tadqiqot qiling!_"
        )

    keyboard = [
        [InlineKeyboardButton("₿ BTC", callback_data="coin_BTC"),
         InlineKeyboardButton("Ξ ETH", callback_data="coin_ETH"),
         InlineKeyboardButton("◎ SOL", callback_data="coin_SOL")],
        [InlineKeyboardButton("🔸 BNB", callback_data="coin_BNB"),
         InlineKeyboardButton("🔵 XRP", callback_data="coin_XRP"),
         InlineKeyboardButton("🐕 DOGE", callback_data="coin_DOGE")],
        [InlineKeyboardButton("🔙 Bosh menyu", callback_data="back_main")],
    ]
    markup = InlineKeyboardMarkup(keyboard)

    if hasattr(update_or_query, 'message') and update_or_query.message:
        await update_or_query.message.reply_text(text, parse_mode="Markdown", reply_markup=markup)
    else:
        await update_or_query.edit_message_text(text, parse_mode="Markdown", reply_markup=markup)

# ===================== EDUCATION CONTENT =====================
EDU_CONTENT = {
    "edu_makro": {
        "title": "📚 Makroiqtisodiyot",
        "text": (
            "📚 *Makroiqtisodiyot — Asoslar*\n\n"
            "*1. Yalpi Ichki Mahsulot (YIM/GDP)*\n"
            "Mamlakat iqtisodiyotining umumiy o'lchovi. O'sish = iqtisod rivojlanmoqda.\n\n"
            "*2. Inflyatsiya*\n"
            "Narxlarning umumiy o'sishi. Markaziy banklar 2% maqsad qiladi.\n"
            "• Yuqori inflyatsiya → pul qadrsizlanadi\n"
            "• Deflatsiya → iqtisod susayadi\n\n"
            "*3. Foiz stavkasi*\n"
            "Markaziy bank asosiy quroli. Yuqori stavka → kredit qimmat → iqtisod sekinlashadi.\n\n"
            "*4. Ishsizlik*\n"
            "Tabiiy darajasi: 4-5%. Undan past — iqtisod qizib ketishi mumkin.\n\n"
            "*5. Savdo balansi*\n"
            "Eksport > Import = Musbat balans (yaxshi)\n"
            "Import > Eksport = Taqchillik"
        )
    },
    "edu_mikro": {
        "title": "🏪 Mikroiqtisodiyot",
        "text": (
            "🏪 *Mikroiqtisodiyot — Asoslar*\n\n"
            "*1. Talab va Taklif*\n"
            "• Talab ↑ → Narx ↑\n"
            "• Taklif ↑ → Narx ↓\n"
            "• Muvozanat narxi — bozor o'zi topadi\n\n"
            "*2. Egiluvchanlik (Elastiklik)*\n"
            "Narx o'zgarganda talab qanchalik o'zgaradi?\n"
            "• Elastic: Benzin narxi ↑ → odamlar kamroq yurishadi\n"
            "• Inelastic: Non narxi ↑ → baribir sotib olishadi\n\n"
            "*3. Bozor turlari*\n"
            "• Monopoliya — 1 ta sotuvchi (Davlat gaz)\n"
            "• Oligopoliya — bir nechta (Mobil operatorlar)\n"
            "• Raqobat — ko'p sotuvchi (Do'konlar)\n\n"
            "*4. Xarajat turlari*\n"
            "• Doimiy xarajat (Ijara — miqdordan qat'iy nazar)\n"
            "• O'zgaruvchan xarajat (Xom ashyo — miqdorga qarab)"
        )
    },
    "edu_invest": {
        "title": "📈 Investitsiya Asoslari",
        "text": (
            "📈 *Investitsiya — Boshlang'ich Qo'llanma*\n\n"
            "*1. Asosiy qoida: Diversifikatsiya*\n"
            "Barcha pulni bir joyga qo'ymang!\n"
            "• 40% — aksiyalar\n"
            "• 30% — obligatsiyalar\n"
            "• 20% — ko'chmas mulk / kripto\n"
            "• 10% — naqd / stablecoin\n\n"
            "*2. Investitsiya turlari*\n"
            "• 📊 Aksiyalar — kompaniya ulushi\n"
            "• 🏦 Obligatsiyalar — qarz berish (past xavf)\n"
            "• 🏠 Ko'chmas mulk — barqaror daromad\n"
            "• ₿ Kripto — yuqori xavf, yuqori daromad\n\n"
            "*3. Murakkab foiz (Compound Interest)*\n"
            "$1000 × 10% × 10 yil = $2,594 😮\n"
            "Erta boshlash — eng katta ustunlik!\n\n"
            "*4. Xavf darajalari*\n"
            "🟢 Past: Obligatsiyalar, depozit\n"
            "🟡 O'rta: Aksiyalar, ETF\n"
            "🔴 Yuqori: Kripto, startup"
        )
    },
    "edu_forex": {
        "title": "💱 Valyuta Bozori (Forex)",
        "text": (
            "💱 *Forex — Valyuta Bozori*\n\n"
            "*1. Forex nima?*\n"
            "Dunyodagi eng katta bozor. Kunlik aylanma: $7.5 trillion!\n"
            "24/5 ishlaydi — London, NY, Tokyo, Sidney.\n\n"
            "*2. Asosiy juftliklar*\n"
            "• EUR/USD — eng likvid\n"
            "• GBP/USD — Sterling\n"
            "• USD/JPY — Yaponiya yenasi\n"
            "• USD/UZS — O'zbek so'mi\n\n"
            "*3. Pip nima?*\n"
            "Narx o'zgarishining minimal birligi.\n"
            "EUR/USD: 1.0850 → 1.0851 = 1 pip\n\n"
            "*4. Leverage (Qo'shimcha kuch)*\n"
            "1:100 leverage = $100 bilan $10,000 nazorat\n"
            "⚠️ Xavfli! Yo'qotish ham shuncha kuchayadi.\n\n"
            "*5. Tahlil usullari*\n"
            "• Texnik: Grafik, indikatorlar\n"
            "• Fundamental: Iqtisodiy yangiliklar, foiz stavkalar"
        )
    },
    "edu_bank": {
        "title": "🏦 Markaziy Bank va Pul Siyosati",
        "text": (
            "🏦 *Markaziy Bank — Pul Siyosati*\n\n"
            "*O'zbekiston Markaziy Banki (OMB)*\n"
            "Asosiy vazifa: Inflyatsiyani nazorat qilish\n\n"
            "*1. Pul siyosati turlari*\n"
            "🟢 *Ekspansion (Yumshoq):*\n"
            "Foiz ↓ → Kredit arzon → Iqtisod o'sadi\n"
            "Xavf: Inflyatsiya o'sishi\n\n"
            "🔴 *Restriktiv (Qat'iy):*\n"
            "Foiz ↑ → Kredit qimmat → Inflyatsiya tushadi\n"
            "Xavf: Iqtisod sekinlashishi\n\n"
            "*2. Asosiy instrumentlar*\n"
            "• Qayta moliyalash stavkasi (hozir ~13.5%)\n"
            "• Majburiy rezerv norması\n"
            "• Ochiq bozor operatsiyalari\n\n"
            "*3. FED (AQSh) ta'siri*\n"
            "FED foizni oshirsa → Dollar kuchayadi → Boshqa valyutalar zaiflashadi → Kripto tushadi\n\n"
            "*4. Stagflatsiya*\n"
            "Eng yomon holat: Inflyatsiya ↑ + Iqtisod ↓"
        )
    },
    "edu_moliya": {
        "title": "💡 Moliyaviy Savodxonlik",
        "text": (
            "💡 *Moliyaviy Savodxonlik — Hayot Qoidalari*\n\n"
            "*1. 50-30-20 Qoidasi*\n"
            "• 50% — Zaruriy xarajatlar (ijara, oziq)\n"
            "• 30% — Istaklar (ko'ngilochar)\n"
            "• 20% — Jamg'arma va investitsiya\n\n"
            "*2. Favqulodda fond*\n"
            "3-6 oylik xarajatni naqd saqlang!\n"
            "Ishsiz qolsangiz — sug'urta fondi.\n\n"
            "*3. Qarz boshqaruvi*\n"
            "Yaxshi qarz: Ko'chmas mulk, ta'lim\n"
            "Yomon qarz: Iste'mol kreditlari, kredit karta\n"
            "Qoida: Qarz to'lovi daromadning 30% dan oshmasin\n\n"
            "*4. Maqsadli jamg'arish*\n"
            "Aniq maqsad → Muddatli depozit → Investitsiya\n\n"
            "*5. Moliyaviy maqsadlar*\n"
            "🥉 Qisqa: 1 yil (ta'til, gadjet)\n"
            "🥈 O'rta: 3-5 yil (mashina, ta'lim)\n"
            "🥇 Uzoq: 10+ yil (uy, pensiya)"
        )
    }
}

# ===================== CYBERSECURITY =====================
CYBER_CONTENT = {
    "cyber_main": {
        "title": "🔐 Kiber Xavfsizlik",
        "keyboard": [
            [InlineKeyboardButton("🔑 Parol xavfsizligi", callback_data="cyber_parol"),
             InlineKeyboardButton("🎣 Fishing hujumlar", callback_data="cyber_fishing")],
            [InlineKeyboardButton("🦠 Zararli dasturlar", callback_data="cyber_malware"),
             InlineKeyboardButton("🌐 VPN va anonim", callback_data="cyber_vpn")],
            [InlineKeyboardButton("📱 Mobil xavfsizlik", callback_data="cyber_mobile"),
             InlineKeyboardButton("💳 Onlayn to'lov", callback_data="cyber_payment")],
            [InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")],
        ]
    },
    "cyber_parol": {
        "text": (
            "🔑 *Parol Xavfsizligi*\n\n"
            "*Kuchli parol qanday bo'ladi?*\n"
            "✅ Kamida 12 ta belgi\n"
            "✅ Katta + kichik harf + raqam + belgi\n"
            "✅ Har bir sayt uchun alohida parol\n"
            "❌ Tug'ilgan sana, ism — HECH QACHON\n"
            "❌ 'password123' — 0.001 soniyada buziladi!\n\n"
            "*Misol: Kuchli parol*\n"
            "`Tr0mb0n!Maza#2024`\n\n"
            "*Parol menejerlari (tavsiya):*\n"
            "• Bitwarden (bepul, ochiq manba)\n"
            "• 1Password (pullik, ishonchli)\n"
            "• KeePass (offline, xavfsiz)\n\n"
            "*2FA — Ikki bosqichli tasdiqlash*\n"
            "Google Authenticator yoki Authy ishlatib,\n"
            "barcha muhim akkauntlarga 2FA yoqing! 🛡️"
        )
    },
    "cyber_fishing": {
        "text": (
            "🎣 *Fishing (Phishing) Hujumlari*\n\n"
            "*Fishing nima?*\n"
            "Soxta saytlar/xabarlar orqali ma'lumot o'g'irlash.\n\n"
            "*Qanday tanib olasiz?*\n"
            "🚩 Noma'lum jo'natuvchi\n"
            "🚩 'Shoshilinch! Akkauntingiz bloklanadi!'\n"
            "🚩 Soxta link: `g00gle.com`, `paypa1.com`\n"
            "🚩 Grammatik xatolar ko'p\n"
            "🚩 'Sovg'a yutdingiz!' — klassik trap\n\n"
            "*Himoya qoidalari:*\n"
            "✅ Linkni bosishdan oldin tekshiring\n"
            "✅ https:// va qulf belgisini ko'ring\n"
            "✅ Bank hech qachon SMS/email orqali parol so'ramaydi\n"
            "✅ Shubhali xabarni o'chiring\n\n"
            "*Tekshirish saytlari:*\n"
            "• virustotal.com — link/fayl tekshirish\n"
            "• whois.domaintools.com — sayt yoshi"
        )
    },
    "cyber_malware": {
        "text": (
            "🦠 *Zararli Dasturlar (Malware)*\n\n"
            "*Turlari:*\n"
            "🔴 *Virus* — o'z-o'zini ko'paytiradi\n"
            "🔴 *Troyan* — foydali dastur niqobida\n"
            "🔴 *Ransomware* — fayllarni shifrlaydi, to'lov talab qiladi\n"
            "🔴 *Spyware* — sizni kuzatadi\n"
            "🔴 *Keylogger* — klaviatura bosishlarini yozadi\n\n"
            "*Qanday yuqadi?*\n"
            "• Norasmiy saytlardan dastur yuklab olish\n"
            "• Email ilovasini ochish\n"
            "• USB flesh karta\n"
            "• Crack/keygen dasturlar\n\n"
            "*Himoya:*\n"
            "✅ Windows Defender (bepul, yetarli)\n"
            "✅ Malwarebytes (chuqur skanerlash)\n"
            "✅ Faqat rasmiy manbalardan yuklab oling\n"
            "✅ Tizimni yangilab turing\n"
            "✅ Muhim fayllarni zaxiralang (backup)"
        )
    },
    "cyber_vpn": {
        "text": (
            "🌐 *VPN va Anonimlik*\n\n"
            "*VPN nima?*\n"
            "Virtual Private Network — internet trafikingizni shifrlaydi va IP manzilingizni yashiradi.\n\n"
            "*VPN nimaga kerak?*\n"
            "✅ Bloklangan saytlarga kirish\n"
            "✅ Jamoat Wi-Fi da himoya\n"
            "✅ ISP (internet provayder) kuzatuvidan himoya\n"
            "✅ Geografik cheklovlarni chetlab o'tish\n\n"
            "*Tavsiya etilgan VPNlar:*\n"
            "🟢 ProtonVPN — bepul, xavfsiz, Shveytsariya\n"
            "🟢 Mullvad — anonim, to'lov — naqd/kripto\n"
            "🟢 Windscribe — 10GB/oy bepul\n"
            "🔴 'Bepul VPN' ko'pi — siz mahsulsiz!\n\n"
            "*Tor Brauzer*\n"
            "Maksimal anonimlik uchun. Lekin sekin.\n"
            "• .onion saytlarga kirish imkoni\n"
            "• Jurnalistlar, aktivistlar uchun"
        )
    },
    "cyber_mobile": {
        "text": (
            "📱 *Mobil Xavfsizlik*\n\n"
            "*Asosiy qoidalar:*\n"
            "✅ Ekran qulfi — PIN/biometrik\n"
            "✅ Tizimni yangilab turing\n"
            "✅ Faqat rasmiy do'kondan (Play Store/App Store)\n"
            "✅ Ilovalar ruxsatlarini tekshiring\n"
            "❌ Flashlight uchun kontaktlarga ruxsat? — O'chiring!\n\n"
            "*Android vs iPhone xavfsizlik:*\n"
            "🍎 iPhone — yopiq tizim, xavfsizroq\n"
            "🤖 Android — ochiq, ko'proq ehtiyot bo'lish kerak\n\n"
            "*Xavfli ilovalar belgilari:*\n"
            "🚩 Kerak bo'lmagan ruxsat so'raydi\n"
            "🚩 Batareya tez tugaydi\n"
            "🚩 Internet trafik ko'p sarflaydi\n"
            "🚩 Telefon isib ketadi\n\n"
            "*Yo'qolgan telefon:*\n"
            "• Android: Find My Device\n"
            "• iPhone: Find My iPhone\n"
            "• Masofadan o'chirish imkoni bor!"
        )
    },
    "cyber_payment": {
        "text": (
            "💳 *Onlayn To'lov Xavfsizligi*\n\n"
            "*To'lovdan oldin tekshiring:*\n"
            "✅ https:// (S harfi muhim!)\n"
            "✅ Qulf belgisi (🔒) ko'rinyaptimi?\n"
            "✅ Sayt manzili to'g'rimi?\n"
            "✅ SSL sertifikati bormi?\n\n"
            "*Karta xavfsizligi:*\n"
            "• Virtual karta ishlatishni o'ylab ko'ring\n"
            "• 3D Secure yoqing (SMS tasdiq)\n"
            "• Katta miqdor — cheklovli karta\n"
            "• SMS xabarnomalarni yoqing\n\n"
            "*Noto'g'ri tranzaksiya bo'lsa:*\n"
            "1. Darhol bankga qo'ng'iring\n"
            "2. Kartani bloklating\n"
            "3. Chargeback so'rang\n\n"
            "*O'zbekistonda xavfsiz to'lov:*\n"
            "✅ Payme, Click — ishonchli\n"
            "✅ Uzcard, Humo — milliy tizim\n"
            "⚠️ Noma'lum saytlarda karta ma'lumoti — ehtiyot!"
        )
    }
}

# ===================== CALLBACK HANDLER =====================
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # --- BACK MAIN ---
    if data == "back_main":
        keyboard = [
            [InlineKeyboardButton("📊 Crypto Analiz", callback_data="menu_analis"),
             InlineKeyboardButton("💰 Iqtisodiy Bilim", callback_data="menu_iqtisod")],
            [InlineKeyboardButton("🔐 Kiber Xavfsizlik", callback_data="menu_kiber"),
             InlineKeyboardButton("ℹ️ Ma'lumot", callback_data="menu_info")],
            [InlineKeyboardButton("📞 Aloqa", callback_data="menu_contact"),
             InlineKeyboardButton("❓ Yordam", callback_data="menu_help")],
        ]
        await query.edit_message_text(
            "🏠 *Bosh Menyu*\n\nQuyidagi bo'limlardan birini tanlang 👇",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # --- MENU shortcuts ---
    elif data == "menu_analis":
        keyboard = [
            [InlineKeyboardButton("₿ Bitcoin (BTC)", callback_data="coin_BTC"),
             InlineKeyboardButton("Ξ Ethereum (ETH)", callback_data="coin_ETH")],
            [InlineKeyboardButton("◎ Solana (SOL)", callback_data="coin_SOL"),
             InlineKeyboardButton("🔸 BNB", callback_data="coin_BNB")],
            [InlineKeyboardButton("💲 USDT", callback_data="coin_USDT"),
             InlineKeyboardButton("🔵 XRP", callback_data="coin_XRP")],
            [InlineKeyboardButton("🐕 DOGE", callback_data="coin_DOGE"),
             InlineKeyboardButton("📊 Barchasi", callback_data="coin_ALL")],
            [InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")],
        ]
        await query.edit_message_text(
            "📊 *Crypto Analiz*\n\nQaysi kriptovalyutani tahlil qilmoqchisiz?",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "menu_iqtisod":
        keyboard = [
            [InlineKeyboardButton("📚 Makroiqtisodiyot", callback_data="edu_makro"),
             InlineKeyboardButton("🏪 Mikroiqtisodiyot", callback_data="edu_mikro")],
            [InlineKeyboardButton("📈 Investitsiya", callback_data="edu_invest"),
             InlineKeyboardButton("💱 Valyuta bozori", callback_data="edu_forex")],
            [InlineKeyboardButton("🏦 Markaziy bank", callback_data="edu_bank"),
             InlineKeyboardButton("💡 Moliyaviy savodxonlik", callback_data="edu_moliya")],
            [InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")],
        ]
        await query.edit_message_text(
            "💰 *Iqtisodiy Bilimlar*\n\nQaysi mavzuni o'rganmoqchisiz?",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "menu_kiber":
        content = CYBER_CONTENT["cyber_main"]
        await query.edit_message_text(
            f"🔐 *Kiber Xavfsizlik Darslari*\n\nQaysi mavzuni o'rganmoqchisiz?",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(content["keyboard"])
        )

    elif data == "menu_info":
        keyboard = [[InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")]]
        await query.edit_message_text(
            "ℹ️ *Bot haqida*\n\n"
            "🤖 *EduFinBot* — ta'lim va moliya boti\n\n"
            "📌 *Imkoniyatlar:*\n"
            "• 📊 Crypto bozor tahlili\n"
            "• 💰 Iqtisodiy bilimlar\n"
            "• 🔐 Kiber xavfsizlik darslari\n"
            "• 🎓 Interaktiv ma'lumotlar\n\n"
            "🔄 *Versiya:* 1.0.0",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "menu_help":
        keyboard = [[InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")]]
        await query.edit_message_text(
            "❓ *Yordam*\n\n"
            "▫️ /start — Bosh menyu\n"
            "▫️ /help — Yordam\n"
            "▫️ /info — Bot haqida\n"
            "▫️ /contact — Aloqa\n"
            "▫️ /analis — Crypto analiz\n"
            "▫️ /iqtisodiy — Iqtisodiy bilimlar\n\n"
            "💡 Buyruqni yozing yoki tugmalarni bosing!",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "menu_contact":
        keyboard = [[InlineKeyboardButton("🔙 Orqaga", callback_data="back_main")]]
        await query.edit_message_text(
            "📞 *Aloqa*\n\n"
            "📧 Email: edufinbot@gmail.com\n"
            "💬 Telegram: @edufinbot_support\n"
            "🌐 Kanal: @edufinbot_news\n\n"
            "⏰ Ish vaqti: Har kuni 09:00 — 22:00",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # --- COIN ANALYSIS ---
    elif data.startswith("coin_"):
        coin = data.replace("coin_", "")
        if coin == "ALL":
            text = (
                "📊 *Barcha Coinlar Umumiy Ko'rinish*\n\n"
                "₿ BTC — 🟢 BUY | Trend: ↑\n"
                "Ξ ETH — 🟡 HOLD | Trend: →↑\n"
                "◎ SOL — 🟢 BUY | Trend: ↑↑\n"
                "🔸 BNB — 🟡 HOLD | Trend: →\n"
                "🔵 XRP — 🟡 WAIT | Trend: →\n"
                "🐕 DOGE — 🔴 RISKY | Trend: ↓→\n"
                "💲 USDT — ⚪ STABLE | $1.00\n\n"
                "⚠️ _Bu moliyaviy maslahat emas!_"
            )
            keyboard = [
                [InlineKeyboardButton("₿ BTC", callback_data="coin_BTC"),
                 InlineKeyboardButton("Ξ ETH", callback_data="coin_ETH"),
                 InlineKeyboardButton("◎ SOL", callback_data="coin_SOL")],
                [InlineKeyboardButton("🔙 Bosh menyu", callback_data="back_main")],
            ]
            await query.edit_message_text(text, parse_mode="Markdown",
                                          reply_markup=InlineKeyboardMarkup(keyboard))
        else:
            await show_coin_analysis(query, context, coin)

    # --- EDUCATION ---
    elif data.startswith("edu_"):
        content = EDU_CONTENT.get(data)
        if content:
            keyboard = [
                [InlineKeyboardButton("📚 Makro", callback_data="edu_makro"),
                 InlineKeyboardButton("🏪 Mikro", callback_data="edu_mikro")],
                [InlineKeyboardButton("📈 Invest", callback_data="edu_invest"),
                 InlineKeyboardButton("💱 Forex", callback_data="edu_forex")],
                [InlineKeyboardButton("🏦 Bank", callback_data="edu_bank"),
                 InlineKeyboardButton("💡 Moliya", callback_data="edu_moliya")],
                [InlineKeyboardButton("🔙 Bosh menyu", callback_data="back_main")],
            ]
            await query.edit_message_text(
                content["text"],
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

    # --- CYBERSECURITY ---
    elif data.startswith("cyber_"):
        if data == "cyber_main":
            content = CYBER_CONTENT["cyber_main"]
            await query.edit_message_text(
                "🔐 *Kiber Xavfsizlik Darslari*\n\nMavzuni tanlang:",
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup(content["keyboard"])
            )
        else:
            content = CYBER_CONTENT.get(data)
            if content:
                keyboard = [
                    [InlineKeyboardButton("🔑 Parol", callback_data="cyber_parol"),
                     InlineKeyboardButton("🎣 Fishing", callback_data="cyber_fishing")],
                    [InlineKeyboardButton("🦠 Malware", callback_data="cyber_malware"),
                     InlineKeyboardButton("🌐 VPN", callback_data="cyber_vpn")],
                    [InlineKeyboardButton("📱 Mobil", callback_data="cyber_mobile"),
                     InlineKeyboardButton("💳 To'lov", callback_data="cyber_payment")],
                    [InlineKeyboardButton("🔙 Bosh menyu", callback_data="back_main")],
                ]
                await query.edit_message_text(
                    content["text"],
                    parse_mode="Markdown",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )

# ===================== UNKNOWN MESSAGES =====================
async def unknown_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower() if update.message.text else ""

    if any(w in text for w in ["btc", "bitcoin", "eth", "sol", "bnb", "doge", "xrp"]):
        coin_map = {
            "btc": "BTC", "bitcoin": "BTC",
            "eth": "ETH", "ethereum": "ETH",
            "sol": "SOL", "solana": "SOL",
            "bnb": "BNB",
            "doge": "DOGE", "dogecoin": "DOGE",
            "xrp": "XRP", "ripple": "XRP"
        }
        for key, coin in coin_map.items():
            if key in text:
                await show_coin_analysis(update, context, coin)
                return

    keyboard = [
        [InlineKeyboardButton("📊 Crypto Analiz", callback_data="menu_analis"),
         InlineKeyboardButton("💰 Iqtisodiy", callback_data="menu_iqtisod")],
        [InlineKeyboardButton("🔐 Kiber Xavfsizlik", callback_data="menu_kiber"),
         InlineKeyboardButton("🏠 Bosh menyu", callback_data="back_main")],
    ]
    await update.message.reply_text(
        "🤖 Kechirasiz, bu buyruqni tushunmadim.\n\n"
        "Quyidagi bo'limlardan birini tanlang yoki buyruq yozing:\n"
        "/analis BTC — crypto analiz\n"
        "/iqtisodiy — darslar\n"
        "/help — barcha buyruqlar",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ===================== MAIN =====================
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", info_command))
    app.add_handler(CommandHandler("contact", contact_command))
    app.add_handler(CommandHandler("analis", analis_command))
    app.add_handler(CommandHandler("iqtisodiy", iqtisodiy_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown_message))

    print("✅ Bot ishga tushdi!")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
