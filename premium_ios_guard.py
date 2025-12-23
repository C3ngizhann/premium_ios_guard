import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

WARNING_TEXT = (
    "❌ Only Telegram Premium users can send messages in this group.\n"
    "Please upgrade to Telegram Premium to participate."
)

async def premium_check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    if not update.message or not user:
        return

    if not user.is_premium:
        try:
            await update.message.delete()
            await context.bot.send_message(chat.id, WARNING_TEXT)
        except:
            pass

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, premium_check))

print("✅ Premium Guard Bot is running 24/7")
app.run_polling()
