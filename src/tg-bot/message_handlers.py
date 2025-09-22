import telebot
from database import save_user, save_chat, save_user_input, save_user_response
import logging

logger = logging.getLogger(__name__)

def register_message_handler(bot):
    @bot.message_handler(func=lambda message: True)
    def handle_message(message):
        user = message.from_user
        chat = message.chat

        try:
            # Auto-register user and chat
            save_user(user.id, user.username, user.first_name)
            save_chat(chat.id, chat.type, chat.title or f"Chat with {user.first_name}")

            # Save user input
            input_id = save_user_input(user.id, chat.id, message.text)

            # Create bot response
            #response_text = f"✅ Saved: '{message.text}' (ID: {input_id})"
            #save_user_response(user.id, chat.id, input_id, response_text)

            #bot.reply_to(message, response_text)

        except Exception as e:
            logger.error(f"Error in message handler: {e}")
            bot.reply_to(message, f"Echo: {message.text}")
