import telebot

TOKEN = "8581956160:AAHGHe30oIchEZjoo3V6fc0UstsGQHyVFUs"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! ربات آنلاین است و آماده دریافت آهنگ 🎵")

@bot.message_handler(content_types=['audio', 'voice'])
def save_audio(message):
    try:
        file_info = bot.get_file(message.audio.file_id)
        downloaded_file = bot.download_file(file_info.file_path)

        with open("music/" + message.audio.file_name, "wb") as f:
            f.write(downloaded_file)

        bot.reply_to(message, "آهنگ با موفقیت ذخیره شد ✔️")
    except Exception as e:
        bot.reply_to(message, f"خطا ❌ {e}")

bot.infinity_polling()

