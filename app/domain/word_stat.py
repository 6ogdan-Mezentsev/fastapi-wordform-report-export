from collections import defaultdict


class WordStat:
    """Агрегирует частотную статистику по словоформе."""
    def __init__(self, word: str) -> None:
        self.word = word
        self.total = 0
        self.per_line = defaultdict(int)

    def add(self, line_index: int) -> None:
        """Увеличивает счётчики для указанного номера строки."""
        self.total += 1
        self.per_line[line_index] += 1
