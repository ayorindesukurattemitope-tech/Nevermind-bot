import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

app_web = Flask(__name__)

@app_web.route("/")
def home():
    return "Nevermind Bot is alive 🥺🔥"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello 🥺🔥 I be Nevermind Bot!\nI dey online 24/7 now!")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.id == context.bot.id:
            await update.message.reply_text("Thanks for adding me 🥺🔥\nI go welcome everybody wey enter!")
        else:
            name = member.first_name
            await update.message.reply_text(
                f"Welcome {name} 🥺🔥\n"
                f"Welcome to the group!\n"
                f"No scam, no spam, respect everybody 🙏"
            )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    text = update.message.text.lower()
    if "hello" in text or "hi" in text:
        await update.message.reply_text("Hello my guy 🥺🔥 how far?")
    else:
        await update.message.reply_text(f"You talk say: {update.message.text} 🥺")

def main():
    threading.Thread(target=run_web).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
    print("Bot don start for Render...")
    app.run_polling()

if __name__ == "__main__":
    main()
