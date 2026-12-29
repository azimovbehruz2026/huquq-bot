elif "taklif qilish" in matn:
        bot_username = bot.get_me().username
        havola = f"https://t.me{bot_username}?start={user_id}"
        user_data = foydalanuvchilar_balli.get(user_id, {})
        taklif = user_data.get("takliflar", 0) if isinstance(user_data, dict) else 0

        ulashish_matni = urllib.parse.quote(
            "⚖️ Huquq fanidan Milliy sertifikat va OTM imtihonlariga tayyorlanayapsizmi?\n"
            "Testlar ishlang, Konstitutsiya moddalarini o'rganing va reytingda bellashing!"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "📤 Do'stlarga ulashish",
                url=f"https://t.me{havola}&text={ulashish_matni}"
            )
        )

        bot.send_message(
            message.chat.id,
            f"🤝 Do'stlarni taklif qilish dasturi\n\n"
            f"Har bir taklif qilingan do'stingiz uchun sizga +15 ball beriladi!\n\n"
            f"👥 Siz taklif qilganlar: {taklif} nafar\n"
            f"🔗 Shaxsiy havolangiz:\n{havola}",
            parse_mode="Markdown",
            reply_markup=markup
        )
