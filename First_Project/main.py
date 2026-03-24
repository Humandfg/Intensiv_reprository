import telebot
from telebot import types

from lists import greetings

bot = telebot.TeleBot("8711860651:AAGOsuMhhbb5V5TQ-SX-MaKSahCPFXssUkk")

def start_keyboard():
	keybord = types.ReplyKeyboardMarkup(resize_keyboard=True)

	keybord.add(
		types.KeyboardButton(text = "👋 Привет"),
		types.KeyboardButton(text = "Отправь книгу")
	)

	return keybord

@bot.message_handler(commands=["start"])
def start_message(message):
	bot.send_message(
		message.chat.id, 
		text = "Есть вопросы?", 
		reply_markup = start_keyboard()
	)

@bot.message_handler(commands=["hello"])
def send_welcome(message):
	bot.send_message(
		message.chat.id,
		"Привет-привет!"
		)

@bot.message_handler(func=lambda message: any(greeting in message.text.lower() for greeting in greetings))
def say_hello(message):
	bot.send_message(
		message.chat.id, 
		"Привет-привет!"
		)

@bot.message_handler()
def echo_all(message):
	bot.send_message(
		message.chat.id, 
		"Городам нужны деревья. Зелень, зеленочка нужна.")

bot.infinity_polling()