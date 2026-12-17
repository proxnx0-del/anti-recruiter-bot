from fastapi import FastAPI, Request
from vkx import CallbackListener, CallbackServer
from vkx.models import CallbackEventType, MessageNewCallbackEvent

from config import VK_GROUP_ID, VK_SECRET, VK_CONFIRMATION
from modules.text_classifier import classify_text
from modules.url_detector import check_urls
from modules.response_builder import build_response
from modules.vk_sender import send_vk_message

app = FastAPI()

server = CallbackServer(
    group_id=VK_GROUP_ID,
    secret=VK_SECRET,
    confirmation_code=VK_CONFIRMATION,
)
listener = CallbackListener([server])


@app.post("/vk/callback")
async def vk_callback(request: Request):
    body = await request.json()
    print("BODY:", body)

    # 1. Confirmation обрабатываем напрямую, до listener
    if body.get("type") == "confirmation":
        print("CONFIRMATION ->", VK_CONFIRMATION)
        return VK_CONFIRMATION

    # 2. Проверка secret (если VK его прислал)
    if VK_SECRET and body.get("secret") != VK_SECRET:
        print("SECRET MISMATCH")
        return "ok"

    # 3. Остальные события — через listener
    event = listener.handle(body)
    print("EVENT:", event)

    if event is None:
        return "ok"

    if isinstance(event, MessageNewCallbackEvent):
        text = event.object.message.text or ""
        peer_id = event.object.message.peer_id
        if text.strip():
            text_risky, text_score = classify_text(text)
            url_results = check_urls(text)
            answer = build_response(text_risky, text_score, url_results)
            await send_vk_message(peer_id, answer)

    return "ok"