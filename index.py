from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

TOKEN = "8421061495:AAGRhv59xGBDg7nMm2_J1DfZkxmL2nILSOM"

def start(update, context):
    update.message.reply_text("Hello!")

def handle_message(update, context):
    text = update.message.text.lower()

    if text == "name":
        update.message.reply_text("ARYAN")
    else:
        update.message.reply_text("I am active!")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text, handle_message))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
