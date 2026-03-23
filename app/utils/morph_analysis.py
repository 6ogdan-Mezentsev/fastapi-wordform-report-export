from pymorphy3 import MorphAnalyzer
from functools import lru_cache

morph = MorphAnalyzer()


@lru_cache(maxsize=100000)
def normalize_word(word: str) -> str:
    """Нормализует слово, приводя его к начальной форме."""
    parsed = morph.parse(word)

    if not parsed:
        return word

    normal = parsed[0].normal_form
    return normal
