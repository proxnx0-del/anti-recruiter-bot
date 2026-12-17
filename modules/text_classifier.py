from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
from config import TEXT_MODEL_ID, TEXT_THRESHOLD

_tokenizer = None
_model = None

def _load():
    global _tokenizer, _model
    if _model is None:
        _tokenizer = AutoTokenizer.from_pretrained(TEXT_MODEL_ID)
        _model = AutoModelForSequenceClassification.from_pretrained(
            TEXT_MODEL_ID, num_labels=2
        )
        _model.eval()

def classify_text(text: str) -> tuple[bool, float]:
    """Возвращает (рискованно?, уверенность риска)."""
    _load()
    inputs = _tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    with torch.inference_mode():
        logits = _model(**inputs).logits
        probs = torch.softmax(logits, dim=-1)[0]
    risk = float(probs[1])
    return risk >= TEXT_THRESHOLD, risk