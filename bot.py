import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN")
CHANNEL_LINK = "https://t.me/otggbet"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🔥 ПЕРЕЙТИ В КАНАЛ", url=CHANNEL_LINK)]]
    await update.message.reply_text(
        "Добро пожаловать! 🔥\n\nНажми на кнопку ниже, чтобы перейти в канал:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("OTGG_GoBot запущен!")
app.run_polling()
