"""
Домашнее задание №1

Использование библиотек: ephem

* Установите модуль ephem
* Добавьте в бота команду /planet, которая будет принимать на вход
  название планеты на английском, например /planet Mars
* В функции-обработчике команды из update.message.text получите
  название планеты (подсказка: используйте .split())
* При помощи условного оператора if и ephem.constellation научите
  бота отвечать, в каком созвездии сегодня находится планета.

"""
import logging
import ephem
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

logging.basicConfig(format='%(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO,
                    filename='bot.log')

def greet_user(update, context):
    text = 'Вызван /start'
    print(text)
    update.message.reply_text(text)


def planet(update, context):
    try:
        planet_name = update.message.text.split()[1].capitalize()

    except IndexError:
        update.message.reply_text("Укажите название планеты(Например: /planet Mars)")
        return

    date = ephem.now()

    try:
        planet_obj = getattr(ephem, planet_name)(date)
    except AttributeError:
        update.message.reply_text(f"Планета: {planet_name} - не найдена!!!!")
        return

    constellation = ephem.constellation(planet_obj)
    update.message.reply_text(f"Планета: {planet_name}, находится в созвездии - {constellation[1]}.")

def talk_to_me(update, context):
    user_text = update.message.text
    print(user_text)
    update.message.reply_text(text)


def main():
    mybot = Updater("8069980855:AAEOjGccflXkWTteecqHSxlg7N_SzUfaoNA", use_context=True)

    dp = mybot.dispatcher

    dp.add_handler(CommandHandler("start", greet_user))
    dp.add_handler(CommandHandler("planet", planet))
    dp.add_handler(MessageHandler(Filters.text, talk_to_me))


    mybot.start_polling()
    mybot.idle()


if __name__ == "__main__":
    main()
