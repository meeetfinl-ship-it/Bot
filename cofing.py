import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

CHANNELS = [
    os.getenv("CHANNEL_1"),
    os.getenv("CHANNEL_2"),
    os.getenv("CHANNEL_3"),
    os.getenv("CHANNEL_4"),
]

SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME")

VIDEO_FILE = os.getenv("VIDEO_FILE", "video.mp4")

ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))