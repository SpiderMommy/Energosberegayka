# Energosberegayka


python-telegram-bot==20.7
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
import random

# Данные бота - советы, факты, квизы
ENERGY_TIPS = [
    "💡 Выключай свет, когда выходишь из комнаты!",
    "❄️ Холодильник не любит стоять рядом с батареей - он тратит больше энергии",
    "🖥️ Не оставляй компьютер в спящем режиме на ночь - полностью выключай",
    "🔌 Зарядное устройство в розетке без телефона тоже потребляет энергию!",
    "♨️ Кипяти только нужное количество воды в чайнике",
    "🌞 Используй естественное освещение - садись ближе к окну",
    "👕 Стирай одежду при полной загрузке стиральной машины",
    "🚿 Принимай душ быстрее - экономь воду и энергию на ее нагрев",
    "🚪 Закрывай дверь в комнате, чтобы не отапливать коридор",
    "📚 Делай уроки при дневном свете - сохрани зрение и электроэнергию"
]

ENERGY_FACTS = [
    "🔋 Знаешь ли ты? Одна невыключенная лампочка за год может потратить столько энергии, сколько нужно для работы телевизора 100 часов!",
    "🌳 Экономя энергию, ты спасаешь деревья! Для производства электричества часто сжигают уголь, что вредит природе",
    "💧 Протекающий кран за сутки может потерять до 100 литров воды!",
    "☀️ Солнечные батареи могут обеспечивать энергией целую школу!",
    "🚲 Энергии, потраченной на 10 минут игры на компьютере, хватило бы для 30 минут езды на велосипеде!"
]

QUIZ_QUESTIONS = [
    {
        "question": "Что нужно сделать с телевизором, когда уходишь из дома?",
        "options": ["Оставить включенным", "Поставить на паузу", "Полностью выключить из розетки"],
        "correct": 2
    },
    {
        "question": "Как правильно использовать стиральную машину?",
        "options": ["Стирать по одной вещи", "Ждать полную загрузку", "Стирать на максимальной температуре"],
        "correct": 1
    },
    {
        "question": "Что экономит больше энергии?",
        "options": ["Лампа накаливания", "Светодиодная лампа", "Они одинаковые"],
        "correct": 1
    },
    {
        "question": "Когда нужно закрывать окна?",
        "options": ["Когда работает отопление", "Всегда", "Только ночью"],
        "correct": 0
    }
]

class EnergySavingBot:
    def __init__(self):
        self.user_scores = {}  # Храним баллы пользователей

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Команда /start"""
        user = update.effective_user
        welcome_text = f"""
⚡ Привет, {user.first_name}! 🌍

Я бот-помощник по энергосбережению! 
Помогу тебе стать супер-героем в сохранении энергии!

Что я умею:
💡 /tips - Полезные советы по экономии энергии
📚 /facts - Интересные факты об энергии
🎮 /quiz - Проверить знания в викторине
💪 /challenge - Ежедневные задания
🏆 /score - Узнать свой рейтинг
🔍 /checkup - Проверить, насколько ты экономен

Давай вместе беречь нашу планету! 🌱
        """
        
        keyboard = [
            ["💡 Советы", "📚 Факты"],
            ["🎮 Викторина", "💪 Задания"],
            ["🏆 Мой рейтинг", "🔍 Проверка"]
        ]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        
        await update.message.reply_text(welcome_text, reply_markup=reply_markup)

    async def tips(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Случайный совет по энергосбережению"""
        tip = random.choice(ENERGY_TIPS)
        await update.message.reply_text(f"⚡ Совет дня:\n\n{tip}")

    async def facts(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Интересный факт об энергии"""
        fact = random.choice(ENERGY_FACTS)
        await update.message.reply_text(f"📚 Знаешь ли ты?\n\n{fact}")

    async def quiz(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Начать викторину"""
        question_data = random.choice(QUIZ_QUESTIONS)
        keyboard = []
        
        for i, option in enumerate(question_data["options"]):
            keyboard.append([InlineKeyboardButton(option, callback_data=f"quiz_{i}")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            f"🎮 ВИКТОРИНА:\n\n{question_data['question']}",
            reply_markup=reply_markup
        )
        # Сохраняем правильный ответ в контексте
        context.user_data["correct_answer"] = question_data["correct"]

    async def quiz_answer(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработка ответа на викторину"""
        query = update.callback_query
        await query.answer()
        
        user_answer = int(query.data.split("_")[1])
        correct_answer = context.user_data.get("correct_answer", 0)
        user_id = query.from_user.id
        
        # Инициализируем счетчик пользователя
        if user_id not in self.user_scores:
            self.user_scores[user_id] = 0
        
        if user_answer == correct_answer:
            self.user_scores[user_id] += 5
            await query.edit_message_text(
                "✅ Правильно! Ты молодец! +5 баллов 🌟\n\n"
                "Ты хорошо знаешь, как экономить энергию!"
            )
        else:
            await query.edit_message_text(
                "❌ Не совсем верно. Но не расстраивайся!\n\n"
                "Продолжай учиться экономить энергию! "
                "Используй /tips для полезных советов."
            )

    async def challenge(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Ежедневные задания"""
        challenges = [
            "🔌 Выключи все неиспользуемые приборы из розеток сегодня",
            "💡 Ходи по квартире и выключай свет в пустых комнатах",
            "🚰 Проверь, не течет ли кран на кухне или в ванной",
            "📚 Сделай уроки при дневном свете у окна",
            "❄️ Расскажи родителям о правильном размещении холодильника"
        ]
        
        challenge = random.choice(challenges)
        await update.message.reply_text(
            f"💪 СЕГОДНЯШНЕЕ ЗАДАНИЕ:\n\n{challenge}\n\n"
            "Выполни его и возвращайся за новым завтра! 🌟"
        )

    async def score(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Показать рейтинг пользователя"""
        user_id = update.effective_user.id
        score = self.user_scores.get(user_id, 0)
        
        if score == 0:
            message = "🎯 У тебя еще нет баллов. Поучаствуй в викторине /quiz!"
        elif score < 10:
            message = f"🌱 Ты новичок в энергосбережении! У тебя {score} баллов"
        elif score < 25:
            message = f"🌟 Ты уже много знаешь! У тебя {score} баллов"
        else:
            message = f"🏆 Ты настоящий эксперт по энергосбережению! {score} баллов!"
        
        await update.message.reply_text(message)

    async def checkup(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Проверка знаний пользователя"""
        questions = [
            "1. Ты всегда выключаешь свет, когда выходишь из комнаты?",
            "2. Ты выключаешь компьютер из розетки на ночь?",
            "3. Ты закрываешь дверь в комнату, когда работает отопление?",
            "4. Ты используешь естественный свет для учебы?",
            "5. Ты напоминаешь родителям об экономии энергии?"
        ]
        
        checkup_text = "🔍 ПРОВЕРЬ СЕБЯ:\n\nОтветь ДА или НЕТ на эти вопросы:\n\n" + "\n".join(questions)
        
        await update.message.reply_text(
            checkup_text + "\n\nЕсли на большинство вопросов ты ответил ДА - "
            "ты отлично экономишь энергию! Если НЕТ - используй /tips для улучшения!"
        )

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработка текстовых сообщений из меню"""
        text = update.message.text
        
        if text == "💡 Советы":
            await self.tips(update, context)
        elif text == "📚 Факты":
            await self.facts(update, context)
        elif text == "🎮 Викторина":
            await self.quiz(update, context)
        elif text == "💪 Задания":
            await self.challenge(update, context)
        elif text == "🏆 Мой рейтинг":
            await self.score(update, context)
        elif text == "🔍 Проверка":
            await self.checkup(update, context)
        else:
            await update.message.reply_text(
                "Используй кнопки меню или команды для навигации! "
                "Напиши /start для просмотра всех возможностей."
            )

def main():
    """Запуск бота"""
    application = Application.builder().token("8569999660:AAHc0XKpxERuEPF08OX-x59T539QrV6rxIc").build()
    
    bot = telebot.TeleBot('8569999660:AAHc0XKpxERuEPF08OX-x59T539QrV6rxIc')
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", bot.start))
    application.add_handler(CommandHandler("tips", bot.tips))
    application.add_handler(CommandHandler("facts", bot.facts))
    application.add_handler(CommandHandler("quiz", bot.quiz))
    application.add_handler(CommandHandler("challenge", bot.challenge))
    application.add_handler(CommandHandler("score", bot.score))
    application.add_handler(CommandHandler("checkup", bot.checkup))
    
    # Обработчик инлайн-кнопок (викторина)
    application.add_handler(CallbackQueryHandler(bot.quiz_answer, pattern="^quiz_"))
    
    # Обработчик текстовых сообщений (меню)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, bot.handle_message))
    
    print("Бот 'Энергосберегайка' запущен! ⚡")
    application.run_polling()

if __name__ == "__main__":
    main()
