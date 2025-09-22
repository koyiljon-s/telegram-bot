import telebot
from database import save_user, save_chat
import logging

logger = logging.getLogger(__name__)

def register_start_handler(bot):
    @bot.message_handler(commands=['start', 'hello'])
    def handle_start(message):
        user = message.from_user
        chat = message.chat

        try:
            # Save user and chat
            save_user(user.id, user.username, user.first_name)
            save_chat(chat.id, chat.type, chat.title or f"Chat with {user.first_name}")

            bot.reply_to(message,
                f"Hello {user.first_name}! 🎉\n"
                f"I'm your friendly input collector bot.\n"
                f"Send me any message and I'll save it to the database!"
            )

        except Exception as e:
            logger.error(f"Error in start handler: {e}")
            bot.reply_to(message, "Hello! I'm your friendly bot (database unavailable)")


