import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import asyncio
import aiohttp
from config import VK_TOKEN, VK_API_VERSION, VK_GROUP_ID

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get(
            "https://api.vk.com/method/users.get",
            params={"access_token": VK_TOKEN, "v": VK_API_VERSION},
        ) as resp:
            data = await resp.json()
            print("users.get:", data)

        async with session.get(
            "https://api.vk.com/method/groups.getById",
            params={
                "access_token": VK_TOKEN,
                "v": VK_API_VERSION,
                "group_id": VK_GROUP_ID,
            },
        ) as resp:
            data = await resp.json()
            print("groups.getById:", data)

if __name__ == "__main__":
    asyncio.run(main())