from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)
from telegram.ext import (
    Updater,
    CommandHandler,
    CallbackContext
)

TOKEN = "8073325181:AAHNMUa8RHZ4c_SlhWnkuBPPkjNZ1ry0nKo"
WEB_APP_URL = "https://giant-switching-forty-around.trycloudflare.com/"

def start(update: Update, context: CallbackContext):
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                text="🚀 Web App ochish",
                web_app=WebAppInfo(url=WEB_APP_URL)
            )
        ]
    ])

    update.message.reply_text(
        "Assalomu alaykum!\n👇 Web App’ni ochish uchun tugmani bosing",
        reply_markup=keyboard
    )

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()