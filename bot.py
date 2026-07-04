import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.enums import ChatMemberStatus
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from config import (
    BOT_TOKEN,
    CHANNELS,
    VIDEO_FILE,
)

from keyboards import join_keyboard

logging.basicConfig(level=logging.INFO)

bot = Bot(BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    text = (
        "👋 Welcome!\n\n"
        "🎬 Video paane ke liye pehle niche diye gaye 4 channels join karo.\n"
        "Uske baad ✅ Check Join button dabao."
    )

    await message.answer(
        text,
        reply_markup=join_keyboard()
    )


async def is_joined(user_id: int) -> bool:
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)

            if member.status not in (
                ChatMemberStatus.MEMBER,
                ChatMemberStatus.ADMINISTRATOR,
                ChatMemberStatus.OWNER,
            ):
                return False

        except Exception:
            return False

    return True


@dp.callback_query(F.data == "check_join")
async def check_join(callback: CallbackQuery):
    user_id = callback.from_user.id

    ok = await is_joined(user_id)

    if not ok:
        await callback.answer(
            "❌ Pehle sabhi channels join karo.",
            show_alert=True
        )
        return

    try:
        await callback.message.answer_video(
            video=VIDEO_FILE,
            caption="🎉 Thanks! Verification successful.\nEnjoy your video."
        )

        await callback.answer("✅ Verified!")

    except Exception:
        await callback.message.answer(
            "❌ Video nahi mila (Click Support).\nBot folder me video file upload karo."
        )


async def main():
    print("✅ Bot Started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())