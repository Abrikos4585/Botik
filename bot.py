import telebot
from telebot import types  # для создания кнопок

# 1. ВСТАВЬТЕ ТОКЕН ОТ @BotFather
TOKEN = '8166539884:AAHu82zj8vb40zISVM-cFn-z5O8AbgZNaQI'
bot = telebot.TeleBot(TOKEN)

# 2. Обработчик команды /start и /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    # Создаём встроенную клавиатуру (кнопки под строкой ввода)
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_website = types.InlineKeyboardButton('🌐 Мой сайт', url='https://example.com')
    btn_poll = types.InlineKeyboardButton('📊 Создать опрос', callback_data='create_poll')
    btn_help = types.InlineKeyboardButton('❓ Помощь', callback_data='help')
    markup.add(btn_website, btn_poll, btn_help)

    # Отправляем приветственное сообщение с кнопками
    bot.send_message(
        message.chat.id,
        f"Привет, *{message.from_user.first_name}*! 👋\n"
        "Я твой новый бот. Вот что я умею:\n"
        "• Отвечать на команды /start и /help\n"
        "• Повторять твои сообщения\n"
        "• Реагировать на нажатия кнопок\n\n"
        "Попробуй написать мне что-нибудь!",
        parse_mode='Markdown',
        reply_markup=markup
    )

# 3. Обработчик нажатий на инлайн-кнопки
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    if call.data == 'create_poll':
        bot.answer_callback_query(call.id, 'Опрос скоро появится!')
        # Здесь можно отправить настоящий опрос
        bot.send_message(call.message.chat.id, "Функция опроса в разработке 🛠")
    elif call.data == 'help':
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "Нажми /start, чтобы увидеть меню снова.")

# 4. Обработчик текстовых сообщений (эхо-бот)
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    # Простой ответ на любое текстовое сообщение
    if message.text.lower() == 'привет':
        bot.reply_to(message, f"И тебе привет, {message.from_user.first_name}! 😊")
    elif message.text.lower() == 'пока':
        bot.reply_to(message, "До встречи! Возвращайся скорее!")
    else:
        # Эхо-ответ с небольшим изменением
        bot.reply_to(message, f"Вы написали: *{message.text}*", parse_mode='Markdown')

# 5. Запуск бота
if __name__ == '__main__':
    print("Бот запущен и работает...")
    bot.polling(none_stop=True)  # бот будет перезапускаться при ошибках