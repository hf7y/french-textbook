#!/usr/bin/env python3
"""Check curriculum/units/*.md against the book.

Every French sentence a unit puts in front of students must come from the book:
  - each row of the "Examples from the book" table: its French cell must appear
    in the unit's source section;
  - each "Quick quiz" item: with its blank filled by the matching answer in
    "Answers", the sentence must appear in the source section.
A line whose book text has a scanning error may carry
<!-- ocr-fix: exact text as scanned --> ; the checker then looks for that
scanned text instead, so every correction stays visible.

Pass unit ids to check only those. Uses only the standard library. Exit status 1 if anything fails.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "curriculum" / "units"
INDEX = ROOT / "curriculum" / "index.json"
FRONT = re.compile(r"\A---\n(?P<f>(?:[a-z]+: .+\n)+)---\n", re.DOTALL)
OCR_FIX = re.compile(r"<!--\s*ocr-fix:\s*(.*?)\s*-->")
REQUIRED_HEADINGS = [
    "## Key points",
    "## Examples from the book",
    "## Lesson plan (50 minutes)",
    "## Quick quiz",
    "## Answers",
]


def norm(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")
    text = re.sub(r"[\\*]", "", text)  # Markdown escapes and bold markers
    text = text.replace("|", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def section(text: str, heading: str) -> str:
    start = text.find(heading + "\n")
    if start < 0:
        return ""
    rest = text[start + len(heading) + 1:]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def check_unit(path: Path, errors: list[str]) -> dict:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    m = FRONT.match(text)
    if not m:
        errors.append(f"{rel}: must begin with front matter (id, title, source)")
        return {}
    meta = dict(line.split(": ", 1) for line in m.group("f").splitlines())
    if set(meta) != {"id", "title", "source"}:
        errors.append(f"{rel}: front matter must hold only id, title, source")
        return meta
    if path.stem != meta["id"] or meta["source"] != f"sections/{meta['id']}.md":
        errors.append(f"{rel}: id and source must match the file name")
        return meta
    src_path = ROOT / meta["source"]
    if not src_path.is_file():
        errors.append(f"{rel}: source {meta['source']} not found")
        return meta
    book = norm(src_path.read_text(encoding="utf-8"))

    for h in REQUIRED_HEADINGS:
        if h + "\n" not in text:
            errors.append(f"{rel}: missing heading '{h}'")

    def found(line_text: str, raw_line: str) -> bool:
        fix = OCR_FIX.search(raw_line)
        target = fix.group(1) if fix else line_text
        return norm(target) in book

    examples = 0
    for raw in section(text, "## Examples from the book").splitlines():
        if not raw.startswith("|") or re.match(r"^\|\s*:?-", raw):
            continue
        cells = [c.strip() for c in OCR_FIX.sub("", raw).strip().strip("|").split("|")]
        if not cells or cells[0].lower() == "french":
            continue
        examples += 1
        if not found(cells[0], raw):
            errors.append(f"{rel}: example not in book: {cells[0]}")
    if examples < 3:
        errors.append(f"{rel}: needs at least 3 examples from the book")

    items = {}
    for raw in section(text, "## Quick quiz").splitlines():
        mm = re.match(r"^(\d+)\.\s+(.*)$", raw)
        if mm:
            items[mm.group(1)] = (mm.group(2), raw)
    answers = {}
    for raw in section(text, "## Answers").splitlines():
        mm = re.match(r"^(\d+)\.\s+(.*)$", raw)
        if mm:
            answers[mm.group(1)] = mm.group(2)
    if len(items) < 3:
        errors.append(f"{rel}: quiz needs at least 3 items")
    for n, (item, raw) in items.items():
        if n not in answers:
            errors.append(f"{rel}: quiz item {n} has no answer")
            continue
        body = OCR_FIX.sub("", item)
        body = re.sub(r"\s*\*\([^)]*\)\*\s*$", "", body)  # trailing hint like *(devoir)*
        if "___" not in body:
            errors.append(f"{rel}: quiz item {n} has no ___ blank")
            continue
        parts = [a.strip() for a in OCR_FIX.sub("", answers[n]).split(" / ")]
        if body.count("___") != len(parts):
            errors.append(f"{rel}: quiz item {n}: {body.count('___')} blanks but {len(parts)} answers")
            continue
        filled = body
        for part in parts:
            filled = filled.replace("___", part, 1)
        if not found(filled, raw + answers[n]):
            errors.append(f"{rel}: quiz item {n} filled in is not in book: {filled}")
    return meta


def main() -> None:
    errors: list[str] = []
    only = sys.argv[1:]
    units = sorted(UNITS.glob("*.md"))
    if only:
        units = [p for p in units if p.stem in only]
        for p in units:
            check_unit(p, errors)
        for e in errors:
            print(f"error: {e}", file=sys.stderr)
        if errors:
            raise SystemExit(1)
        print(f"ok: {len(units)} units checked against the book")
        return
    metas = [check_unit(p, errors) for p in units]
    try:
        index = json.loads(INDEX.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"curriculum/index.json: {e}")
        index = []
    listed = {r.get("id") for r in index if isinstance(r, dict)}
    for meta in metas:
        if meta.get("id") and meta["id"] not in listed:
            errors.append(f"curriculum/index.json: {meta['id']} is not listed")
    for r in index:
        if not (ROOT / r.get("path", "")).is_file():
            errors.append(f"curriculum/index.json: {r.get('path')} does not exist")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    if errors:
        raise SystemExit(1)
    print(f"ok: {len(units)} units checked against the book")


if __name__ == "__main__":
    main()
