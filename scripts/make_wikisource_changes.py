"""Generate data/batch-NN-wikisource-changes.csv by diffing a batch against data/wikisource-3073323.txt.

Usage:
    py -3.13 scripts/make_wikisource_changes.py <batch_num> <ws_start_line> <ws_end_line>

Lines are 1-based inclusive indices into data/wikisource-3073323.txt.
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

import csv
import difflib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
WS_FILE = DATA / "wikisource-3073323.txt"


def clean_ws(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def norm_tok(tok: str) -> str:
    """Normalize quote marks, geresh/gershayim, and trailing punctuation for comparison."""
    t = tok.replace("״", '"').replace("”", '"').replace("“", '"')
    t = t.replace("׳", "'").replace("’", "'").replace("‘", "'")
    t = t.strip(".,;:·")
    t = re.sub(r"\)$", "", t) if not t.startswith("(") else t
    return t


def tokenize(text: str) -> list[str]:
    return [t for t in text.split() if t]


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("Usage: make_wikisource_changes.py <batch_num> <ws_start_line> <ws_end_line>")
    batch_num = int(sys.argv[1])
    start_line = int(sys.argv[2])
    end_line = int(sys.argv[3])

    ws_lines = WS_FILE.read_text(encoding="utf-8-sig").splitlines()
    ws_text = clean_ws(" ".join(ws_lines[start_line - 1 : end_line]))
    ws_toks = tokenize(ws_text)
    ws_norm = [norm_tok(t) for t in ws_toks]

    batch_path = DATA / f"batch-{batch_num:02d}.json"
    rows = json.loads(batch_path.read_text(encoding="utf-8-sig"))

    # Concatenate reader Hebrew tokens with unit IDs
    rd_toks: list[str] = []
    rd_units: list[str] = []
    for row in rows:
        toks = tokenize(row["he"])
        rd_toks.extend(toks)
        rd_units.extend([row["id"]] * len(toks))
    rd_norm = [norm_tok(t) for t in rd_toks]

    sm = difflib.SequenceMatcher(None, ws_norm, rd_norm, autojunk=False)
    changes: list[tuple[str, str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        unit = rd_units[j1] if j1 < len(rd_units) else rd_units[-1]
        ws_seg = " ".join(ws_toks[i1:i2])
        rd_seg = " ".join(rd_toks[j1:j2])
        changes.append((unit, ws_seg, rd_seg))

    out_path = DATA / f"batch-{batch_num:02d}-wikisource-changes.csv"
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(["Unit", "Wikisource", "Reader Hebrew"])
        w.writerows(changes)
    print(f"Wrote {len(changes)} change groups to {out_path}")


if __name__ == "__main__":
    main()
