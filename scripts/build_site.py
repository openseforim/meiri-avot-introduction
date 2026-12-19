"""Build the Meiri reader with the shared Open Seforim post-build."""
import sys

sys.stdout.reconfigure(encoding="utf-8")

import html
import json
import re
from pathlib import Path
from shutil import copyfile
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
from oskit import oslib  # noqa: E402  # the shared build kit (openseforim/kit, module oskit.oslib)
SCANS = ROOT.parent / "openseforim-scans" / "scans" / ROOT.name / "berkeley-1854"
SLUG = "meiri-avot-introduction"
TITLE = "Menaḥem ha-Meiri’s Introduction to Avot"
SCAN_URL = "https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq="
WIKI = "https://he.wikisource.org/w/index.php?title=מאירי_על_הש%22ס/אבות/פתיחה&oldid=3073323"
ALHATORAH = "https://mishna.alhatorah.org/Dual/Meiri/Avot/0"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"
# The introduction is 36 pages in Stern (ff. 1r-18v, Berkeley sequences 19-54).
STATUS = "Complete · all 36 pages (ff. 1r–18v), through the Rabbanim and colophon"
FOLIOS = {19: "1r", 20: "1v", 21: "2r", 22: "2v", 23: "3r", 24: "3v", 25: "4r", 26: "4v", 27: "5r", 28: "5v", 29: "6r", 30: "6v", 31: "7r", 32: "7v", 33: "8r", 34: "8v", 35: "9r", 36: "9v", 37: "10r", 38: "10v", 39: "11r", 40: "11v", 41: "12r", 42: "12v", 43: "13r", 44: "13v", 45: "14r", 46: "14v", 47: "15r", 48: "15v", 49: "16r", 50: "16v", 51: "17r", 52: "17v", 53: "18r", 54: "18v"}
# The exact first words on each scan, confirmed on the Berkeley copy.
OPENING_PAGE_STARTS = {19: ("p01", "אמר מנחם"), 20: ("p05", "אשי בתלמוד"), 21: ("p11", "מצרים אלא")}
escape = html.escape


def italic(text):
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", escape(text))


SEFARIA_TITLES = {
    "Mishnah Avot": "Pirkei Avot",
    "Mishnah Taanit": "Mishnah Ta'anit",
    "Avot": "Pirkei Avot",
    "Ḥagigah": "Chagigah",
    "Mekhilta de-Rabbi Yishmael, Ba-Ḥodesh": "Mekhilta DeRabbi Yishmael, Tractate Bachodesh",
    "Mishneh Torah, Foreign Worship": "Mishneh Torah, Foreign Worship and Customs of the Nations",
}
OTHER_SOURCES = {
    "Avot de-Rabbi Natan B 1": "https://upload.wikimedia.org/wikipedia/commons/2/2d/Avot-de-Rabbi-Natan-Schechter-1887-HB38247.pdf#page=36",
}


def citation_links(text):
    links = []
    title = ""
    for item in text.split("; "):
        citation = item.removeprefix("cf. ")
        qualifier = "cf. " if citation != item else ""
        if citation in OTHER_SOURCES:
            href = OTHER_SOURCES[citation]
            title = ""
        else:
            match = re.fullmatch(r"(?:(.+?) )?(\d+(?:[ab]|(?::\d+)+(?:[–-]\d+)?))", citation)
            if not match or not (match[1] or title):
                raise ValueError(f"Unrecognized citation: {item!r} in {text!r}")
            title = match[1] or title
            source = SEFARIA_TITLES.get(title, title).replace(" ", "_")
            location = match[2].replace(":", ".").replace("–", "-")
            href = "https://www.sefaria.org/" + quote(f"{source}.{location}", safe="._-")
        links.append(f'{qualifier}<a class="ref" href="{escape(href)}">{escape(citation)}</a>')
    return "; ".join(links)


def style_editor_notes_he(text):
    """Wrap Stern's (א״ה ...) editorial parentheticals in a muted smaller span."""
    out = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "(" and (text.startswith("(א״ה", i) or text.startswith('(א&quot;ה', i)):
            depth = 0
            j = i
            while j < n:
                if text[j] == "(":
                    depth += 1
                elif text[j] == ")":
                    depth -= 1
                    if depth == 0:
                        j += 1
                        break
                j += 1
            out.append(f'<span class="editor-note-he">{text[i:j]}</span>')
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def render_translation(text):
    parts = re.split(r"(\[[^\[\]\n]+\])", text)
    rendered = []
    for index, part in enumerate(parts):
        if index % 2 == 0:
            rendered.append(italic(part))
        elif part.startswith("[ref: "):
            rendered.append(f'<span class="translator-bracket ref">[{citation_links(part[6:-1])}]</span>')
        else:
            rendered.append(f'<span class="translator-bracket">{italic(part)}</span>')
    return "".join(rendered)


def write_page(filename, title, body):
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="stylesheet" href="/assets/reader.css">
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


BYLINES = f"""<p class="meta">Hebrew based on the <a href="{escape(WIKI)}">Wikisource transcription, revision 3073323</a>, collated against Stern’s Vienna 1854 edition (with <a href="{escape(ALHATORAH)}">AlHaTorah’s Meiri on Avot</a> noted as a comparison witness) and licensed <a href="{LICENSE}" rel="license">CC BY-SA 4.0</a>.</p>
<p class="meta">English translation by GPT (OpenAI; sections 1–17, reviewed by Claude) and Gemini 4 Neon Medium (Google; sections 18 onward), directed by Ezra Brand. Verse numbers follow Sefaria. Bracketed CE and BCE ranges give the equivalent civil years in the traditional Hebrew calendar.</p>"""


def render_section(rows, filename, heading, extent, page_starts, changes, *,
                   previous_page=None, next_page=None, continued_folio=None, printed_heading=None, starts_at_folio_top=False):
    blocks, notes, marked = [], [], set()
    for line, row in enumerate(rows, 1):
        key = row["id"]
        label = f"{key}, f. {row['folio']}"
        hebrew = escape(row["he"])
        for number, (unit, first_words) in page_starts.items():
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
        hebrew = style_editor_notes_he(hebrew)
        note_link = ""
        if row.get("note"):
            number = len(notes) + 1
            note_link = f' <a class="warn" href="#note-{key}" aria-label="Note {number}">[{number}]</a>'
            notes.append(
                f'<li id="note-{key}" data-label="{label}"><a href="#{key}">f. {row["folio"]}</a> '
                f'{render_translation(row["note"])}</li>'
            )
        subdivision = row.get("heading")
        if subdivision:
            blocks.append(
                f'<div class="subhead">'
                f'<h2 class="subhead-he" lang="he" dir="rtl">{escape(subdivision["he"])}</h2>'
                f'<h2 class="subhead-en">{escape(subdivision["en"])}</h2>'
                f'</div>'
            )
        blocks.append(
            f'<div class="row" id="{key}" data-label="{label}">'
            f'<a class="ln" href="#{key}" aria-label="Link to {label}">{line:02}</a>'
            f'<p class="he" lang="he" dir="rtl">{hebrew}</p>'
            f'<p class="en">{render_translation(row["en"])}{note_link}</p></div>'
        )
    if set(page_starts) != marked:
        raise ValueError("Missing exact folio markers.")
    navigation = ""
    if previous_page:
        href, label = previous_page
        navigation += f'<a href="{href}" rel="prev">← {escape(label)}</a> '
    if next_page:
        href, label = next_page
        navigation += f'<a href="{href}" rel="next">{escape(label)} →</a>'
    continued = ""
    if continued_folio:
        continuation = '' if starts_at_folio_top else ' (continued)'
        continued = (
            f' <a class="scanlink" data-scan-img="scans/seq-{continued_folio:03}.png" '
            f'href="{escape(SCAN_URL + str(continued_folio))}">f. {FOLIOS[continued_folio]}{continuation}</a>'
        )
    source_heading = (
        f'<p class="title-he" lang="he" dir="rtl">{escape(printed_heading)}</p>\n' if printed_heading else ""
    )
    write_page(filename, f"{heading} · {TITLE}", f"""<header class="chapter">
<nav class="crumb"><span><a href="index.html">Contents</a></span><span class="pn">{navigation}</span></nav>
{source_heading}<h1>{escape(heading)}</h1>
<p class="meta">Vienna 1854, {"ff." if "–" in extent else "f."} {extent}{continued}</p>
</header>
<main>
{chr(10).join(blocks)}
</main>
<footer id="notes">
<h2>Text and reference notes</h2>
<ol class="notes">{chr(10).join(notes)}</ol>
<nav class="crumb"><span><a href="index.html">Contents</a></span><span class="pn">{navigation}</span></nav>
{BYLINES}
<p><a href="{changes}">Changes to the Wikisource transcription (CSV)</a></p>
</footer>""")


def main():
    data = ROOT / "data"
    opening = json.loads((data / "units.json").read_text(encoding="utf-8-sig"))
    chronology = json.loads((data / "batch-02.json").read_text(encoding="utf-8-sig"))
    chronology_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in chronology if "pageStart" in row
    }
    abraham = json.loads((data / "batch-03.json").read_text(encoding="utf-8-sig"))
    abraham_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in abraham if "pageStart" in row
    }
    moses = json.loads((data / "batch-04.json").read_text(encoding="utf-8-sig"))
    moses_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in moses if "pageStart" in row
    }
    prophecy = json.loads((data / "batch-05.json").read_text(encoding="utf-8-sig"))
    prophecy_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in prophecy if "pageStart" in row
    }
    joshua = json.loads((data / "batch-06.json").read_text(encoding="utf-8-sig"))
    joshua_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in joshua if "pageStart" in row
    }
    temple = json.loads((data / "batch-07.json").read_text(encoding="utf-8-sig"))
    temple_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in temple if "pageStart" in row
    }
    ezra = json.loads((data / "batch-08.json").read_text(encoding="utf-8-sig"))
    ezra_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in ezra if "pageStart" in row
    }
    oral = json.loads((data / "batch-09.json").read_text(encoding="utf-8-sig"))
    oral_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in oral if "pageStart" in row
    }
    tannaim = json.loads((data / "batch-10.json").read_text(encoding="utf-8-sig"))
    tannaim_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in tannaim if "pageStart" in row
    }
    hillel = json.loads((data / "batch-11.json").read_text(encoding="utf-8-sig"))
    hillel_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in hillel if "pageStart" in row
    }
    rulers = json.loads((data / "batch-12.json").read_text(encoding="utf-8-sig"))
    rulers_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in rulers if "pageStart" in row
    }
    mishnah = json.loads((data / "batch-13.json").read_text(encoding="utf-8-sig"))
    mishnah_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in mishnah if "pageStart" in row
    }
    catalogue = json.loads((data / "batch-14.json").read_text(encoding="utf-8-sig"))
    catalogue_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in catalogue if "pageStart" in row
    }
    zeraim = json.loads((data / "batch-15.json").read_text(encoding="utf-8-sig"))
    zeraim_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in zeraim if "pageStart" in row
    }
    moed = json.loads((data / "batch-16.json").read_text(encoding="utf-8-sig"))
    moed_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in moed if "pageStart" in row
    }
    nashim = json.loads((data / "batch-17.json").read_text(encoding="utf-8-sig"))
    nezikin = json.loads((data / "batch-18.json").read_text(encoding="utf-8-sig"))
    kodashim = json.loads((data / "batch-19.json").read_text(encoding="utf-8-sig"))
    kodashim_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in kodashim if "pageStart" in row
    }
    baraitot_zm = json.loads((data / "batch-20.json").read_text(encoding="utf-8-sig"))
    baraitot_zm_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in baraitot_zm if "pageStart" in row
    }
    baraitot_nnk = json.loads((data / "batch-21.json").read_text(encoding="utf-8-sig"))
    baraitot_nnk_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in baraitot_nnk if "pageStart" in row
    }
    baraitot_toharot = json.loads((data / "batch-22.json").read_text(encoding="utf-8-sig"))
    baraitot_toharot_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in baraitot_toharot if "pageStart" in row
    }
    mishnah_and_baraitot = json.loads((data / "batch-23.json").read_text(encoding="utf-8-sig"))
    mishnah_and_baraitot_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in mishnah_and_baraitot if "pageStart" in row
    }
    amoraim = json.loads((data / "batch-24.json").read_text(encoding="utf-8-sig"))
    amoraim_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in amoraim if "pageStart" in row
    }
    geonim = json.loads((data / "batch-25.json").read_text(encoding="utf-8-sig"))
    geonim_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in geonim if "pageStart" in row
    }
    rabbanim = json.loads((data / "batch-26.json").read_text(encoding="utf-8-sig"))
    rabbanim_starts = {
        row["pageStart"]["seq"]: (row["id"], row["pageStart"]["before"])
        for row in rabbanim if "pageStart" in row
    }
    rows = opening + chronology + abraham + moses + prophecy + joshua + temple + ezra + oral + tannaim + hillel + rulers + mishnah + catalogue + zeraim + moed + nashim + nezikin + kodashim + baraitot_zm + baraitot_nnk + baraitot_toharot + mishnah_and_baraitot + amoraim + geonim + rabbanim
    ids = [row["id"] for row in rows]
    if not rows or len(set(ids)) != len(rows):
        raise ValueError("The pilot must have nonempty, uniquely identified rows.")
    scan_numbers = list(dict.fromkeys(n for row in rows for n in row["scans"]))
    if scan_numbers != list(FOLIOS):
        raise ValueError("Missing or out-of-order scan anchors.")
    (DOCS / "scans").mkdir(parents=True, exist_ok=True)
    for number in scan_numbers:
        name = f"seq-{number:03}.png"
        target = DOCS / "scans" / name
        if (SCANS / name).exists():
            copyfile(SCANS / name, target)
        elif not target.exists():
            # CI has no scan folder; the copies in docs/scans are in git.
            raise FileNotFoundError(f"Missing scan {name}: not in {SCANS} or docs/scans")
    copyfile(data / "wikimedia-changes.csv", DOCS / "wikisource-changes.csv")
    copyfile(data / "batch-02-wikisource-changes.csv", DOCS / "batch-02-wikisource-changes.csv")
    copyfile(data / "batch-03-wikisource-changes.csv", DOCS / "batch-03-wikisource-changes.csv")
    copyfile(data / "batch-04-wikisource-changes.csv", DOCS / "batch-04-wikisource-changes.csv")
    copyfile(data / "batch-05-wikisource-changes.csv", DOCS / "batch-05-wikisource-changes.csv")
    copyfile(data / "batch-06-wikisource-changes.csv", DOCS / "batch-06-wikisource-changes.csv")
    copyfile(data / "batch-07-wikisource-changes.csv", DOCS / "batch-07-wikisource-changes.csv")
    copyfile(data / "batch-08-wikisource-changes.csv", DOCS / "batch-08-wikisource-changes.csv")
    copyfile(data / "batch-09-wikisource-changes.csv", DOCS / "batch-09-wikisource-changes.csv")
    copyfile(data / "batch-10-wikisource-changes.csv", DOCS / "batch-10-wikisource-changes.csv")
    copyfile(data / "batch-11-wikisource-changes.csv", DOCS / "batch-11-wikisource-changes.csv")
    copyfile(data / "batch-12-wikisource-changes.csv", DOCS / "batch-12-wikisource-changes.csv")
    copyfile(data / "batch-13-wikisource-changes.csv", DOCS / "batch-13-wikisource-changes.csv")
    copyfile(data / "batch-14-wikisource-changes.csv", DOCS / "batch-14-wikisource-changes.csv")
    copyfile(data / "batch-15-wikisource-changes.csv", DOCS / "batch-15-wikisource-changes.csv")
    copyfile(data / "batch-16-wikisource-changes.csv", DOCS / "batch-16-wikisource-changes.csv")
    copyfile(data / "batch-17-wikisource-changes.csv", DOCS / "batch-17-wikisource-changes.csv")
    copyfile(data / "batch-18-wikisource-changes.csv", DOCS / "batch-18-wikisource-changes.csv")
    copyfile(data / "batch-19-wikisource-changes.csv", DOCS / "batch-19-wikisource-changes.csv")
    copyfile(data / "batch-20-wikisource-changes.csv", DOCS / "batch-20-wikisource-changes.csv")
    copyfile(data / "batch-21-wikisource-changes.csv", DOCS / "batch-21-wikisource-changes.csv")
    copyfile(data / "batch-22-wikisource-changes.csv", DOCS / "batch-22-wikisource-changes.csv")
    copyfile(data / "batch-23-wikisource-changes.csv", DOCS / "batch-23-wikisource-changes.csv")
    copyfile(data / "batch-24-wikisource-changes.csv", DOCS / "batch-24-wikisource-changes.csv")
    copyfile(data / "batch-25-wikisource-changes.csv", DOCS / "batch-25-wikisource-changes.csv")
    copyfile(data / "batch-26-wikisource-changes.csv", DOCS / "batch-26-wikisource-changes.csv")

    write_page("index.html", TITLE, f"""<header class="home">
<p class="title-he" lang="he" dir="rtl">הקדמה למסכת אבות</p>
<h1>{TITLE}</h1>
<p class="meta">{STATUS}</p>
</header>
<article>
<p>The opening of <i>Beit ha-Beḥirah</i> on <i>Avot</i> explains the tractate’s purpose and the reasons for tracing the transmission of its teachings.</p>
<p><a class="cta" href="opening.html">Read the opening section</a></p>
<nav class="os-toc" id="toc" aria-label="Contents">
<ol>
<li><a href="opening.html">The opening section</a></li>
<li><a href="adam-through-the-dispersion.html">Adam through the Dispersion</a></li>
<li><a href="abraham.html">Abraham</a></li>
<li><a href="isaac-to-sinai.html">From Isaac to Sinai</a></li>
<li><a href="moses-and-prophecy.html">Moses and Prophecy</a></li>
<li><a href="moses-to-joshua.html">From Moses to Joshua</a></li>
<li><a href="judges-and-first-temple.html">The Judges and the First Temple</a></li>
<li><a href="ezra-and-great-assembly.html">Ezra and the Great Assembly</a></li>
<li><a href="oral-transmission.html">Oral Transmission and the First Records</a></li>
<li><a href="antigonus-to-hillel.html">From Antigonus to Hillel</a></li>
<li><a href="hillel-and-shammai.html">Hillel, Shammai, and the Two Houses</a></li>
<li><a href="second-temple-rulers.html">Rulers and Sages of the Second Temple</a></li>
<li><a href="tannaim-after-destruction.html">The Tannaim after the Destruction</a></li>
<li><a href="identifying-the-tannaim.html">Identifying the Tannaim in the Mishnah</a></li>
<li><a href="tannaim-in-zeraim.html">The Tannaim in Seder Zeraim</a></li>
<li><a href="tannaim-in-moed.html">The Tannaim in Seder Moed</a></li>
<li><a href="tannaim-in-nashim.html">The Tannaim in Seder Nashim</a></li>
<li><a href="tannaim-in-nezikin.html">The Tannaim in Seder Nezikin</a></li>
<li><a href="tannaim-in-kodashim-and-toharot.html">The Tannaim in Seder Kodashim and Seder Toharot</a></li>
<li><a href="baraitot-zeraim-and-moed.html">Tannaim in Baraitot: Zeraim and Moed</a></li>
<li><a href="baraitot-nashim-nezikin-kodashim.html">Tannaim in Baraitot: Nashim, Nezikin, and Kodashim</a></li>
<li><a href="baraitot-toharot.html">Tannaim in Baraitot: Toharot</a></li>
<li><a href="other-baraitot-and-mishnah.html">Other Baraitot, the Mishnah, and the Transition to the Amoraim</a></li>
<li><a href="amoraim-and-savoraim.html">The Amoraim and the Savoraim</a></li>
<li><a href="the-geonim.html">The Geonim</a></li>
<li><a href="the-rabbanim-and-colophon.html">The Rabbanim and Colophon</a></li>
</ol>
</nav>
<details class="os-edition"><summary>About this edition</summary>
<p>The base witness is the Berkeley copy of <i>Beit ha-Beḥirah</i>, edited by S. G. Stern (Vienna, 1854). The Harvard copy is of the same edition, and the text is also available on <a href="{escape(ALHATORAH)}">AlHaTorah</a> as a comparison witness. This edition covers the entire historical introduction (all 36 pages, ff. 1r–18v), from Meiri’s opening rationale through the Tannaim, Amoraim, Savoraim, Geonim, and Rabbanim down to Meiri’s own day (1300 CE).</p>
{BYLINES}
<p><a href="wikisource-changes.csv">Changes to the Wikisource transcription (CSV)</a></p>
</details>
</article>""")

    render_section(
        opening, "opening.html", "The opening section", "1r–2r",
        OPENING_PAGE_STARTS, "wikisource-changes.csv",
        next_page=("adam-through-the-dispersion.html", "Adam through the Dispersion"),
    )
    render_section(
        chronology, "adam-through-the-dispersion.html", "Adam through the Dispersion", "2r–2v",
        chronology_starts, "batch-02-wikisource-changes.csv",
        previous_page=("opening.html", "The opening section"), next_page=("abraham.html", "Abraham"),
        continued_folio=21,
    )
    render_section(
        abraham, "abraham.html", "Abraham", "2v–3r",
        abraham_starts, "batch-03-wikisource-changes.csv",
        previous_page=("adam-through-the-dispersion.html", "Adam through the Dispersion"),
        next_page=("isaac-to-sinai.html", "From Isaac to Sinai"), continued_folio=22,
    )
    render_section(
        moses, "isaac-to-sinai.html", "From Isaac to Sinai", "3r–3v",
        moses_starts, "batch-04-wikisource-changes.csv",
        previous_page=("abraham.html", "Abraham"),
        next_page=("moses-and-prophecy.html", "Moses and Prophecy"), continued_folio=23,
    )
    render_section(
        prophecy, "moses-and-prophecy.html", "Moses and Prophecy", "3v–4r",
        prophecy_starts, "batch-05-wikisource-changes.csv",
        previous_page=("isaac-to-sinai.html", "From Isaac to Sinai"),
        next_page=("moses-to-joshua.html", "From Moses to Joshua"), continued_folio=24,
    )
    render_section(
        joshua, "moses-to-joshua.html", "From Moses to Joshua", "4r–4v",
        joshua_starts, "batch-06-wikisource-changes.csv",
        previous_page=("moses-and-prophecy.html", "Moses and Prophecy"),
        next_page=("judges-and-first-temple.html", "The Judges and the First Temple"), continued_folio=25,
    )
    render_section(
        temple, "judges-and-first-temple.html", "The Judges and the First Temple", "4v–5r",
        temple_starts, "batch-07-wikisource-changes.csv",
        previous_page=("moses-to-joshua.html", "From Moses to Joshua"),
        next_page=("ezra-and-great-assembly.html", "Ezra and the Great Assembly"), continued_folio=26,
    )
    render_section(
        ezra, "ezra-and-great-assembly.html", "Ezra and the Great Assembly", "5r–5v",
        ezra_starts, "batch-08-wikisource-changes.csv",
        previous_page=("judges-and-first-temple.html", "The Judges and the First Temple"),
        next_page=("oral-transmission.html", "Oral Transmission and the First Records"), continued_folio=27,
    )
    render_section(
        oral, "oral-transmission.html", "Oral Transmission and the First Records", "5v–6r",
        oral_starts, "batch-09-wikisource-changes.csv",
        previous_page=("ezra-and-great-assembly.html", "Ezra and the Great Assembly"),
        next_page=("antigonus-to-hillel.html", "From Antigonus to Hillel"), continued_folio=28,
    )
    render_section(
        tannaim, "antigonus-to-hillel.html", "From Antigonus to Hillel", "6r–7r",
        tannaim_starts, "batch-10-wikisource-changes.csv",
        previous_page=("oral-transmission.html", "Oral Transmission and the First Records"),
        next_page=("hillel-and-shammai.html", "Hillel, Shammai, and the Two Houses"), continued_folio=29,
        printed_heading="סדר התנאים חכמי המשנה המקבלים זה מזה",
    )
    render_section(
        hillel, "hillel-and-shammai.html", "Hillel, Shammai, and the Two Houses", "7r–8r",
        hillel_starts, "batch-11-wikisource-changes.csv",
        previous_page=("antigonus-to-hillel.html", "From Antigonus to Hillel"),
        next_page=("second-temple-rulers.html", "Rulers and Sages of the Second Temple"), continued_folio=31,
    )
    render_section(
        rulers, "second-temple-rulers.html", "Rulers and Sages of the Second Temple", "8r–8v",
        rulers_starts, "batch-12-wikisource-changes.csv",
        previous_page=("hillel-and-shammai.html", "Hillel, Shammai, and the Two Houses"),
        next_page=("tannaim-after-destruction.html", "The Tannaim after the Destruction"), continued_folio=33,
    )
    render_section(
        mishnah, "tannaim-after-destruction.html", "The Tannaim after the Destruction", "8v–9r",
        mishnah_starts, "batch-13-wikisource-changes.csv",
        previous_page=("second-temple-rulers.html", "Rulers and Sages of the Second Temple"),
        next_page=("identifying-the-tannaim.html", "Identifying the Tannaim in the Mishnah"), continued_folio=34,
        printed_heading="סדר התנאים אחר החרבן דור א׳",
    )
    render_section(
        catalogue, "identifying-the-tannaim.html", "Identifying the Tannaim in the Mishnah", "9r–10r",
        catalogue_starts, "batch-14-wikisource-changes.csv",
        previous_page=("tannaim-after-destruction.html", "The Tannaim after the Destruction"),
        next_page=("tannaim-in-zeraim.html", "The Tannaim in Seder Zeraim"), continued_folio=35,
    )
    render_section(
        zeraim, "tannaim-in-zeraim.html", "The Tannaim in Seder Zeraim", "10r–10v",
        zeraim_starts, "batch-15-wikisource-changes.csv",
        previous_page=("identifying-the-tannaim.html", "Identifying the Tannaim in the Mishnah"),
        next_page=("tannaim-in-moed.html", "The Tannaim in Seder Moed"),
        continued_folio=37, printed_heading="בס׳ זרעים · סדר תנאים הנזכרים במשניות בכל הש״ס",
    )
    render_section(
        moed, "tannaim-in-moed.html", "The Tannaim in Seder Moed", "10v–11r",
        moed_starts, "batch-16-wikisource-changes.csv",
        previous_page=("tannaim-in-zeraim.html", "The Tannaim in Seder Zeraim"),
        next_page=("tannaim-in-nashim.html", "The Tannaim in Seder Nashim"),
        continued_folio=38, printed_heading="ומה שנתחדש בס׳ מועד",
    )
    render_section(
        nashim, "tannaim-in-nashim.html", "The Tannaim in Seder Nashim", "11r",
        {}, "batch-17-wikisource-changes.csv",
        previous_page=("tannaim-in-moed.html", "The Tannaim in Seder Moed"),
        next_page=("tannaim-in-nezikin.html", "The Tannaim in Seder Nezikin"),
        continued_folio=39, printed_heading="ומה שנתחדש בסדר נשים",
    )
    render_section(
        nezikin, "tannaim-in-nezikin.html", "The Tannaim in Seder Nezikin", "11v",
        {}, "batch-18-wikisource-changes.csv",
        previous_page=("tannaim-in-nashim.html", "The Tannaim in Seder Nashim"),
        next_page=("tannaim-in-kodashim-and-toharot.html", "The Tannaim in Seder Kodashim and Seder Toharot"),
        continued_folio=40, printed_heading="ומה שנתחדש בס׳ נזיקין", starts_at_folio_top=True,
    )
    render_section(
        kodashim, "tannaim-in-kodashim-and-toharot.html", "The Tannaim in Seder Kodashim and Seder Toharot", "11v–12r",
        kodashim_starts, "batch-19-wikisource-changes.csv",
        previous_page=("tannaim-in-nezikin.html", "The Tannaim in Seder Nezikin"),
        next_page=("baraitot-zeraim-and-moed.html", "Tannaim in Baraitot: Zeraim and Moed"),
        continued_folio=40, printed_heading="ומה שנתחדש בסדר קדשים",
    )
    render_section(
        baraitot_zm, "baraitot-zeraim-and-moed.html", "Tannaim in Baraitot: Zeraim and Moed", "12r–12v",
        baraitot_zm_starts, "batch-20-wikisource-changes.csv",
        previous_page=("tannaim-in-kodashim-and-toharot.html", "The Tannaim in Seder Kodashim and Seder Toharot"),
        next_page=("baraitot-nashim-nezikin-kodashim.html", "Tannaim in Baraitot: Nashim, Nezikin, and Kodashim"),
        continued_folio=41, printed_heading="סדר תנאים בברייתות",
    )
    render_section(
        baraitot_nnk, "baraitot-nashim-nezikin-kodashim.html", "Tannaim in Baraitot: Nashim, Nezikin, and Kodashim", "12v–13r",
        baraitot_nnk_starts, "batch-21-wikisource-changes.csv",
        previous_page=("baraitot-zeraim-and-moed.html", "Tannaim in Baraitot: Zeraim and Moed"),
        next_page=("baraitot-toharot.html", "Tannaim in Baraitot: Toharot"),
        continued_folio=42, printed_heading="ונתחדש בס׳ נשים",
    )
    render_section(
        baraitot_toharot, "baraitot-toharot.html", "Tannaim in Baraitot: Toharot", "13r–14r",
        baraitot_toharot_starts, "batch-22-wikisource-changes.csv",
        previous_page=("baraitot-nashim-nezikin-kodashim.html", "Tannaim in Baraitot: Nashim, Nezikin, and Kodashim"),
        next_page=("other-baraitot-and-mishnah.html", "Other Baraitot, the Mishnah, and the Transition to the Amoraim"),
        continued_folio=43, printed_heading="ונתחדש בס׳ טהרות",
    )
    render_section(
        mishnah_and_baraitot, "other-baraitot-and-mishnah.html", "Other Baraitot, the Mishnah, and the Transition to the Amoraim", "14r–15v",
        mishnah_and_baraitot_starts, "batch-23-wikisource-changes.csv",
        previous_page=("baraitot-toharot.html", "Tannaim in Baraitot: Toharot"),
        next_page=("amoraim-and-savoraim.html", "The Amoraim and the Savoraim"),
        continued_folio=45,
    )
    render_section(
        amoraim, "amoraim-and-savoraim.html", "The Amoraim and the Savoraim", "15v–16r",
        amoraim_starts, "batch-24-wikisource-changes.csv",
        previous_page=("other-baraitot-and-mishnah.html", "Other Baraitot, the Mishnah, and the Transition to the Amoraim"),
        next_page=("the-geonim.html", "The Geonim"),
        continued_folio=48, printed_heading="סדר דור האמוראים והוא דור א׳",
    )
    render_section(
        geonim, "the-geonim.html", "The Geonim", "16r–16v",
        geonim_starts, "batch-25-wikisource-changes.csv",
        previous_page=("amoraim-and-savoraim.html", "The Amoraim and the Savoraim"),
        next_page=("the-rabbanim-and-colophon.html", "The Rabbanim and Colophon"),
        continued_folio=49, printed_heading="סדר הגאונים",
    )
    render_section(
        rabbanim, "the-rabbanim-and-colophon.html", "The Rabbanim and Colophon", "16v–18v",
        rabbanim_starts, "batch-26-wikisource-changes.csv",
        previous_page=("the-geonim.html", "The Geonim"),
        continued_folio=50, printed_heading="סדר הרבנים",
    )
    work = {
        "schema": 1, "slug": SLUG, "order": 0, "kind": "translation",
        "title": "Menaḥem ha-Meiri, *Introduction to Avot*", "title_he": "הקדמה למסכת אבות",
        "author": "Menaḥem ha-Meiri (1249 – about 1315)", "status_label": STATUS,
        "start": "opening.html", "start_label": "the opening section",
        "summary": "Meiri’s account of the transmission of rabbinic learning, with a close English translation.",
        "base_edition": {"label": "Stern, Vienna 1854 (Berkeley copy)", "scan_url": SCAN_URL + "19"},
        "method": "Wikisource Hebrew collated against the Berkeley scan, with aligned English and source notes.",
        "cite": "Menaḥem ha-Meiri, Introduction to Avot, Open Seforim, ed. Ezra Brand",
        "url": f"https://openseforim.org/{SLUG}/",
        "repo": f"https://github.com/openseforim/{SLUG}",
        "doi": "10.5281/zenodo.25419464",
        "licence": {"name": "CC BY-SA 4.0", "url": LICENSE},
    }
    oslib.work_json(DOCS, work)
    oslib.postbuild(SLUG, DOCS)
    # The first section was published as pilot.html on 08-Dec-2026; keep that address working.
    (DOCS / "pilot.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>The opening section</title>'
        '<link rel="canonical" href="opening.html"><meta http-equiv="refresh" content="0; url=opening.html">'
        '<a href="opening.html">The opening section</a>', encoding="utf-8")
    print(f"Built 26 reading pages with {len(rows)} bilingual rows.")


if __name__ == "__main__":
    main()


