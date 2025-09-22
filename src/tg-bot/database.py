import psycopg2
from config import DB_CONFIG
import logging

logger = logging.getLogger(__name__)

def get_db_connection():
    """Create database connection"""
    try:
        return psycopg2.connect(**DB_CONFIG)
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        raise

def save_user(user_id, username, first_name):
    """Save or update user in database"""
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (user_id, username, first_name)
            VALUES (%s, %s, %s)
            ON CONFLICT (user_id) DO UPDATE SET
                username = EXCLUDED.username,
                first_name = EXCLUDED.first_name
        """, (user_id, username, first_name))

        conn.commit()
        logger.info(f"User {user_id} saved successfully")

    except Exception as e:
        logger.error(f"Failed to save user {user_id}: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def save_chat(chat_id, chat_type, chat_name):
    """Save or update chat in database"""
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO chats (chat_id, chat_type, chat_name)
            VALUES (%s, %s, %s)
            ON CONFLICT (chat_id) DO UPDATE SET
                chat_type = EXCLUDED.chat_type,
                chat_name = EXCLUDED.chat_name
        """, (chat_id, chat_type, chat_name))

        conn.commit()
        logger.info(f"Chat {chat_id} saved successfully")

    except Exception as e:
        logger.error(f"Failed to save chat {chat_id}: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def save_user_input(user_id, chat_id, input_text):
    """Save user input and return input_id"""
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT COALESCE(MAX(input_id), 0) + 1 FROM user_inputs")
        input_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO user_inputs (input_id, user_id, chat_id, input_text)
            VALUES (%s, %s, %s, %s)
        """, (input_id, user_id, chat_id, input_text))

        conn.commit()
        logger.info(f"User input saved with ID: {input_id}")
        return input_id

    except Exception as e:
        logger.error(f"Failed to save user input: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def save_user_response(user_id, chat_id, reply_to_input_id, response_text):
    """Save user response"""
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT COALESCE(MAX(response_id), 0) + 1 FROM user_responses")
        response_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO user_responses (response_id, user_id, chat_id, reply_to_input_id, response_text)
            VALUES (%s, %s, %s, %s, %s)
        """, (response_id, user_id, chat_id, reply_to_input_id, response_text))

        conn.commit()
        logger.info(f"User response saved with ID: {response_id}")
        return response_id

    except Exception as e:
        logger.error(f"Failed to save user response: {e}")
        raise
    finally:
        cursor.close()
        conn.close()
