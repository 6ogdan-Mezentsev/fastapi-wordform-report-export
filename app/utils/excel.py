from pathlib import Path
from typing import Mapping

from openpyxl import Workbook

from app.domain.word_stat import WordStat


def build_excel_report_file(stats: Mapping[str, WordStat], total_lines: int, path: Path) -> Path:
    """Строит Excel-файл с отчётом по частотной статистике словоформ."""
    workbook = Workbook(write_only=True)
    worksheet = workbook.create_sheet(title="report")

    worksheet.append(["word", "total", "per_line"])

    for word in sorted(stats.keys()):
        stat = stats[word]

        per_line_str = ",".join(
            str(stat.per_line.get(i, 0))
            for i in range(total_lines)
        )

        worksheet.append([stat.word, stat.total, per_line_str])

    workbook.save(path)
    return path
