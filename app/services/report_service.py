from pathlib import Path
import tempfile
import uuid

from app.domain.word_stat import WordStat
from app.utils.morph_analysis import normalize_word
from app.utils.excel import build_excel_report_file


def generate_report_path() -> Path:
    """Генерирует путь для временного `.xlsx` отчёта в системной temp-директории."""
    tmp_dir = Path(tempfile.gettempdir())
    filename = f"{uuid.uuid4()}.xlsx"
    return tmp_dir / filename


def process_file(file) -> Path:
    """Обрабатывает загруженный файл, собирая статистику по словам и строя отчёт в виде Excel-файла."""
    stats = {}
    line_index = 0

    for raw_line in file.file:
        line = raw_line.decode("utf-8", errors="ignore").strip()
        words = line.split()

        for word in words:
            word = word.lower()
            normal_word = normalize_word(word)
            stat = stats.get(normal_word)
            if stat is None:
                stat = WordStat(normal_word)
                stats[normal_word] = stat
            stat.add(line_index)

        line_index += 1

    path = generate_report_path()
    build_excel_report_file(stats, line_index, path)
    return path
