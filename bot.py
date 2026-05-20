from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "8798984765:AAGS3DSuLwtZPjAziJqqcCJ60sHUTG83LuY"

# Стартовое сообщение
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("?? О проекте", callback_data="about")],
        [InlineKeyboardButton("?? Цены и планировки", callback_data="prices")],
        [InlineKeyboardButton("?? Сроки сдачи", callback_data="dates")],
        [InlineKeyboardButton("?? Оставить заявку", callback_data="lead")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Привет! Я бот жилого комплекса *Гагарин Сити* ??\n\nЧем могу помочь?",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

# Обработка кнопок
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "about":
        await query.edit_message_text(
            "?? *Гагарин Сити* — апарт-отель в Новосибирске.\n\n"
            "Сдача: Q3 2026\nСтоимость от 10 млн руб.\n\n"
            "Современный комплекс с управляемой арендой и развитой инфраструктурой."
        , parse_mode="Markdown")

    elif query.data == "prices":
        await query.edit_message_text(
            "?? *Цены и планировки*\n\n"
            "Студии — от 10 млн руб.\n"
            "1-комнатные — уточняйте у менеджера\n\n"
            "Для подробной презентации — оставьте заявку ??"
        , parse_mode="Markdown")

    elif query.data == "dates":
        await query.edit_message_text(
            "?? *Сроки сдачи*\n\nПлановая сдача объекта — Q3 2026."
        , parse_mode="Markdown")

    elif query.data == "lead":
        await query.edit_message_text(
            "Напишите ваше имя и номер телефона — менеджер свяжется с вами в течение часа ??"
        )
        context.user_data["awaiting_lead"] = True

# Приём контакта от лида
async def collect_lead(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("awaiting_lead"):
        user = update.message.from_user
        text = update.message.text
        # Сюда можно добавить сохранение в таблицу или пересылку менеджеру
        print(f"Новая заявка: {user.first_name} (@{user.username}) — {text}")
        await update.message.reply_text(
            "? Заявка принята! Менеджер свяжется с вами в ближайшее время."
        )
        context.user_data["awaiting_lead"] = False
    else:
        await update.message.reply_text("Используй /start чтобы начать ??")

app = ApplicationBuilder().token(TOKEN).connect_timeout(30).read_timeout(30).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, collect_lead))

print("Бот запущен...")
app.run_polling()