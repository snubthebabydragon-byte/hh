import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler,
    filters, ContextTypes
)

# --- Bot Config ---
BOT_TOKEN = '8453601608:AAFBRfTB3nErIpSyC2teEoR3NJ0HK05d7oQ'
WELCOME_IMAGE = 'Moderator Snub Welcome.png'
BAN_IMAGE = 'Moderator Snub Ban.png'

# --- Logging ---
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# --- Welcome New Members ---
async def welcome_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        welcome_text = (
            "🎉 Welcome to Snub HQ!\n"
            "You made it through the door — impressive.\n\n"
            "Moderator Snub is watching.\n"
            "So keep it chill, follow the vibe, and for the love of crypto... don’t embarrass yourself on day one.\n\n"
            "Enjoy your stay, or pretend you are.\n"
            "– Moderator Snub"
        )
        await context.bot.send_photo(chat_id=update.effective_chat.id, photo=open(WELCOME_IMAGE, 'rb'))
        await context.bot.send_message(chat_id=update.effective_chat.id, text=welcome_text)

# --- Ban Notification ---
async def ban_notify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        await context.bot.send_photo(chat_id=update.effective_chat.id, photo=open(BAN_IMAGE, 'rb'))
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=(
                "🚫 You’ve been banned by Moderator Snub.\n\n"
                "Snub really tried to give you the benefit of the doubt…\n"
                "But hey — not everyone is cut out for this server.\n\n"
                "We wish you the best of luck finding a community that appreciates... whatever that was.\n\n"
                "– Moderator Snub"
            )
        )
        await context.bot.ban_chat_member(chat_id=update.effective_chat.id, user_id=update.message.reply_to_message.from_user.id)
    else:
        await update.message.reply_text("Reply to the user you want to ban.")

# --- Slash Commands ---
async def x_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "This is the official Snub X (Twitter):\n"
        "🔗 https://x.com/Snub_Coin\n\n"
        "Follow for updates, memes, and mild chaos.\n"
        "– Moderator Snub"
    )

async def insta_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "This is the official Snub Instagram:\n"
        "🔗 https://www.instagram.com/snubthebabydragon\n\n"
        "Follow for updates, art, and whatever Snub decides to post.\n"
        "– Moderator Snub"
    )

async def ca_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Snub Contract Address (/ca):\n"
        "Not live yet. Stay tuned — Snub hasn’t dropped.\n\n"
        "⚠️ Don’t trust random links or fake tokens.\n"
        "This command will be updated with the real CA when it’s officially live.\n\n"
        "– Moderator Snub"
    )

async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🐉 Who is Snub? (/about)\n\n"
        "In the ashes of rugged coins and broken promises, a spark ignited… and from it hatched Snub — a baby dragon with golden horns, pixel wings, and a chip on his shoulder.\n\n"
        "Born deep in the Lo-Fi Caves of Solana, Snub grew up watching chart crashes, Discord meltdowns, and influencers vanish like smoke. He didn't cry. He coped — by becoming a coin himself.\n\n"
        "Snub isn’t here to lead a project. He *is* the project.\n"
        "No dev team. No VC backing. Just vibes, memes, and the stubborn will of a baby dragon with something to prove.\n\n"
        "$SNUB is the token. Snub is the underdog.\n"
        "And this time, the dragon bites back. 🔥"
    )

# --- Main ---
if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Handlers
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_member))
    app.add_handler(CommandHandler("x", x_command))
    app.add_handler(CommandHandler("insta", insta_command))
    app.add_handler(CommandHandler("ca", ca_command))
    app.add_handler(CommandHandler("about", about_command))
    app.add_handler(CommandHandler("ban", ban_notify))  # Use: reply to a user, then /ban

    print("🤖 Snub Bot is now online.")
    app.run_polling()
