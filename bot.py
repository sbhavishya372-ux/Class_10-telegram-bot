from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, MessageHandler, Filters, CallbackContext

TOKEN = "8296803890:AAH5GHykK1iDvy9AEaw2US6kNJnQAlMX8AI"
ADMIN_ID = 123456789

quiz_data = {
    "q1": {
        "question": "What is the value of √144?",
        "options": ["10", "11", "12", "13"],
        "answer": "12"
    }
}

def start(update: Update, context: CallbackContext):
    buttons = [
        [InlineKeyboardButton("📘 Maths", callback_data="maths")],
        [InlineKeyboardButton("🔬 Science", callback_data="science")],
        [InlineKeyboardButton("📝 Quiz", callback_data="quiz")],
        [InlineKeyboardButton("📄 Sample Papers", callback_data="sample")]
    ]
    update.message.reply_text(
        "📚 Class 10 Smart Study Bot\nSelect Option:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )

def buttons(update: Update, context: CallbackContext):
    q = update.callback_query
    q.answer()

    if q.data == "maths":
        q.message.reply_text(
            "📘 Maths Chapters:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Real Numbers", callback_data="real")],
                [InlineKeyboardButton("Polynomials", callback_data="poly")]
            ])
        )

    elif q.data == "real":
        q.message.reply_document(open("pdf/maths_real_numbers.pdf", "rb"))

    elif q.data == "poly":
        q.message.reply_document(open("pdf/maths_polynomials.pdf", "rb"))

    elif q.data == "science":
        q.message.reply_text(
            "🔬 Science:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Physics", callback_data="phy")],
                [InlineKeyboardButton("Chemistry", callback_data="chem")],
                [InlineKeyboardButton("Biology", callback_data="bio")]
            ])
        )

    elif q.data == "phy":
        q.message.reply_document(open("pdf/science_physics.pdf", "rb"))

    elif q.data == "chem":
        q.message.reply_document(open("pdf/science_chemistry.pdf", "rb"))

    elif q.data == "bio":
        q.message.reply_document(open("pdf/science_biology.pdf", "rb"))

    elif q.data == "quiz":
        q.message.reply_text(
            quiz_data["q1"]["question"],
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton(opt, callback_data=f"ans_{opt}")]
                for opt in quiz_data["q1"]["options"]
            ])
        )

    elif q.data.startswith("ans_"):
        user_ans = q.data.replace("ans_", "")
        if user_ans == quiz_data["q1"]["answer"]:
            q.message.reply_text("✅ Correct Answer!")
        else:
            q.message.reply_text("❌ Wrong! Correct Answer: 12")

    elif q.data == "sample":
        q.message.reply_text("📄 Sample Papers Coming Soon")

def admin_upload(update: Update, context: CallbackContext):
    if update.message.from_user.id == ADMIN_ID:
        file = update.message.document
        file.get_file().download("pdf/" + file.file_name)
        update.message.reply_text("✅ PDF Uploaded Successfully")
    else:
        update.message.reply_text("❌ You are not admin")

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(buttons))
    dp.add_handler(MessageHandler(Filters.document, admin_upload))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
