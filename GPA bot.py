from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
from dotenv import load_dotenv
import os

load_dotenv()

subjects = {}
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! Let's calculate your GPA!")
    await update.message.reply_text(
        "Writedown your subjects (one in a time) in format:\n"
        "Name|grade (in percents)|credits\n"
        "Example: Discrete Math|80|6\n"
        "Push 'Enter' button\n"
        "English|75.5|10\n"
        "and so on")
    
async def add_subjects(update: Update, context: ContextTypes.DEFAULT_TYPE):
    parts = update.message.text.split("|")
    if len(parts) < 3:
        await update.message.reply_text("Format is not correct")
        return
    name, grade, credits = parts[0], float(parts[1]), int(parts[2])
    if grade >= 95 and grade <= 100:
        grade = 4.0
    elif grade >= 90 and grade < 95:
        grade = 3.67
    elif grade >= 85 and grade < 90:
        grade = 3.33
    elif grade >= 80 and grade < 85:
        grade = 3.0
    elif grade >= 75 and grade < 80:
        grade = 2.67
    elif grade >= 70 and grade < 75:
        grade = 2.33
    elif grade >= 65 and grade < 70:
        grade = 2.0
    elif grade >= 60 and grade < 65:
        grade = 1.67
    elif grade >= 55 and grade < 60:
        grade = 1.33
    elif grade >= 50 and grade < 55:
        grade = 1.0
    else:
        grade = 0
    user_id = update.effective_user.id
    subjects.setdefault(user_id, []).append((name, grade, credits))
    await update.message.reply_text(f"Added:{name} - {grade}, {credits} credits")

async def calculating(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    data = subjects.get(user_id, [])
    if not data:
        await update.message.reply_text(f"There is no any data, write subjects")
        return
    total = sum(g * c for _, g, c in data)
    credits = sum(c for _, _, c in data)
    gpa = total / credits
    subjects[user_id] = []
    await update.message.reply_text(f"Your GPA is {gpa:.2f}")

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("calculation", calculating))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, add_subjects))
app.run_polling()
