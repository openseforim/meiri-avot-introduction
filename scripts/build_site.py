"""Build the Meiri pilot with the shared Open Seforim post-build."""
import sys

sys.stdout.reconfigure(encoding="utf-8")

import html
import json
import re
import subprocess
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SHARED = ROOT.parent / "openseforim-site"
SCANS = ROOT.parent / "openseforim-scans" / "scans" / ROOT.name / "berkeley-1854"
SLUG = "meiri-avot-introduction"
TITLE = "Menaḥem ha-Meiri’s Introduction to Avot"
SCAN_URL = "https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq="
WIKI = "https://he.wikisource.org/w/index.php?title=מאירי_על_הש%22ס/אבות/פתיחה&oldid=3073323"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"
FOLIOS = {19: "1r", 20: "1v", 21: "2r"}
# The exact first words on each scan, confirmed on the Berkeley copy.
PAGE_STARTS = {19: ("p01", "אמר מנחם"), 20: ("p05", "אשי בתלמוד"), 21: ("p11", "מצרים אלא")}
escape = html.escape


def italic(text):
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", escape(text))


def write_page(filename, title, body):
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="/assets/os.css">
<script defer src="/assets/os.js"></script>
</head>
<body>
{body}
</body>
</html>
"""
    (DOCS / filename).write_text(page, encoding="utf-8")


def main():
    rows = json.loads((ROOT / "data" / "units.json").read_text(encoding="utf-8-sig"))
    ids = [row["id"] for row in rows]
    if not rows or len(set(ids)) != len(rows):
        raise ValueError("The pilot must have nonempty, uniquely identified rows.")
    scan_numbers = list(dict.fromkeys(n for row in rows for n in row["scans"]))
    if scan_numbers != list(FOLIOS):
        raise ValueError("Missing or out-of-order scan anchors.")
    (DOCS / "scans").mkdir(parents=True, exist_ok=True)
    for number in scan_numbers:
        name = f"seq-{number:03}.png"
        copyfile(SCANS / name, DOCS / "scans" / name)
    copyfile(ROOT / "data" / "wikimedia-changes.csv", DOCS / "wikisource-changes.csv")

    bylines = f"""<p class="meta">Hebrew based on the <a href="{escape(WIKI)}">Wikisource transcription, revision 3073323</a>, collated against Stern’s Vienna 1854 edition and licensed <a href="{LICENSE}" rel="license">CC BY-SA 4.0</a>.</p>
<p class="meta">English translation by GPT (OpenAI), directed by Ezra Brand. Verse numbers follow Sefaria.</p>"""
    write_page("index.html", TITLE, f"""<header class="home">
<h1>{TITLE}</h1>
<p class="sub" lang="he" dir="rtl">הקדמה למסכת אבות</p>
<p class="meta">Pilot · Opening section, ff. 1r–2r</p>
</header>
<article>
<p>The opening of <i>Beit ha-Beḥirah</i> on <i>Avot</i> explains the tractate’s purpose and the reasons for tracing the transmission of its teachings.</p>
<p id="toc"><a class="cta" href="pilot.html">Read the opening section</a></p>
<details class="os-edition"><summary>About this edition</summary>
<p>The base witness is the Berkeley copy of <i>Beit ha-Beḥirah</i>, edited by S. G. Stern (Vienna, 1854). The Harvard copy is of the same edition. The pilot stops before Meiri begins his chronological narrative.</p>
{bylines}
<p><a href="wikisource-changes.csv">Changes to the Wikisource transcription (CSV)</a></p>
</details>
</article>""")

    blocks, notes, marked = [], [], set()
    for row in rows:
        key = row["id"]
        label = f"{key}, f. {row['folio']}"
        hebrew = escape(row["he"])
        for number, (unit, first_words) in PAGE_STARTS.items():
            if unit != key:
                continue
            if number not in row["scans"] or row["he"].count(first_words) != 1:
                raise ValueError(f"Could not locate the exact start of folio {FOLIOS[number]} in {key}.")
            folio = FOLIOS[number]
            marker = (
                f'<a class="scanlink" data-scan-img="scans/seq-{number:03}.png" '
                f'href="{escape(SCAN_URL + str(number))}" title="Berkeley scan, f. {folio}" '
                f'lang="en" dir="ltr">f. {folio}</a> '
            )
            hebrew = hebrew.replace(escape(first_words), marker + escape(first_words), 1)
            marked.add(number)
        ref = f' <span class="ref">[{escape(row["refs"])}]</span>' if row.get("refs") else ""
        note_link = ""
        if row.get("note"):
            number = len(notes) + 1
            note_link = f' <a class="warn" href="#note-{key}" aria-label="Note {number}">[{number}]</a>'
            notes.append(
                f'<li id="note-{key}" data-label="{label}"><a href="#{key}">f. {row["folio"]}</a> '
                f'{italic(row["note"])}</li>'
            )
        blocks.append(
            f'<div class="row" id="{key}" data-label="{label}">'
            f'<a class="ln" href="#{key}" aria-label="Link to {label}">{key[1:]}</a>'
            f'<p class="he" lang="he" dir="rtl">{hebrew}</p>'
            f'<p class="en">{italic(row["en"])}{ref}{note_link}</p></div>'
        )
    if set(FOLIOS) != marked:
        raise ValueError("Missing exact folio markers.")
    write_page("pilot.html", f"Opening section · {TITLE}", f"""<header class="chapter">
<nav class="crumb"><a href="index.html">Introduction to Avot</a></nav>
<h1>The opening section</h1>
<p class="meta">Pilot · Vienna 1854, ff. 1r–2r</p>
</header>
<main>
{chr(10).join(blocks)}
</main>
<footer id="notes">
<h2>Text and reference notes</h2>
<ol class="notes">{chr(10).join(notes)}</ol>
{bylines}
<p><a href="wikisource-changes.csv">Changes to the Wikisource transcription (CSV)</a></p>
</footer>""")
    work = {
        "schema": 1, "slug": SLUG, "order": 0, "kind": "translation",
        "title": "Introduction to Avot", "title_he": "הקדמה למסכת אבות",
        "author": "Menaḥem ha-Meiri", "status_label": "Pilot · Opening section",
        "start": "pilot.html", "start_label": "the opening section",
        "summary": "Meiri’s account of the transmission of rabbinic learning, with a close English translation.",
        "base_edition": {"label": "Stern, Vienna 1854 (Berkeley copy)", "scan_url": SCAN_URL + "19"},
        "method": "Wikisource Hebrew collated against the Berkeley scan, with aligned English and source notes.",
        "cite": "Menaḥem ha-Meiri, Introduction to Avot, Open Seforim pilot, ed. Ezra Brand",
        "url": f"https://openseforim.org/{SLUG}/",
        "repo": f"https://github.com/openseforim/{SLUG}",
        "licence": {"name": "CC BY-SA 4.0", "url": LICENSE},
    }
    (DOCS / "work.json").write_text(json.dumps(work, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(SHARED / "tools" / "postbuild.py"), SLUG, str(DOCS)], check=True)
    print(f"Built {len(rows)} bilingual rows, {len(marked)} scan anchors, and {len(notes)} notes.")


if __name__ == "__main__":
    main()


