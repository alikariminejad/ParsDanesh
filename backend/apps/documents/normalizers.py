from hazm import Normalizer
import re

def normalize_persian_text(text: str) -> str:
    normalizer = Normalizer()
    text = normalizer.normalize(text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text