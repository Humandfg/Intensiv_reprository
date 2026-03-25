import telebot

import keyboards

from lists import greetings
from secret import API_TOKEN

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["start"])
def start_message(message):
	bot.send_message(
		message.chat.id, 
		text = "Есть вопросы?", 
		reply_markup = keyboards.start_keyboard()
	)

@bot.message_handler(commands=["hello"])
def start_message(message):
	bot.send_message(
		message.chat.id, 
		text = "Привет-привет!", 
	)

@bot.message_handler(func=lambda message: any(greeting in message.text.lower() for greeting in greetings))
def say_hello(message):
	bot.send_message(
		message.chat.id, 
		"Привет-привет! Как дела?))",
		reply_markup = keyboards.hru_keyboard()
		)

@bot.message_handler()
def echo_all(message):
	bot.send_message(
		message.chat.id, 
		"Городам нужны деревья. Зелень, зеленочка нужна.")

@bot.callback_query_handler(func=lambda callback: True)
def handle_callback(callback):
	bot.answer_callback_query(callback.id)
	if callback.data == "bad":
		bot.send_message(
			callback.message.chat.id,
			text = f"Это нормально"
		)
	elif callback.data == "good":
		bot.send_message(
			callback.message.chat.id,
			text = "Это хорошо))"
		)

bot.infinity_polling()