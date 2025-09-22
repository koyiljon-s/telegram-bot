# flake8: noqa

try:
    from .src.tg-bot import *
except ImportError:
    from src.tg-bot import *
