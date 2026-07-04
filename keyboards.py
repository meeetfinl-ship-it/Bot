from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import CHANNELS, SUPPORT_USERNAME


def join_keyboard():
    buttons = []

    for i, channel in enumerate(CHANNELS, start=1):
        buttons.append([
            InlineKeyboardButton(
                text=f"📢 Join Channel {i}",
                url=f"https://t.me/{channel.replace('@', '')}"
            )
        ])

    buttons.append([
        InlineKeyboardButton(
            text="✅ Check Join",
            callback_data="pehle join krle bhai 🌚"
        )
    ])

    buttons.append([
        InlineKeyboardButton(
            text="🆘 Support",
            url=f"https://t.me/{SUPPORT_USERNAME.replace('@', '')}"
        )
    ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)