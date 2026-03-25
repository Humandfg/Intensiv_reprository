import telebot
from telebot import types

def start_keyboard():
	keybord = types.ReplyKeyboardMarkup(resize_keyboard=True)

	keybord.add(
		types.KeyboardButton(text = "👋 Привет"),
		types.KeyboardButton(text = "Отправь книгу")
	)

	return keybord

def hru_keyboard():
	keyboard = types.InlineKeyboardMarkup()

	keyboard.add(
		types.InlineKeyboardButton(
			text = "Хорошо :D",
			callback_data="good"
			),
		types.InlineKeyboardButton(
			text = "Плохо :(",
			callback_data="bad"
			)
	)

	return keyboard