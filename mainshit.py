from telethon import TelegramClient, events

# ===== Replace these =====
API_ID = 29568441   # Use your own API ID from https://my.telegram.org
API_HASH = "b32ec0fb66d22da6f77d355fbace4f2a"  # Use your own API hash
BOT_TOKEN = "8448856746:AAHqoxzNgfrwSMlKiFLHpmnCbXyN6dj-LYM"

WELCOME_MSG = (
    "Hi 👋, welcome to *KustX Support*!\n\n"
    "We’re *real humans* on this side — no bots replying to your issues.\n"
    "Feel free to ask your questions or share any problem you're facing,\n"
    "and we'll assist you as quickly as possible."
)

# --- Create bot client ---
bot = TelegramClient('kustx_support_bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# --- Handle /start ---
@bot.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    await event.respond(WELCOME_MSG, parse_mode='markdown')

# --- Optional: log all messages ---
@bot.on(events.NewMessage)
async def all_messages_handler(event):
    print(f"Message from {event.sender_id}: {event.text}")

print("Bot is running with long polling...")
bot.run_until_disconnected()

