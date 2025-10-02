import telebot
from gtts import gTTS
import os

import os

TOKEN = os.environ.get("BOT_TOKEN")  # токен берём из переменных окружения
bot = telebot.TeleBot(TOKEN)

def say(text, filename="voice.mp3"):
    tts = gTTS(text=text, lang="ru")  # язык русский, можно "en" для английского
    tts.save(filename)
    return filename

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Отправь мне текст, и я озвучу его.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    filename = say(message.text)
    audio = open(filename, 'rb')
    bot.send_voice(message.chat.id, audio)
    audio.close()
    os.remove(filename)

bot.polling()
