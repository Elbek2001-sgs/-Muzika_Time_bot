import telebot
import requests

# Bot tokenini shu yerga yoz (o'zingning tokeningni qo'y)
BOT_TOKEN = "BU_YERGA_TOKENNI_YOZ"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "🎵 Salom! Men musiqa topuvchi botman.\nMenga qo‘shiq nomini yozing 🎶")

@bot.message_handler(func=lambda message: True)
def find_music(message):
    query = message.text
    bot.reply_to(message, "🔍 Musiqa qidirilmoqda...")

    try:
        url = f"https://api.lyrics.ovh/suggest/{query}"
        res = requests.get(url).json()
        if 'data' in res and len(res['data']) > 0:
            song = res['data'][0]
            title = song['title']
            artist = song['artist']['name']
            link = song['link']
            preview = song['preview']
            text = f"🎧 *{title}* — *{artist}*\n[To‘liq tinglash]({link})"
            bot.send_message(message.chat.id, text, parse_mode="Markdown")
            if preview:
                bot.send_audio(message.chat.id, preview)
        else:
            bot.reply_to(message, "❌ Musiqa topilmadi, boshqacha nom yozib ko‘ring.")
    except Exception as e:
        bot.reply_to(message, "⚠️ Xatolik yuz berdi, keyinroq urinib ko‘ring.")

bot.infinity_polling()
