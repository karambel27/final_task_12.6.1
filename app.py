import telebot
from config import keys, TOKEN
from telebot import types
import webbrowser
from extensions import Convector, APIException

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def start(message):
    text_st = f'''Приветствую <b>{message.from_user.username}</b> '''
    bot.send_message(message.chat.id, text_st, parse_mode='html')
    bot.send_message(message.chat.id, f'''Чтобы начать работу, введите команду в следующем формате:
<имя валюты, цену которую хотите узнать> <имя валюты, 
в которой хотите узнать цену первой валюты> <количество первой валюты>
Пример:
евро рубль 50''')
    bot.reply_to(message,
                 'Увидеть список всех доступных валют: /values'
                 '\nТакже есть команда /buttons, если не хочется писать вручную')


@bot.message_handler(commands=['buttons'])
def buttons(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Перейти на сайт', url='https://www.cryptocompare.com/'))
    global keys
    lst = []

    for i in keys.keys():
        for j in keys:
            if i == j:
                continue
            lst.append(f'{i}/{j}')
        markup.row(types.InlineKeyboardButton(lst[0], callback_data=lst[0]),
                   types.InlineKeyboardButton(lst[1], callback_data=lst[1]))
        lst = []
    bot.send_message(message.chat.id, 'Выберите пару валют', reply_markup=markup)


value = None


@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    global value
    value = call.data.split('/')
    bot.send_message(call.message.chat.id, 'Напишите количество первой валюты')


@bot.message_handler(commands=['values'])
def values(message):
    bot.send_message(message.chat.id, 'Доступные валюты:\nДоллар\nЕвро\nРубль')


@bot.message_handler(commands=['site', 'website'])
def site(message):
    webbrowser.open('https://www.cryptocompare.com/')


@bot.message_handler(content_types=['text'])
def text(message):
    try:
        amount = message.text.strip()
        soobchenie = amount.split()
        global value
        if amount.isdigit() and value is not None:
            base, quete = value
            value = None

        elif len(soobchenie) == 3:
            base = soobchenie[0].capitalize()
            quete = soobchenie[1].capitalize()
            amount = soobchenie[2]

        else:
            raise APIException('Неправильные параметры')
        resolt = Convector.get_price(base, quete, amount)
    except APIException as e:
        bot.reply_to(message, f'Ошибка пользователя\n{e}')

    except Exception as e:
        bot.reply_to(message, f'Не удалось обработать команду\n{e}')

    else:
        bot.send_message(message.chat.id, f'{amount}{keys[base][1]} составляет {resolt}{keys[quete][1]}')


bot.polling(none_stop=True)
