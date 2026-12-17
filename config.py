import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).parent

# ========== Telegram ==========
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN не задан. Создайте .env с BOT_TOKEN=...")

# ========== VK ==========
VK_TOKEN = os.getenv("VK_TOKEN")
VK_SECRET = os.getenv("VK_SECRET")
VK_CONFIRMATION = os.getenv("VK_CONFIRMATION")
VK_GROUP_ID = int(os.getenv("VK_GROUP_ID", "0"))
VK_API_VERSION = "5.199"

# ========== Пороги ==========
TEXT_THRESHOLD = 0.92
URL_THRESHOLD = 0.75

# ========== Пути ==========
BLACKLIST_PATH = BASE_DIR / "data" / "blacklist.txt"
TEST_MESSAGES_PATH = BASE_DIR / "data" / "samples" / "test_messages.json"
MODELS_DIR = BASE_DIR / "models"

# ========== Модель текста ==========
TEXT_MODEL_ID = "apanc/russian-sensitive-topics"

# ========== Правила URL ==========
DANGEROUS_EXTENSIONS = (".exe", ".apk", ".mamont")
BRAND_KEYWORDS = ("gosuslugi", "sberbank", "vtb", "mail", "yandex", "nalog")