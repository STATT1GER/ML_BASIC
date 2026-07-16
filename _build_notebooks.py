"""관통예제_실습가이드.md의 STAGE별 python 코드 블록을 추출해 완성본 .ipynb 8개를 생성한다."""
import json
import re
from pathlib import Path

GUIDE = Path(__file__).parent / "관통예제_실습가이드.md"
OUT_DIR = Path(__file__).parent / "notebooks_완성본"
OUT_DIR.mkdir(exist_ok=True)

text = GUIDE.read_text(encoding="utf-8")

# "## STAGE N — 제목 — `파일명.ipynb`" 헤딩 기준으로 섹션 분할
stage_re = re.compile(r"^## (STAGE \d+ — .+?) — `(.+?\.ipynb)`\s*$", re.M)
headings = list(stage_re.finditer(text))

code_fence_re = re.compile(r"```python\n(.*?)```", re.S)

def make_cell(kind, source):
    lines = source.rstrip("\n").split("\n")
    src = [line + "\n" for line in lines[:-1]] + [lines[-1]]
    if kind == "code":
        return {"cell_type": "code", "execution_count": None,
                "metadata": {}, "outputs": [], "source": src}
    return {"cell_type": "markdown", "metadata": {}, "source": src}

for i, m in enumerate(headings):
    title, filename = m.group(1), m.group(2)
    start = m.end()
    end = headings[i + 1].start() if i + 1 < len(headings) else text.find("\n## E2E")
    section = text[start:end]

    cells = [make_cell("markdown", f"# {title}\n\n`관통예제_실습가이드.md`의 해당 STAGE를 따라 만든 완성본입니다. 위에서 아래로 순서대로 실행하세요.")]
    for block in code_fence_re.findall(section):
        cells.append(make_cell("code", block))

    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.12"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    out = OUT_DIR / filename
    out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"생성: {out.name} (코드 셀 {len(cells) - 1}개)")
