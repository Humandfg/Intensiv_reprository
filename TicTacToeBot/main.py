import telebot

from secrets import API_TOKEN

bot = telebot.TeleBot(API_TOKEN)

bot.infinity_polling()