import aiohttp
from config import VK_TOKEN, VK_API_VERSION

VK_API_URL = "https://api.vk.com/method/messages.send"

async def send_vk_message(peer_id: int, message: str) -> dict:
    """Отправляет сообщение в VK через messages.send."""
    payload = {
        "access_token": VK_TOKEN,
        "v": VK_API_VERSION,
        "peer_id": peer_id,
        "message": message,
        "random_id": 0,
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(VK_API_URL, data=payload) as resp:
            return await resp.json()