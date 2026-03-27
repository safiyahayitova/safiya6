import telebot

TOKEN = "8069423183:AAEhdCQo13Ig-5BaEyRsTHssmMDlu6wqVV4"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Salom! Bot ishlayapti 🚀")

bot.polling()
