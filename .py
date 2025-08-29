import telebot

bot = telebot.TeleBot('8221018576:AAEfd5rfj5h-OTNpPINRHowin7IDKXRmTHU')

@bot.message_handler(['start', 'help'])
def start(msg:telebot.types.Message):
    bot.reply_to(msg, 'https://t.me/amadores_vazados_2')

bot.infinity_polling()
