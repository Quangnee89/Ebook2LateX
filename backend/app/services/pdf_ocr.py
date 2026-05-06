import re
import time
from dataclasses import dataclass

import fitz


@dataclass
class ParsedFormula:
    order_index: int
    latex_content: str
    raw_image_path: str | None = None


MATH_PATTERN = re.compile(r"[=+\-*/^_{}\\]|\\frac|\\sqrt|\\sum|\\int")


def _pick_formula_lines(page_text: str) -> list[str]:
    formulas: list[str] = []
    for raw_line in page_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if MATH_PATTERN.search(line):
            formulas.append(line)
    return formulas


def parse_pdf_formulas(file_path: str) -> list[ParsedFormula]:
    started = time.perf_counter()
    formulas: list[ParsedFormula] = []

    with fitz.open(file_path) as pdf:
        order = 1
        for page in pdf:
            lines = _pick_formula_lines(page.get_text("text"))
            for line in lines:
                formulas.append(ParsedFormula(order_index=order, latex_content=line))
                order += 1

    if not formulas:
        formulas.append(
            ParsedFormula(
                order_index=1,
                latex_content=r"\text{Không phát hiện công thức rõ ràng, vui lòng chỉnh sửa thủ công}",
            )
        )

    elapsed_ms = int((time.perf_counter() - started) * 1000)
    if formulas and elapsed_ms >= 0:
        # Mốc dùng cho logging ở tầng API khi cần.
        pass

    return formulas

