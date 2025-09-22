# Telegram Input Collector Bot

A Telegram bot that collects and stores user messages in a PostgreSQL database.

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your credentials
4. Set up PostgreSQL database with the required tables
5. Run: `python src/bot.py`

## Features

- Collects user messages
- Stores user and chat information
- Tracks message responses
- Comprehensive logging
