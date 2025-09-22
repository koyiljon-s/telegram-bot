import telebot
import logging
from config import BOT_TOKEN, LOG_LEVEL
from start_handlers import register_start_handler
from message_handlers import register_message_handler

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Initialize and run the bot"""
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN not found in environment variables")
        return

    bot = telebot.TeleBot(BOT_TOKEN)

    # Register handlers
    register_start_handler(bot)
    register_message_handler(bot)

    logger.info("Bot started successfully")
    bot.infinity_polling()

if __name__ == '__main__':
    main()
