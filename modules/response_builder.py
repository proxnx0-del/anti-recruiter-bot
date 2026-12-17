from html import escape

def build_response(text_risky: bool, text_score: float,
                   url_results: list[dict]) -> str:
    risky_urls = [u for u in url_results if u["is_risky"]]

    if not text_risky and not risky_urls:
        return "✅ Проверено, явных рисков не обнаружено."

    lines = ["⚠️ <b>Обнаружен риск</b>\n"]

    if text_risky:
        lines.append(f"• Текст: подозрительный (уверенность {text_score:.0%})")
        lines.append("  Возможные признаки: вербовка, мошенничество, агрессия")

    for u in risky_urls:
        lines.append(f"• Ссылка: {escape(u['url'])}")
        lines.append(f"  Риск: {u['risk_score']:.0%}")
        for r in u["reasons"]:
            lines.append(f"    – {escape(r)}")

    lines.append("\n<b>Что делать:</b>")
    lines.append("1. Не переходите по ссылке")
    lines.append("2. Не отвечайте на сообщение")
    lines.append("3. Сообщите администратору")

    return "\n".join(lines)