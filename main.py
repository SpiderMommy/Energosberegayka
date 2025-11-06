from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
import random
import json

# Клавиатуры для меню
def main_menu_keyboard():
    keyboard = [
        [KeyboardButton("💡 Советы по энергосбережению")],
        [KeyboardButton("🎮 Энерго-викторина"), KeyboardButton("📊 Энерго-калькулятор")],
        [KeyboardButton("🏆 Энерго-челлендж"), KeyboardButton("ℹ️ О проекте")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def quiz_keyboard():
    keyboard = [
        [InlineKeyboardButton("А", callback_data="quiz_a")],
        [InlineKeyboardButton("Б", callback_data="quiz_b")],
        [InlineKeyboardButton("В", callback_data="quiz_c")],
        [InlineKeyboardButton("Г", callback_data="quiz_d")]
    ]
    return InlineKeyboardMarkup(keyboard)

# Данные для викторины
quiz_questions = [
    {
        "question": "Сколько энергии можно сэкономить, выключая свет выходя из комнаты?",
        "options": {
            "A": "5-10%", 
            "B": "10-15%", 
            "C": "15-20%", 
            "D": "20-25%"
        },
        "correct": "B",
        "explanation": "Правильно! Регулярное выключение света экономит 10-15% электроэнергии!"
    },
    {
        "question": "Какая температура в комнате считается оптимальной для энергосбережения зимой?",
        "options": {
            "A": "18-20°C", 
            "B": "22-24°C", 
            "C": "25-27°C", 
            "D": "28-30°C"
        },
        "correct": "A",
        "explanation": "Верно! Температура 18-20°C комфортна и позволяет экономить энергию."
    },
    {
        "question": "Что экономит больше энергии: замена ламп накаливания на светодиодные или выключение приборов из розетки?",
        "options": {
            "A": "Замена ламп", 
            "B": "Выключение из розетки", 
            "C": "Экономят одинаково", 
            "D": "Зависит от сезона"
        },
        "correct": "A",
        "explanation": "Правильно! Светодиодные лампы экономят до 80% энергии на освещении!"
    }
]

# Советы по энергосбережению
energy_tips = [
    "💡 Выключайте свет, когда выходите из комнаты",
    "🔌 Отключайте зарядные устройства из розетки после использования",
    "❄️ Не ставьте горячую еду в холодильник - он будет тратить больше энергии",
    "🖥️ Настройте режим энергосбережения на компьютере и телефоне",
    "♨️ Кипятите в чайнике только нужное количество воды",
    "🪟 Закрывайте окна зимой, чтобы сохранить тепло",
    "👕 Стирайте при полной загрузке и используйте эко-режим",
    "🌞 Используйте естественное освещение днем вместо искусственного",
    "🚰 Экономьте горячую воду - на ее подогрев тратится много энергии",
    "📺 Выключайте телевизор и компьютер полностью, а не в режиме ожидания"
]

# Энерго-челленджи
challenges = [
    {"task": "Сегодня выключай свет во всех комнатах, где никого нет", "points": 10},
    {"task": "Не пользуйся зарядным устройством дольше необходимого", "points": 15},
    {"task": "Расскажи другу о одном способе экономии энергии", "points": 20},
    {"task": "Проверь, все ли окна в доме закрыты плотно", "points": 10},
    {"task": "Используй естественный свет вместо включения ламп", "points": 15}
]

# Хранилище для пользователей (в реальном боте лучше использовать базу данных)
user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /start"""
    user = update.effective_user
    welcome_text = f"""
👋 Привет, {user.first_name}! 

Я - ЭнергоБот! 🏠⚡ 
Я помогу тебе узнать много интересного об энергосбережении и стать супер-героем в сохранении энергии!

Вместе мы научимся:
• Экономить электроэнергию 💡
• Беречь природные ресурсы 🌍
• Снижать вредные выбросы 🌱

Выбери действие из меню ниже 👇
    """
    await update.message.reply_text(welcome_text, reply_markup=main_menu_keyboard())

async def show_tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать советы по энергосбережению"""
    tip = random.choice(energy_tips)
    tips_text = f"""
{tip}

💫 Еще советы:
• Используй энергосберегающие лампы
• Утепляй окна на зиму
• Выбирай технику класса А++ 
• Размораживай холодильник регулярно

Каждый совет помогает природе Беларуси! 🌳
    """
    await update.message.reply_text(tips_text)

async def start_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Начать викторину"""
    user_id = update.effective_user.id
    
    # Инициализируем данные викторины для пользователя
    if user_id not in user_data:
        user_data[user_id] = {"quiz_score": 0, "quiz_current": 0, "total_points": 0}
    
    user_data[user_id]["quiz_current"] = 0
    user_data[user_id]["quiz_score"] = 0
    
    await ask_quiz_question(update, context, user_id)

async def ask_quiz_question(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int):
    """Задать вопрос викторины"""
    current_question = user_data[user_id]["quiz_current"]
    
    if current_question < len(quiz_questions):
        question_data = quiz_questions[current_question]
        
        question_text = f"❓ Вопрос {current_question + 1}:\n\n{question_data['question']}\n\n"
        
        for option, text in question_data["options"].items():
            question_text += f"{option}: {text}\n"
        
        if update.callback_query:
            await update.callback_query.edit_message_text(question_text, reply_markup=quiz_keyboard())
        else:
            await update.message.reply_text(question_text, reply_markup=quiz_keyboard())
    else:
        # Викторина завершена
        score = user_data[user_id]["quiz_score"]
        total = len(quiz_questions)
        user_data[user_id]["total_points"] += score * 10
        
        result_text = f"""
🎉 Викторина завершена!

Твой результат: {score} из {total}

Заработано энерго-очков: {score * 10} ⭐

Общий счет: {user_data[user_id]['total_points']} очков

Продолжай учиться экономить энергию! 💚
        """
        if update.callback_query:
            await update.callback_query.edit_message_text(result_text)
        else:
            await update.message.reply_text(result_text)

async def handle_quiz_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка ответа на вопрос викторины"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    answer = query.data.replace("quiz_", "")
    
    current_question = user_data[user_id]["quiz_current"]
    question_data = quiz_questions[current_question]
    
    if answer == question_data["correct"]:
        user_data[user_id]["quiz_score"] += 1
        result_text = f"✅ Правильно!\n\n{question_data['explanation']}"
    else:
        correct_answer = question_data["options"][question_data["correct"]]
        result_text = f"❌ Не совсем...\n\nПравильный ответ: {question_data['correct']} - {correct_answer}\n\n{question_data['explanation']}"
    
    await query.edit_message_text(result_text)
    
    # Переход к следующему вопросу
    user_data[user_id]["quiz_current"] += 1
    await ask_quiz_question(update, context, user_id)

async def energy_calculator(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Энерго-калькулятор"""
    calculator_text = """
📊 Энерго-калькулятор

Вот что ты можешь посчитать:

💡 Лампочка (60Вт) за 5 часов = 0.3 кВт·ч
🖥️ Компьютер за 3 часа = 0.6 кВт·ч  
📺 Телевизор за 4 часа = 0.4 кВт·ч
❄️ Холодильник за 1 день = 1.5 кВт·ч

💰 Пример экономии:
Замена 5 ламп накаливания на светодиодные экономит около 1500 кВт·ч в год!

Это как посадить 10 деревьев! 🌳
    """
    await update.message.reply_text(calculator_text)

async def energy_challenge(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Энерго-челлендж"""
    challenge = random.choice(challenges)
    
    user_id = update.effective_user.id
    if user_id not in user_data:
        user_data[user_id] = {"total_points": 0}
    
    challenge_text = f"""
🏆 Энерго-челлендж дня!

Задание: {challenge['task']}

Награда: {challenge['points']} энерго-очков ⭐

Выполни задание и возвращайся за новым! 

Твой общий счет: {user_data[user_id]['total_points']} очков
    """
    await update.message.reply_text(challenge_text)

async def about_project(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """О проекте"""
    about_text = """
ℹ️ Об энергосбережении в Беларуси

🇧🇾 Беларусь активно развивает энергосберегающие технологии!

🎯 Наши цели:
• Снизить потребление энергии
• Сохранить природу
• Развивать зеленую энергетику

💧 Факты:
• В Беларуси работает солнечные и ветровые электростанции
• Школьники участвуют в проектах по энергосбережению
• Каждый может внести свой вклад!

📚 Узнай больше на сайтах:
• energo.gov.by
• minpriroda.gov.by
• edu.gov.by

Вместе мы сделаем Беларусь greener! 💚
    """
    await update.message.reply_text(about_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка текстовых сообщений"""
    text = update.message.text
    
    if text == "💡 Советы по энергосбережению":
        await show_tips(update, context)
    elif text == "🎮 Энерго-викторина":
        await start_quiz(update, context)
    elif text == "📊 Энерго-калькулятор":
        await energy_calculator(update, context)
    elif text == "🏆 Энерго-челлендж":
        await energy_challenge(update, context)
    elif text == "ℹ️ О проекте":
        await about_project(update, context)
    else:
        await update.message.reply_text(
            "Используй меню для навигации! Выбери действие ниже 👇",
            reply_markup=main_menu_keyboard()
        )

async def energy_facts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /facts - интересные факты"""
    facts = [
        "⚡ Знаешь ли ты, что Беларусь экономит энергию, как целый город?",
        "🌍 Энергосбережение помогает бороться с изменением климата!",
        "💡 Светодиодные лампы служат в 25 раз дольше обычных!",
        "🏠 Утепленный дом экономит до 30% тепловой энергии!",
        "🚲 1 сэкономленный кВт·ч = 4 км на велосипеде вместо машины!",
        "🌳 Экономя энергию, ты спасаешь деревья!"
    ]
    
    fact = random.choice(facts)
    await update.message.reply_text(f"📚 Факт об энергосбережении:\n\n{fact}")

def main():
    """Запуск бота"""
    application = Application.builder().token("8569999660:AAHc0XKpxERuEPF08OX-x59T539QrV6rxIc").build()
    
    # Обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("facts", energy_facts))
    application.add_handler(CommandHandler("quiz", start_quiz))
    application.add_handler(CommandHandler("challenge", energy_challenge))
    application.add_handler(CommandHandler("tips", show_tips))
    
    # Обработчики сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Обработчики callback (викторина)
    application.add_handler(CallbackQueryHandler(handle_quiz_answer, pattern="^quiz_"))
    
    print("Бот запущен! 🤖")
    application.run_polling()

if __name__ == "__main__":
    main()
