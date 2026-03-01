import telebot
from telebot import types
import random

token = "Вставь сюда свой токен от BotFather"
bot = telebot.TeleBot(token)

# Список эко-советов
eco_tips = [
    "Покупай меньше вещей — отдавай предпочтение качеству, а не количеству.",
    "Используй многоразовую бутылку для воды вместо пластиковых.",
    "Выключай воду, когда чистишь зубы.",
    "Сортируй мусор — это просто и важно.",
    "Не покупай продукты в лишней упаковке.",
    "Носи с собой шопер, чтобы не брать пакеты в магазине.",
    "Сдавай батарейки и лампочки в специальные пункты.",
    "Экономь электричество — выключай свет, когда уходишь.",
]

# Список фактов
eco_facts = [
    "Пластик разлагается до 500 лет.",
    "Каждый год в океан попадает около 8 миллионов тонн пластика.",
    "Переработка одной тонны бумаги спасает 17 деревьев.",
    "Стекло можно перерабатывать бесконечно без потери качества.",
    "Одна батарейка загрязняет 20 квадратных метров почвы.",
    "В мире ежегодно используется 5 триллионов пластиковых пакетов.",
    "Производство алюминия из вторсырья требует на 95% меньше энергии, чем из руды.",
]

# Список пугающих фактов (ссылки на новости)
news = [
    "https://dzen.ru/a/Yezp5WbK0hMwksj3",
    "https://www.rbc.ru/life/news/66c30cfd9a79470da0d501aa",
    "https://lenta.ru/articles/2023/02/19/future",
    "https://privet-rostov.ru/rus/122832-zemlja-sgorit-v-nesterpimoj-zhare-stali-izvestny-predskazanija-vangi-na-2026-god.html",
    "https://dzen.ru/a/Yezp5WbK0hMwksj3",
    "https://www.forbes.ru/sustainability/554664-kataklizmy-i-vymiranie-vidov-s-kakimi-riskami-stolknetsa-celovecestvo-k-2036-godu",
    "https://www.dk.ru/news/237160609"
]

recycle_info = {
    "пластиковая бутылка": "Пластиковые бутылки выбрасывай в контейнер для пластика (обычно жёлтый). "
                            "Перед выбросом сожми бутылку, чтобы уменьшить объём. "
                            "Пластик разлагается сотни лет, но его можно переработать!",
    "стеклянная бутылка": "Стекло выбрасывай в контейнер для стекла (зелёный или синий). "
                           "Банки и бутылки можно сдавать целиком, не разбивая. "
                           "Стекло перерабатывается бесконечно без потери качества.",
    "батарейка": "Батарейки нельзя выбрасывать в обычное мусорное ведро! Они содержат тяжёлые металлы. "
                 "Сдавай их в специальные пункты приёма (например, в магазинах электроники). "
                 "Одна батарейка загрязняет 20 кв. метров почвы.",
    "бумага": "Бумагу и картон выбрасывай в контейнер для бумаги (синий). "
              "Использованную бумагу можно сдавать в макулатуру. "
              "Переработка 1 тонны бумаги спасает 17 деревьев.",
    "пищевые отходы": "Органические отходы (очистки, остатки еды) лучше компостировать. "
                      "Если компоста нет, выбрасывай в обычный мусор, но старайся не смешивать с другими отходами.",
    "алюминиевая банка": "Алюминий — ценный вторсырьё. Бросай в контейнер для металла. "
                         "Переработка одной банки экономит энергию, которой хватило бы на 3 часа работы телевизора.",
    "полиэтиленовый пакет": "Пакеты можно сдавать в переработку в специальных пунктах (обычно они есть в крупных супермаркетах). "
                            "Старайся использовать многоразовые сумки!",
}

# ---------- Inline-клавиатуры ----------
def get_main_inline_keyboard():
    """Главная inline-клавиатура с основными действиями."""
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    btn_tip = types.InlineKeyboardButton("💚 Совет", callback_data="tip")
    btn_fact = types.InlineKeyboardButton("🌍 Факт", callback_data="fact")
    btn_news = types.InlineKeyboardButton("📰 Новость", callback_data="news")
    btn_recycle = types.InlineKeyboardButton("♻️ Сортировка", callback_data="recycle_menu")
    keyboard.add(btn_tip, btn_fact, btn_news, btn_recycle)
    return keyboard

def get_recycle_inline_keyboard():
    """Inline-клавиатура для выбора категории отходов."""
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    btn_plastic = types.InlineKeyboardButton("Пластик", callback_data="recycle_plastic")
    btn_glass = types.InlineKeyboardButton("Стекло", callback_data="recycle_glass")
    btn_battery = types.InlineKeyboardButton("Батарейки", callback_data="recycle_battery")
    btn_paper = types.InlineKeyboardButton("Бумага", callback_data="recycle_paper")
    btn_aluminum = types.InlineKeyboardButton("Алюминий", callback_data="recycle_aluminum")
    btn_back = types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
    keyboard.add(btn_plastic, btn_glass, btn_battery, btn_paper, btn_aluminum, btn_back)
    return keyboard

# ---------- Команды ----------
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        """
🤖 Добро пожаловать в экологического бота! 🌱
Я помогу тебе разобраться, как правильно утилизировать отходы и сделать жизнь экологичнее.

Доступные команды:
/start или /help — показать это сообщение
/news - новости об экологии
/recycle [предмет] — узнать, как утилизировать предмет
/tips — получить случайный эко-совет
/facts — узнать интересный факт об экологии

Также ты можешь просто написать название предмета (например, "батарейка").

Используй кнопки ниже для быстрого доступа:
        """,
        reply_markup=get_main_inline_keyboard()
    )

@bot.message_handler(commands=['tips'])
def send_tip(message):
    tip = random.choice(eco_tips)
    bot.send_message(message.chat.id, f"💚 Эко-совет: {tip}")

@bot.message_handler(commands=['facts'])
def send_fact(message):
    fact = random.choice(eco_facts)
    bot.send_message(message.chat.id, f"🌍 Факт: {fact}")

@bot.message_handler(commands=['news'])
def send_news(message):
    new_url = random.choice(news)
    # Можно отправить ссылку как текст или как кнопку
    keyboard = types.InlineKeyboardMarkup()
    btn_url = types.InlineKeyboardButton("Перейти к новости", url=new_url)
    keyboard.add(btn_url)
    bot.send_message(message.chat.id, "Вот интересная статья по экологии:", reply_markup=keyboard)

@bot.message_handler(commands=['recycle'])
def handle_recycle_command(message):
    try:
        item = message.text.split(maxsplit=1)[1].lower()
        response = recycle_info.get(item, "Извини, я пока не знаю, как утилизировать этот предмет. Попробуй написать по-другому или выбери из списка на клавиатуре.")
        bot.reply_to(message, response)
    except IndexError:
        bot.reply_to(message, "Пожалуйста, укажи предмет после команды, например: /recycle бутылка")

# ---------- Обработчик inline-кнопок ----------
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == "tip":
        tip = random.choice(eco_tips)
        bot.send_message(call.message.chat.id, f"💚 Эко-совет: {tip}")
    elif call.data == "fact":
        fact = random.choice(eco_facts)
        bot.send_message(call.message.chat.id, f"🌍 Факт: {fact}")
    elif call.data == "news":
        new_url = random.choice(news)
        # Отправляем ссылку с кнопкой
        keyboard = types.InlineKeyboardMarkup()
        btn_url = types.InlineKeyboardButton("Перейти к новости", url=new_url)
        keyboard.add(btn_url)
        bot.send_message(call.message.chat.id, "Вот интересная статья по экологии:", reply_markup=keyboard)
    elif call.data == "recycle_menu":
        # Показываем меню выбора категории (новое сообщение)
        bot.send_message(call.message.chat.id, "Выбери тип отходов:", reply_markup=get_recycle_inline_keyboard())
    elif call.data.startswith("recycle_"):
        # Обработка выбора конкретной категории
        waste_type = call.data.replace("recycle_", "")
        mapping = {
            "plastic": "пластиковая бутылка",
            "glass": "стеклянная бутылка",
            "battery": "батарейка",
            "paper": "бумага",
            "aluminum": "алюминиевая банка"
        }
        key = mapping.get(waste_type)
        if key and key in recycle_info:
            bot.send_message(call.message.chat.id, recycle_info[key])
        else:
            bot.send_message(call.message.chat.id, "Информация пока не добавлена.")
    elif call.data == "back_to_main":
        # Возвращаемся в главное меню (редактируем текущее сообщение)
        bot.edit_message_text(
            "Главное меню:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=get_main_inline_keyboard()
        )
    # Обязательно отвечаем на callback, чтобы убрать "часики"
    bot.answer_callback_query(call.id)

# ---------- Обработка обычных текстовых сообщений ----------
@bot.message_handler(func=lambda message: True)
def handle_text(message):
    text = message.text.lower().strip()
    # Ищем введённый текст в ключах recycle_info
    found = False
    for key in recycle_info:
        if key in text or text in key:
            bot.reply_to(message, recycle_info[key])
            found = True
            break
    if not found:
        bot.reply_to(message, "Извини, я не знаю, как утилизировать этот предмет. Попробуй выбрать категорию на клавиатуре или написать точнее.")

# Запуск бота
print("Бот запущен...")
bot.infinity_polling()
