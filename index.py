from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TOKEN = "8603103510:AAHldORDpECTZBZI_UwGAK9tKKs-tbJRF_w"

movies = {
    "1": {"title": "Avatar", "file": "videos/avatar.mp4"},
    "2": {"title": "Spider-Man", "file": "videos/test2.mp4"},
    "777": {"title": "Interstellar", "file": "videos/download.mp4"},
}

menu = ReplyKeyboardMarkup(
    [["🎬 Kinolar"]],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    text = f"""
👋 Assalomu alaykum, {user.first_name}!

🎬 Kino botga xush kelibsiz
📩 Kod yozing 
⚡ Yoqimli tomosha!
"""

    await update.message.reply_text(text, reply_markup=menu)

async def movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text == "🎬 Kinolar":
        await update.message.reply_text(
            " https://t.me/kinolar_uzb1l  shu Kanalda siz barcha kino va serialarni topishingiz mumkin "
         
            " 📩 Kodni jonating eng tez usul da siz ga taqdim etamiz."
        )
        return

    if text in movies:
        m = movies[text]

        # ⚡ loading tez
        loading = await update.message.reply_text("⏳ Yuklanmoqda...")

        try:
            # 🎥 video yuborish
            await update.message.reply_video(
                video=open(m["file"], "rb"),
                caption=f"🎬 {m['title']}\n🍿 Tayyor!"
            )
        except Exception as e:
            await update.message.reply_text(f"Xato: {e}")

        await loading.delete()

    else:
        await update.message.reply_text("❌ Kino topilmadi")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, movie))

print("🔥 BOT ISHLAYAPTI...")

app.run_polling()