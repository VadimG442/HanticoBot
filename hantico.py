import telebot
from telebot import types

bot = telebot.TeleBot('5517564657:AAGJTydlQ1uuD6jJSOPg3i3V65ycHtwbsZ8')

@bot.message_handler(commands=['start']) 

def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Русский", callback_data="lang_next")
    btn2 = types.InlineKeyboardButton("English", callback_data="lang_next")
    btn3 = types.InlineKeyboardButton("Кыргызча", callback_data="lang_next")
    btn4 = types.InlineKeyboardButton("O'zbek", callback_data="lang_next")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, "Выберите язык:\nChoose language:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def go_to_auth(call):
    if call.data == "lang_next" or call.data == "back" or call.data == "to_auth":
        auth_menu(call.message)
    if call.data == "about":
        about(call.message)
    if call.data == "login" or call.data == "logout":
        choose_profile(call.message)
    if call.data == "go" or call.data == "to_profile":
        profile(call.message)
    if call.data == "change":
        changes(call.message)
    if call.data == "manager_call" or call.data == "back_to_connect":
        connect_us(call.message)
    if call.data == "write":
        write_msg(call.message)
    if call.data == "call":
        call_msg(call.message)
    if call.data == "request_call":
        request_msg(call.message)
    if call.data == "balance":
        balance(call.message)
    if call.data == "stats":
        stats(call.message)

def auth_menu(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn2 = types.InlineKeyboardButton("Зарегестрироваться", callback_data="login")
    btn1 = types.InlineKeyboardButton("О нас", callback_data="about")
    btn3 = types.InlineKeyboardButton("Войти", callback_data="login")
    markup.add(btn1, btn2, btn3)
    bot.edit_message_text("Выберите действие:", message.chat.id, message.message_id, reply_markup=markup)

def about(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Назад", callback_data="back")
    markup.add(btn1)
    bot.edit_message_text("Мы сертифицированный партнёр яндекс, с нами Вы спокойны за свой доход!", message.chat.id, message.message_id, reply_markup=markup)

def choose_profile(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("Курьер", callback_data="go")
    btn2 = types.InlineKeyboardButton("Водитель такси", callback_data="go")
    btn3 = types.InlineKeyboardButton("Выйти из учетной записи", callback_data="to_auth")
    markup.add(btn1, btn2, btn3)
    bot.edit_message_text("Выберите профиль:", message.chat.id, message.message_id, reply_markup=markup)
    
def profile(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Cменить данные", callback_data="change")
    btn2 = types.InlineKeyboardButton("Связь с оператором", callback_data="manager_call")
    btn3 = types.InlineKeyboardButton("База знаний", callback_data="knowledge")
    btn4 = types.InlineKeyboardButton("Баланс", callback_data="balance")
    btn5 = types.InlineKeyboardButton("Статистика", callback_data="stats")
    btn6 = types.InlineKeyboardButton("Мои документы", callback_data="docs")
    btn7 = types.InlineKeyboardButton("Сменить язык", callback_data="#")
    btn8 = types.InlineKeyboardButton("Выйти", callback_data="logout")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8)
    bot.edit_message_text("Добро пожаловать, Руслан!", message.chat.id, message.message_id, reply_markup=markup)

def connect_us(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("Написать", callback_data="write")
    btn2 = types.InlineKeyboardButton("Позвонить", callback_data="call")
    btn3 = types.InlineKeyboardButton("Оставить заявку на звонок", callback_data="request_call")
    btn4 = types.InlineKeyboardButton("Назад", callback_data="to_profile")
    markup.add(btn1, btn2, btn3, btn4)
    bot.edit_message_text("Выберите способ связи:", message.chat.id, message.message_id, reply_markup=markup)

def write_msg(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Назад", callback_data="back_to_connect")
    markup.add(btn1)
    bot.edit_message_text("Оператор скоро свяжется с Вами! Опишите свою проблему:", message.chat.id, message.message_id, reply_markup=markup)

def call_msg(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Назад", callback_data="back_to_connect")
    markup.add(btn1)
    bot.edit_message_text("Ожидайте звонка! Кратко опишите свою проблему:", message.chat.id, message.message_id, reply_markup=markup)

def request_msg(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Назад", callback_data="back_to_connect")
    markup.add(btn1)
    bot.edit_message_text("Ожидайте звонка от оператора в течении часа!", message.chat.id, message.message_id, reply_markup=markup)

def changes(message): 
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("Сменить авто", callback_data="#")
    btn2 = types.InlineKeyboardButton("Выбрать тариф", callback_data="#")
    btn3 = types.InlineKeyboardButton("Добавить/убрать детское кресло/бустер", callback_data="#")
    btn4 = types.InlineKeyboardButton("Установить лимит (нал/безнал)", callback_data="#")
    btn5 = types.InlineKeyboardButton("Смена номера телефона", callback_data="#")
    btn6 = types.InlineKeyboardButton("Добавить/убрать брендинг/лайтбокс", callback_data="#")
    btn7 = types.InlineKeyboardButton("Смена ФИО, ВУ", callback_data="#")
    btn8 = types.InlineKeyboardButton("Смена тарифа парка", callback_data="#")
    btn9 = types.InlineKeyboardButton("Назад", callback_data="to_profile")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9)
    bot.edit_message_text("Что вы хотите сделать?", message.chat.id, message.message_id, reply_markup=markup)

def balance(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("Что такое реферальный баланс?", callback_data="#")
    btn2 = types.InlineKeyboardButton("Назад", callback_data="to_profile")
    markup.add(btn1, btn2)
    bot.edit_message_text("Баланс Яндекс Про: 3415р" \
    "Реферальный баланс: 0р", message.chat.id, message.message_id, reply_markup=markup)

def stats(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("Статистика заработка за сегодня", callback_data="#")
    btn2 = types.InlineKeyboardButton("Статистика заказов за сегодня", callback_data="#")
    btn3 = types.InlineKeyboardButton("Назад", callback_data="to_profile")
    markup.add(btn1, btn2, btn3)
    bot.edit_message_text("Что вы хотите узнать?", message.chat.id, message.message_id, reply_markup=markup)

@bot.message_handler(func=lambda message: True, content_types=["text", "photo", "sticker", "video", "audio"])
def block_messages(message):
    bot.delete_message(message.chat.id, message.message_id)

bot.remove_webhook()
bot.polling(none_stop = True)