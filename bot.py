import telebot
from telebot import types

TOKEN = "9089886605:AAGoK0H_MBqJUtQ3NX1kGZFf0NY4A7mWLLQ"
bot = telebot.TeleBot(TOKEN)

# Foydalanuvchilar ballarini saqlash uchun vaqtinchalik baza
import json
import os

BAZA_FAYL = "baza.json"

def bazani_yuklash():
    if os.path.exists(BAZA_FAYL):
        with open(BAZA_FAYL, "r", encoding="utf-8") as f:
            data = json.load(f)
            ballar = {int(k): v for k, v in data.get("ballar", {}).items()}
            premium = set(data.get("premium", []))
            return ballar, premium
    return {}, set()

def bazani_saqlash():
    with open(BAZA_FAYL, "w", encoding="utf-8") as f:
        json.dump({
            "ballar": foydalanuvchilar_balli,
            "premium": list(premium_users)
        }, f, ensure_ascii=False, indent=4)

foydalanuvchilar_balli, premium_users = bazani_yuklash()

# Test savollari bazasi
testlar = [
    {
        "savol": "1. O'zbekiston Respublikasining Konstitutsiyasi qachon qabul qilingan?",
        "variantlar": ["A) 1991-yil 1-sentabr", "B) 1992-yil 8-dekabr", "C) 1993-yil 2-mart", "D) 1995-yil 30-avgust"],
        "togri": "B) 1992-yil 8-dekabr"
    },
    {
        "savol": "2. O'zbekistonda davlat hokimiyatining birdan-bir manbai kim?",
        "variantlar": ["A) Prezident", "B) Oliy Majlis", "C) Xalq", "D) Vazirlar Mahkamasi"],
        "togri": "C) Xalq"
    },
    {
        "savol": "3. Yangi tahrirdagi O'zbekiston Respublikasi Konstitutsiyasi umumxalq referendumida qachon qabul qilindi?",
        "variantlar": ["A) 2022-yil 8-dekabr", "B) 2023-yil 30-aprel", "C) 2023-yil 1-may", "D) 2024-yil 1-yanvar"],
        "togri": "B) 2023-yil 30-aprel"
    },
    {
        "savol": "4. Konstitutsiyaga ko'ra O'zbekiston qanday davlat deb e'lon qilingan?",
        "variantlar": ["A) Suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat", "B) Federativ va parlamentar respublika", "C) Konstitutsiyaviy monarxiya", "D) Faqat agrar-industrial davlat"],
        "togri": "A) Suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat"
    },
    {
        "savol": "5. O'zbekiston Respublikasida o'lim jazosi taqiqlanganmi?",
        "variantlar": ["A) Faqat og'ir jinoyatlarda qo'llaniladi", "B) Ha, Konstitutsiya bilan qat'iyan taqiqlangan", "C) Vaqtincha to'xtatilgan", "D) Sud qarori bilan ruxsat etiladi"],
        "togri": "B) Ha, Konstitutsiya bilan qat'iyan taqiqlangan"
    },
    {
        "savol": "6. O'zbekiston Respublikasi Prezidentining vakolat muddati necha yil etib belgilangan?",
        "variantlar": ["A) 4 yil", "B) 5 yil", "C) 6 yil", "D) 7 yil"],
        "togri": "D) 7 yil"
    },
    {
        "savol": "7. Fuqaro ushlanganida unga huquqlari va ushlab turilish asoslari qachon tushuntirilishi shart?",
        "variantlar": ["A) 24 soat ichida", "B) Advokat kelganidan keyin", "C) Dastlabki ushlangan vaqtning o'zida", "D) Sud majlisida"],
        "togri": "C) Dastlabki ushlangan vaqtning o'zida"
    },
    {
        "savol": "8. Yangi Mehnat kodeksiga ko'ra ish vaqtining normal muddati haftasiga necha soatdan oshmasligi kerak?",
        "variantlar": ["A) 36 soat", "B) 40 soat", "C) 42 soat", "D) 48 soat"],
        "togri": "B) 40 soat"
    },
    {
        "savol": "9. Xodimlarga beriladigan har yilgi asosiy mehnat ta'tilining eng kam muddati necha kalendar kunni tashkil etadi?",
        "variantlar": ["A) 15 kun", "B) 18 kun", "C) 21 kun", "D) 24 kun"],
        "togri": "C) 21 kun"
    },
    {
        "savol": "10. O'zbekistonda umumiy qoida bo'yicha ishga qabul qilishga necha yoshdan yo'l qo'yiladi?",
        "variantlar": ["A) 14 yoshdan", "B) 15 yoshdan", "C) 16 yoshdan", "D) 18 yoshdan"],
        "togri": "C) 16 yoshdan"
    },
    {
        "savol": "11. O'zbekiston Respublikasida nikoh yoshi erkaklar va ayollar uchun necha yosh etib belgilangan?",
        "variantlar": ["A) 17 yosh", "B) 18 yosh", "C) 19 yosh", "D) 20 yosh"],
        "togri": "B) 18 yosh"
    },
    {
        "savol": "12. Ma'muriy javobgarlikka tortish umumiy qoidaga ko'ra necha yoshdan boshlanadi?",
        "variantlar": ["A) 14 yoshdan", "B) 16 yoshdan", "C) 18 yoshdan", "D) 21 yoshdan"],
        "togri": "B) 16 yoshdan"
    },
    {
        "savol": "13. Jinoyat kodeksiga ko'ra aybsizlik prezumpsiyasi nimani anglatadi?",
        "variantlar": ["A) Gumon qilinuvchi o'z aybsizligini isbotlashi shart", "B) Sud hukmi qonuniy kuchga kirmaguncha shaxs aybsiz hisoblanadi", "C) Tergovchi aybdor deb topsa, shaxs aybdor bo'ladi", "D) Faqat advokat ishtirokida so'roq qilish"],
        "togri": "B) Sud hukmi qonuniy kuchga kirmaguncha shaxs aybsiz hisoblanadi"
    },
    {
        "savol": "14. Oliy Majlis Qonunchilik palatasi deputatlari necha yil muddatga saylanadi?","variantlar": ["A) 4 yil", "B) 5 yil", "C) 6 yil", "D) 7 yil"],
        "togri": "B) 5 yil"
    },
    {
        "savol": "15. O'zbekiston Respublikasining davlat tili qaysi til?",
        "variantlar": ["A) O'zbek tili", "B) O'zbek va rus tillari", "C) Qoraqalpoq tili", "D) O'zbek va ingliz tillari"],
        "togri": "A) O'zbek tili",
    },
    {
        "savol": "16. O'zbekiston Respublikasining davlat madhiyasi qachon qabul qilingan?",
        "variantlar": ["A) 1991-yil 18-noyabr", "B) 1992-yil 2-iyul", "C) 1992-yil 10-dekabr", "D) 1993-yil 29-dekabr"],
        "togri": "C) 1992-yil 10-dekabr"
    },
    {
        "savol": "17. Yangi tahrirdagi Konstitutsiyaga ko'ra O'zbekistonda advokatura faoliyatiga alohida bob ajratilganmi?",
        "variantlar": ["A) Ha, XXIV bob Advokaturaga bag'ishlangan", "B) Yo'q, faqat sud tizimi tarkibida", "C) Faqat qonunlarda ko'rsatilgan", "D) Vaqtinchalik kiritilgan"],
        "togri": "A) Ha, XXIV bob Advokaturaga bag'ishlangan"
    },
    {
        "savol": "18. O'zbekiston Respublikasida fuqarolarning saylov huquqi necha yoshdan boshlanadi?",
        "variantlar": ["A) 16 yoshdan", "B) 18 yoshdan", "C) 21 yoshdan", "D) 25 yoshdan"],
        "togri": "B) 18 yoshdan"
    },
    {
        "savol": "19. O'zbekiston Respublikasi Oliy Majlisi Qonunchilik palatasi necha nafar deputatdan iborat?",
        "variantlar": ["A) 100 nafar", "B) 120 nafar", "C) 150 nafar", "D) 250 nafar"],
        "togri": "C) 150 nafar"
    },
    {
        "savol": "20. Konstitutsiyaga ko'ra O'zbekistonda o'qituvchining maqomi qanday mustahkamlangan?",
        "variantlar": ["A) Davlat o'qituvchilarning sha'ni va qadr-qimmatini himoya qiladi", "B) Faqat mehnat shartnomasi bilan tartibga solinadi", "C) Mahalliy hokimliklar ixtiyorida", "D) Konstitutsiyada ko'rsatilmagan"],
        "togri": "A) Davlat o'qituvchilarning sha'ni va qadr-qimmatini himoya qiladi"
    },
    {
        "savol": "21. Mehnat kodeksiga ko'ra dastlabki sinov muddati umumiy qoida bo'yicha necha oydan oshmasligi kerak?",
        "variantlar": ["A) 1 oydan", "B) 2 oydan", "C) 3 oydan", "D) 6 oydan"],
        "togri": "C) 3 oydan"
    },
    {
        "savol": "22. Qaysi toifadagi shaxslar ishga qabul qilinganda dastlabki sinov belgilanmaydi?",
        "variantlar": ["A) Homilador ayollar va 3 yoshga to'lmagan bolasi bor ayollar", "B) Barcha oliy ma'lumotli xodimlar", "C) 30 yoshdan oshgan fuqarolar", "D) Xususiy sektorga kiruvchilar"],
        "togri": "A) Homilador ayollar va 3 yoshga to'lmagan bolasi bor ayollar"
    },
    {
        "savol": "23. Xodim o'z tashabbusi bilan mehnat shartnomasini bekor qilish uchun ish beruvchini kamida necha kun oldin yozma ravishda ogohlantirishi shart?",
        "variantlar": ["A) 3 kun oldin", "B) 7 kun oldin", "C) 14 kun (2 hafta) oldin", "D) 1 oy oldin"],
        "togri": "C) 14 kun (2 hafta) oldin"
    },
    {
        "savol": "24. Tungi vaqtdagi ish deb qaysi vaqt oralig'idagi ish hisoblanadi?",
        "variantlar": ["A) Soat 20:00 dan 06:00 gacha", "B) Soat 22:00 dan 06:00 gacha", "C) Soat 23:00 dan 07:00 gacha", "D) Soat 00:00 dan 08:00 gacha"],
        "togri": "B) Soat 22:00 dan 06:00 gacha"
    },
    {
        "savol": "25. O'zbekistonda 16 yoshdan 18 yoshgacha bo'lgan xodimlar uchun ish vaqtining muddati haftasiga necha soatdan oshmasligi kerak?",
        "variantlar": ["A) 24 soatdan", "B) 30 soatdan", "C) 36 soatdan", "D) 40 soatdan"],
        "togri": "C) 36 soatdan"
    },
    {
        "savol": "26. Oila kodeksiga ko'ra nikoh qayerda tuziladi?",
        "variantlar": ["A) Faqat mahalla fuqarolar yig'inida", "B) Fuqarolik holati dalolatnomalarini yozish (FHDYO) organlarida", "C) Notarial idoralarda", "D) Sud binosida"],
        "togri": "B) Fuqarolik holati dalolatnomalarini yozish (FHDYO) organlarida"
    },
    {
        "savol": "27. Nikoh tuzish uchun ariza berilgan kundan boshlab qancha vaqt o'tgach nikoh qayd etiladi?",
        "variantlar": ["A) 10 kun o'tgach", "B) 15 kun o'tgach", "C) 1 oy o'tgach", "D) 3 oy o'tgach"],
        "togri": "C) 1 oy o'tgach"
    },
    {
        "savol": "28. Er va xotinning nikoh davomida orttirgan mol-mulki qanday mulk hisoblanadi?",
    "variantlar": ["A) Faqat erning mulki", "B) Kimning nomiga rasmiylashtirilgan bo'lsa, o'shaning mulki", "C) Ularning birgalikdagi umumiy mulki", "D) Davlat mulki"],
        "togri": "C) Ularning birgalikdagi umumiy mulki"
    },
    {
        "savol": "29. Voyaga yetmagan bir nafar bola uchun ota-onadan undiriladigan aliment miqdori ish haqining qancha qismini tashkil etadi?",
        "variantlar": ["A) To'rtdan bir (25%) qismini", "B) Uchdan bir (33%) qismini", "C) Yarmini (50%)", "D) O'ndan bir (10%) qismini"],
        "togri": "A) To'rtdan bir (25%) qismini"
    },
    {
        "savol": "30. Jinoyat kodeksiga ko'ra og'irligi jihatidan jinoyatlar necha turga bo'linadi?",
        "variantlar": ["A) 2 turga", "B) 3 turga", "C) 4 turga", "D) 5 turga"],
        "togri": "C) 4 turga"
    },
    {
        "savol": "31. Zaruriy mudofaa holatida sodir etilgan harakat jinoyat hisoblanadimi?",
        "variantlar": ["A) Ha, har doim jinoyat hisoblanadi", "B) Yo'q, qilmishning jinoiyligini istisno qiluvchi holat hisoblanadi", "C) Faqat ma'muriy jarima solinadi", "D) Sudya xohishiga bog'liq"],
        "togri": "B) Yo'q, qilmishning jinoiyligini istisno qiluvchi holat hisoblanadi"
    },
    {
        "savol": "32. Ma'muriy jazo choralaridan biri bo'lgan ma'muriy qamoqqa olish umumiy qoidaga ko'ra necha sutkagacha muddatga qo'llaniladi?",
        "variantlar": ["A) 3 sutkadan 15 sutkagacha", "B) 1 sutkadan 5 sutkagacha", "C) 10 sutkadan 30 sutkagacha", "D) 60 sutkagacha"],
        "togri": "A) 3 sutkadan 15 sutkagacha"
    },
    {
        "savol": "33. Fuqarolik kodeksiga ko'ra fuqarolarning to'liq muomala layoqati necha yoshdan boshlanadi?",
        "variantlar": ["A) 14 yoshdan", "B) 16 yoshdan", "C) 18 yoshdan", "D) 21 yoshdan"],
        "togri": "C) 18 yoshdan"
    },
    {
        "savol": "34. Vasiyatnoma qanday shaklda tuzilishi va tasdiqlanishi shart?",
        "variantlar": ["A) Og'zaki ravishda guvohlar oldida", "B) Yozma shaklda tuzilib, notarial tartibda tasdiqlanishi shart", "C) Faqat video yozuv orqali", "D) Telefon xabari orqali"],
        "togri": "B) Yozma shaklda tuzilib, notarial tartibda tasdiqlanishi shart"
    },
    {
        "savol": "35. Iste'molchi maqbul sifatli nooziq-ovqat tovarini (masalan, kiyim-kechakni) sotib olingan kundan boshlab necha kun ichida almashtirib olishga haqli?",
        "variantlar": ["A) 3 kun ichida", "B) 7 kun ichida", "C) 10 kun ichida", "D) 30 kun ichida"],
        "togri": "C) 10 kun ichida"
    }
]
#ADMIN_ID = 8311257762 # <--- O'ZINGIZNING TELEGRAM ID RAQAMINGIZNI YOZING

# Foydalanuvchi qaysi savolda turganini bilish uchun
joriy_savol = {}
admin_holati = {}

def asosiy_menyu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("Huquqiy testlar"), types.KeyboardButton("Qonunchilik"))
    markup.add(types.KeyboardButton("Natijalarim"), types.KeyboardButton("Reyting"))
    markup.add(types.KeyboardButton("🤝 Do'stlarni taklif qilish"), types.KeyboardButton("Premium obuna"))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    qismlar = message.text.split()

    if user_id not in foydalanuvchilar_balli:
        foydalanuvchilar_balli[user_id] = {
            "ism": message.from_user.first_name,
            "ball": 0,
            "takliflar": 0
        }
        if len(qismlar) > 1 and qismlar[1].isdigit():
            taklif_qilgan_id = int(qismlar[1])
            if taklif_qilgan_id != user_id and taklif_qilgan_id in foydalanuvchilar_balli:
                foydalanuvchilar_balli[taklif_qilgan_id]["ball"] += 15
                foydalanuvchilar_balli[taklif_qilgan_id]["takliflar"] = foydalanuvchilar_balli[taklif_qilgan_id].get("takliflar", 0) + 1
                try:
                    bot.send_message(
                        taklif_qilgan_id,
                        f"🎉 Tabriklaymiz! Sizning havolangiz orqali {message.from_user.first_name} botga qo'shildi va sizga +15 ball berildi!"
                    )
                except:
                    pass
        bazani_saqlash()

    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! Huquq AI botiga xush kelibsiz!\nKerakli bo'limni tanlang:",
        reply_markup=asosiy_menyu()
    )

@bot.message_handler(commands=['admin'])
def admin_panel(message):
    if message.from_user.id != ADMIN_ID:
        return
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("📊 Statistika"), types.KeyboardButton("📢 Barchaga xabar yuborish"))
    markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
    bot.send_message(message.chat.id, "👨‍💻 Admin panelga xush kelibsiz:", reply_markup=markup)

def savol_yuborish(chat_id, user_id):
    indeks = joriy_savol.get(user_id, 0)
    if indeks < len(testlar):
        savol_data = testlar[indeks]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for v in savol_data["variantlar"]:
            markup.add(types.KeyboardButton(v))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(chat_id, savol_data["savol"], reply_markup=markup)
    else:
        bot.send_message(
            chat_id,
            f"🎉 Barcha testlar tugadi!\nSizning jami ballingiz: {foydalanuvchilar_balli[user_id]['ball']} ball",
            reply_markup=asosiy_menyu()
        )
        joriy_savol[user_id] = 0

@bot.message_handler(content_types=['text'])
def asosiy_handler(message):
    user_id = message.from_user.id
    matn = message.text

    if user_id not in foydalanuvchilar_balli:
        foydalanuvchilar_balli[user_id] = {"ism": message.from_user.first_name, "ball": 0, "takliflar": 0}

    if user_id == ADMIN_ID and admin_holati.get(user_id) == "xabar_kutish":
        admin_holati[user_id] = None
        if matn == "⬅️ Asosiy menyu":
            bot.send_message(message.chat.id, "Xabar yuborish bekor qilindi.", reply_markup=asosiy_menyu())
            return
        yuborildi = 0
        for uid in list(foydalanuvchilar_balli.keys()):
            try:
                bot.send_message(uid, matn)
                yuborildi += 1
            except:
                pass
        bot.send_message(message.chat.id, f"✅ Xabar {yuborildi} ta foydalanuvchiga muvaffaqiyatli yuborildi!", reply_markup=asosiy_menyu())
        return

    if matn == "⬅️ Asosiy menyu":
        admin_holati[user_id] = None
        bot.send_message(message.chat.id, "Asosiy menyu:", reply_markup=asosiy_menyu())

    elif matn == "📊 Statistika" and user_id == ADMIN_ID:
        jami = len(foydalanuvchilar_balli)
        bot.send_message(message.chat.id, f"👥 Botdagi jami obunachilar soni: {jami} nafar\n📝 Mavjud test savollari: {len(testlar)} ta")

    elif matn == "📢 Barchaga xabar yuborish" and user_id == ADMIN_ID:
        admin_holati[user_id] = "xabar_kutish"
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "✍️ Barcha obunachilarga yuboriladigan xabar matnini yozing:", reply_markup=markup)

    elif matn == "Huquqiy testlar":
        joriy_savol[user_id] = 0
        savol_yuborish(message.chat.id, user_id)

    elif matn.startswith(("A)", "B)", "C)", "D)")):
        indeks = joriy_savol.get(user_id, 0)
        if indeks < len(testlar):
            togri_javob = testlar[indeks]["togri"]
            if matn == togri_javob:
                foydalanuvchilar_balli[user_id]["ball"] += 10
                bazani_saqlash()
                bot.send_message(message.chat.id, "✅ To'g'ri! += 10 ball qo'shildi.")
            else:
                bot.send_message(message.chat.id, f"❌ Noto'g'ri! To'g'ri javob: {togri_javob}")
            joriy_savol[user_id] = indeks + 1
            savol_yuborish(message.chat.id, user_id)
    # 2. QONUNCHILIK
    elif matn == "Qonunchilik":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("📜 Konstitutsiya"), types.KeyboardButton("💼 Mehnat kodeksi"))
        markup.add(types.KeyboardButton("⚖️ Jinoyat kodeksi"), types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "Qaysi hujjat haqida ma'lumot kerak?", reply_markup=markup)
    elif matn == "📜 Konstitutsiya":
        bot.send_message(message.chat.id, "📜 O'zbekiston Respublikasi Konstitutsiyasi — davlatning Asosiy qonuni bo'lib, 6 bo'lim, 27 bob va 155 moddadan iborat.")
    elif matn == "💼 Mehnat kodeksi":
        bot.send_message(message.chat.id, "💼 Mehnat kodeksi xodimlar va ish beruvchilar o'rtasidagi mehnat munosabatlarini tartibga soladi.")
    elif matn == "⚖️ Jinoyat kodeksi":
        bot.send_message(message.chat.id, "⚖️ Jinoyat kodeksi qanday ijtimoiy xavfli qilmishlar jinoyat ekanligini va ular uchun jazo choralarini belgilaydi.")

    # 3. NATIJALARIM
    elif matn == "Natijalarim":
        ball = foydalanuvchilar_balli[user_id]["ball"]
        bot.send_message(message.chat.id, f"📊 Sizning to'plagan ballingiz: {ball} ball")

    # 4. REYTING
    elif matn == "Reyting":
        saralangan = sorted(foydalanuvchilar_balli.values(), key=lambda x: x["ball"], reverse=True)
        reyting_matni = "🏆 Top foydalanuvchilar reytingi:\n\n"
        for i, u in enumerate(saralangan[:10], 1):
            reyting_matni += f"{i}. {u['ism']} — {u['ball']} ball\n"
        bot.send_message(message.chat.id, reyting_matni)

    # 5. PREMIUM OBUNA
    elif matn == "Premium obuna":
        bot.send_message(
            message.chat.id,
            "⭐️ Premium obuna imkoniyatlari:\n\n"
            "✅ 500+ huquqiy testlarga cheksiz kirish\n"
            "✅ Barcha kodekslar tahlili\n"
            "✅ Maxsus sertifikat\n\n"
            "💳 Narxi: oyiga 29 000 so'm\n"
            "📩 To'lov uchun karta: '5614681229045640' (Azimov Behruz)\n"
            "To'lov qilganingizdan so'ng, chek rasmini shu yerga yuboring:",
            parse_mode="Markdown"
        )
    elif "taklif qilish" in matn:
        bot_username = bot.get_me().username
        havola = f"https://t.me/{bot_username}?start={user_id}"
        user_data = foydalanuvchilar_balli.get(user_id, 0)
        taklif = user_data.get("takliflar", 0) if isinstance(user_data, dict) else 0
        bot.send_message(
            message.chat.id,
            f"🤝 Do'stlaringizni taklif qiling va har bir do'stingiz uchun +15 ball oling!\n\n"
            f"👥 Siz taklif qilganlar: {taklif} nafar\n\n"
            f"🔗 Sizning shaxsiy havolangiz:\n{havola}"
        )
ADMIN_ID = 8311257762


@bot.message_handler(content_types=['photo'])
def check_qabul_qilish(message):
    bot.send_message(message.chat.id, "✅ Chek qabul qilindi! Admin tekshirib, tez orada Premium obunani faollashtiradi.")
    bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)

    markup = types.InlineKeyboardMarkup()
    btn_ok = types.InlineKeyboardButton("✅ Tasdiqlash", callback_data=f"ok_{message.chat.id}")
    btn_no = types.InlineKeyboardButton("❌ Rad etish", callback_data=f"no_{message.chat.id}")
    markup.add(btn_ok, btn_no)

    bot.send_message(
        ADMIN_ID,
        f"👤 Yangi to'lov cheki!\nFoydalanuvchi ID: {message.chat.id}",
        parse_mode="Markdown",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith(("ok_", "no_")))
def admin_javobi(call):
    action, user_id = call.data.split("_")
    user_id = int(user_id)

    if action == "ok":
        premium_users.add(user_id)
        bazani_saqlash()
        bot.send_message(user_id, "🎉 Tabriklaymiz! Sizning Premium obunangiz muvaffaqiyatli faollashtirildi!")
        bot.edit_message_text(f"✅ Foydalanuvchi ({user_id}) uchun Premium tasdiqlandi!", call.message.chat.id, call.message.message_id, parse_mode="Markdown")
    else:
        bot.send_message(user_id, "❌ Kechirasiz, yuborilgan to'lov cheki tasdiqlanmadi. Ma'lumotlarni tekshirib qayta yuboring.")
        bot.edit_message_text(f"❌ Foydalanuvchi ({user_id}) cheki rad etildi.", call.message.chat.id, call.message.message_id, parse_mode="Markdown")
import os
from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot ishlamoqda!")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), SimpleHandler)
    server.serve_forever()

Thread(target=run_server).start()
bot.infinity_polling(timeout=10,long_polling_timeout=5)