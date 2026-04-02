from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8720441498:AAH63raw8fkbUyuQoqcCNXQD9jfHcld5HAU"

LINKS = [
"https://t.me/QUATRAMODOFFICIAL",
"https://t.me/QM_ALL_FILE",
"https://t.me/+Hz3CVLahghlNzg1",
"https://t.me/+LDvax9SI-4szODg1"
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
buttons = []

for link in LINKS:  
    buttons.append([  
        InlineKeyboardButton("🔗 JOIN CHANNEL", url=link)  
    ])  

buttons.append([InlineKeyboardButton("✅ VERIFY", callback_data="verify")])  

await update.message.reply_text(  
    "✨ PLEASE JOIN ALL CHANNELS BELOW:\n\nAFTER JOINING, CLICK VERIFY BUTTON.",  
    reply_markup=InlineKeyboardMarkup(buttons)  
)

async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
query = update.callback_query

await query.answer()  

await query.message.reply_text(  
    "✅ VERIFY SUCCESSFUL!\n\n"  
    "PLEASE JOIN THE CHANNEL AND KEEP YOUR REWARDS\n"  
    "https://t.me/+Hz3CVLahghlNzg1"  
)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(verify, pattern="verify"))

app.run_polling()
