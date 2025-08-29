from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, CallbackContext

# Замени 'YOUR_BOT_TOKEN' на твой реальный токен от @BotFather
TOKEN = '7993469706:AAFiGsvrgKHJmVVfHWg9Qi-dBeXGD8epKgY'

# Главное меню
def start(update: Update, context: CallbackContext):
    keyboard = [
        [InlineKeyboardButton("BlueMze Bluestacks", callback_data='bluestacks')],
        [InlineKeyboardButton("BlueMze Config", callback_data='config')],
        [InlineKeyboardButton("BlueMze Customization", callback_data='customization')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text('Привет! Выбери программу для скачивания:', reply_markup=reply_markup)

# Обработчик нажатия кнопки
def button_handler(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    if query.data == 'bluestacks':
        keyboard = [[
            InlineKeyboardButton("Скачать", url="https://drive.google.com/file/d/1Mji_KmDfrwdmMUP_r9uG9sagD0pPBEc7/view?usp=drive_link"),
            InlineKeyboardButton("Назад", callback_data='back')
        ]]
    elif query.data == 'config':
        keyboard = [[
            InlineKeyboardButton("Скачать", url="https://drive.google.com/file/d/1Wo0zKiqGpKR8V51iJB_NkcG2AVj_K0y5/view?usp=drive_link"),
            InlineKeyboardButton("Назад", callback_data='back')
        ]]
    elif query.data == 'customization':
        keyboard = [[
            InlineKeyboardButton("Скачать", url="https://drive.google.com/file/d/1Bd-zhVWYo-NEriu30Y6crYtxfgEaknML/view?usp=drive_link"),
            InlineKeyboardButton("Назад", callback_data='back')
        ]]
    else:  # Назад
        keyboard = [
            [InlineKeyboardButton("BlueMze Bluestacks", callback_data='bluestacks')],
            [InlineKeyboardButton("BlueMze Config", callback_data='config')],
            [InlineKeyboardButton("BlueMze Customization", callback_data='customization')]
        ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    query.edit_message_text(text="Выберите действие:", reply_markup=reply_markup)
# Запуск бота
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button_handler))

    updater.start_polling()
    print("Бот запущен!")
    updater.idle()

if __name__ == '__main__':
    main()
