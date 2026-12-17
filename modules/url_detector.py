import re
from config import (
    BLACKLIST_PATH, URL_THRESHOLD,
    DANGEROUS_EXTENSIONS, BRAND_KEYWORDS
)

URL_PATTERN = re.compile(r'https?://[^\s]+')

def _load_blacklist() -> set[str]:
    if not BLACKLIST_PATH.exists():
        return set()
    return {
        line.strip().lower()
        for line in BLACKLIST_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }

_BLACKLIST = _load_blacklist()

def check_single_url(url: str) -> dict:
    reasons = []
    risk = 0.0
    low = url.lower()

    if re.match(r'https?://\d+\.\d+\.\d+\.\d+', low):
        reasons.append("Прямой IP-адрес вместо домена")
        risk += 0.4

    if '@' in url:
        reasons.append("URL содержит @ — может скрывать реальную цель")
        risk += 0.3

    domain = re.sub(r'https?://', '', low).split('/')[0]
    if len(domain) > 50:
        reasons.append("Аномально длинный домен")
        risk += 0.2

    for kw in BRAND_KEYWORDS:
        if kw in domain and not domain.endswith(f"{kw}.ru"):
            reasons.append(f"Подозрение на имитацию {kw}")
            risk += 0.3

    if any(low.endswith(ext) for ext in DANGEROUS_EXTENSIONS):
        reasons.append("Ссылка на файл опасного формата")
        risk += 0.5

    if domain in _BLACKLIST:
        reasons.append("Домен в чёрном списке")
        risk += 0.6

    risk = min(risk, 1.0)
    return {
        "url": url,
        "is_risky": risk >= URL_THRESHOLD,
        "risk_score": risk,
        "reasons": reasons,
    }

def check_urls(text: str) -> list[dict]:
    return [check_single_url(u) for u in URL_PATTERN.findall(text)]