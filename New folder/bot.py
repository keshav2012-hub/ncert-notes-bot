import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8293808499:AAGaDozfVxEskrPKHQIkKzaqCLKHmHNs7Nc"

bot = telebot.TeleBot(TOKEN)

# ------------------- START MESSAGE -------------------
@bot.message_handler(commands=['start'])
def start(message):
    menu = ReplyKeyboardMarkup(resize_keyboard=True)
    menu.add("📘 Geography", "📗 History")
    menu.add("📙 Civics", "📕 Economics")
    menu.add("📄 All PDFs")

    bot.send_message(
        message.chat.id,
        "👋 Welcome to *NCERT Class 9 Notes Bot!*\n\n"
        "Select a subject below:",
        reply_markup=menu,
        parse_mode="Markdown"
    )

# ------------------- SUBJECT HANDLERS -------------------
@bot.message_handler(func=lambda m: m.text == "📘 Geography")
def geo(message):
    send_pdf_list(message.chat.id, "Geography")

@bot.message_handler(func=lambda m: m.text == "📗 History")
def his(message):
    send_pdf_list(message.chat.id, "History")

@bot.message_handler(func=lambda m: m.text == "📙 Civics")
def civics(message):
    send_pdf_list(message.chat.id, "Civics")

@bot.message_handler(func=lambda m: m.text == "📕 Economics")
def eco(message):
    send_pdf_list(message.chat.id, "Economics")

@bot.message_handler(func=lambda m: m.text == "📄 All PDFs")
def allpdf(message):
    send_pdf_list(message.chat.id, "all")

# -------- FUNCTION TO SEND PDFs FROM FOLDER ----------
import os

def send_pdf_list(chat_id, subject):
    folder = f"pdfs/{subject}"

    if subject == "all":
        folder = "pdfs"

    if not os.path.exists(folder):
        bot.send_message(chat_id, "❌ No notes found yet. Upload PDFs first.")
        return

    files = os.listdir(folder)

    if len(files) == 0:
        bot.send_message(chat_id, "❌ No PDFs available.")
        return

    for file in files:
        if file.endswith(".pdf"):
            pdf_path = os.path.join(folder, file)
            pdf = open(pdf_path, "rb")
            bot.send_document(chat_id, pdf)

print("Bot running...")
bot.infinity_polling()
