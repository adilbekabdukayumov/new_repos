import telebot
import webbrowser
from configs import TOKEN

bot = telebot.TeleBot(token=TOKEN)

@bot.message_handler(commands=['start'])
def main(message):
    bot.send_message(message.chat.id, f'Привет {message.from_user.first_name}{message.from_user.last_name}')

@bot.message_handler(commands=['help'])
def main(message):
    webbrowser.open('https://world-weather.ru/pogoda/uzbekistan/tashkent/10days/?ysclid=mhvluhe08b266956294')

bot.polling(none_stop=True)
