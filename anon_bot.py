
TOKEN = "8387436091:AAH-8QH_TBaxwI90gVL7GPdoS2puiqcHGLE"  # ← اینجا توکن واقعی رباتت را قرار بده
OWNER_ID = 7065236927    # ← اینجا Owner ID خودت را قرار بده

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! ربات آماده است.")

# پاسخ به هر پیام کاربر
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # پیام کاربر برای تو (Owner) ارسال می‌شود
    await context.bot.send_message(chat_id=OWNER_ID, text=f"پیام جدید: {update.message.text}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

# ربات شروع به کار می‌کند
app.run_polling()
