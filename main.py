import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

ACTIONS = {
    "бить плеткой": "избил плеткой",
    "связать": "связал",
    "заставить копать": "заставил копать",
    "отпустить с шахты": "отпустил с шахты",
    "закинуть в шахту": "закинул в шахту",
    "дать подзатыльник": "дал подзатыльник"
}

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message

    if not message or not message.reply_to_message or not message.text:
        return

    command = message.text.strip().lower()
    action = ACTIONS.get(command)

    if not action:
        return

    sender = message.from_user
    target = message.reply_to_message.from_user

    if not sender or not target:
        return

    await message.reply_text(
        f"{sender.full_name} {action} {target.full_name}"
    )

def main():
    if not TOKEN:
        raise ValueError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    app.run_polling()

if __name__ == "__main__":
    main()
