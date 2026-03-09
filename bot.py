import telebot
from telebot import types

# Bot tokeningizni @BotFather'dan olib bu yerga qo'ying
API_TOKEN = '8752650068:AAEkmHnjH7yITvAte-3DF7Alidaz4ltEI4o'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("🌐 Web-saytlar")
    item2 = types.KeyboardButton("🤖 Telegram Botlar")
    item3 = types.KeyboardButton("💰 Narxlar")
    item4 = types.KeyboardButton("👨‍💻 Bog'lanish")
    markup.add(item1, item2, item3, item4)
    
    bot.send_message(message.chat.id, f"Salom! Men Ulug'bek. 👨‍💻\nSizga sifatli web-sayt va botlar yasab beraman. Nima xizmat kerak?", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def bot_message(message):
    if message.chat.type == 'private':
        if message.text == "🌐 Web-saytlar":
            bot.send_message(message.chat.id, "Men zamonaviy, telefon va kompyuterga moslangan Landing Page va vizitka saytlar yarataman.")
        elif message.text == "🤖 Telegram Botlar":
            bot.send_message(message.chat.id, "Mijozlar bilan gaplashadigan, menyuli va qulay botlar qurib beraman.")
        elif message.text == "💰 Narxlar":
            bot.send_message(message.chat.id, "💵 Kichik loyihalar: 150.000 so'm\n💎 Murakkabroq ishlar: 450.000 so'mdan boshlanadi.")
        elif message.text == "👨‍💻 Bog'lanish":
            markup = types.InlineKeyboardMarkup()
            btn = types.InlineKeyboardButton("Loyiha haqida yozish ✍️", url="https://t.me/webdev_22")
            markup.add(btn)
            bot.send_message(message.chat.id, "Savollaringiz bo'lsa, quyidagi tugmani bosib menga yozing:", reply_markup=markup)

bot.polling(none_stop=True)