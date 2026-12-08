"""Review of 08-Dec-2026 (Claude): corrections to the units after a check against the full-size Harvard scan
and the local Sefaria corpora. Run once: py -3.13 scripts/apply_review_claude_1.py"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
DATA = Path(__file__).resolve().parents[1] / "data"

# (file, unit id, field, old, new)
EDITS = [
 # Hebrew, read on the Harvard scan (PDF pp. 22, 24)
 ("units.json", "p14", "he", "שנת ל״ח ללדתינו", "שנת ל״ח ללידתינו"),
 ("batch-03.json", "b03-06", "he", "וכבר יצאנו מהכונה", "וכבר יצאנו מהכונ׳"),
 # References found in the review, each checked in the local corpus
 ("units.json", "p07", "en", "and they might despise the meaning of their words,",
  "and they might despise the meaning of their words [ref: cf. Proverbs 23:9],"),
 ("units.json", "p10", "en", "[ref: Joshua 24:31]", "[ref: Joshua 24:31; cf. Judges 2:7]"),
 ("units.json", "p10", "note", "Stern reads the plural ויעבדו, while Sefaria’s Joshua 24:31 has the singular ויעבד.",
  "Stern prints the plural ויעבדו. Joshua 24:31 has the singular ויעבד with ‘Israel’; the plural stands in the parallel verse, Judges 2:7, with ‘the people.’ The quotation joins the two."),
 ("batch-02.json", "b02-01", "note", "The printed phrase בעין האנושי is difficult. The English gives the sense suggested by the context.",
  "Stern prints בעין האנושי (so also the Harvard copy). It is probably a misprint for במין האנושי, ‘of the human species,’ which the English follows."),
 ("batch-03.json", "b03-01", "en", "and to bring back its dispersed.", "and to bring back its banished [cf. II Samuel 14:13]."),
 ("batch-03.json", "b03-02", "en", "and understood what he would become.", "and understood what he would become [cf. Deuteronomy 32:29]."),
 ("batch-03.json", "b03-03", "en", "the year of his departure from Haran [cf. Genesis 12:4].",
  "the year of his departure from Haran [cf. Avodah Zarah 9a; Genesis 12:5]."),
 ("batch-03.json", "b03-03", "note", "Genesis 12:4 puts Abraham’s departure from Haran at seventy-five. Meiri’s two thousand is part of his traditional chronology.",
  "Genesis 12:4 puts Abraham’s departure from Haran at seventy-five. Meiri follows Avodah Zarah 9a: the two thousand years of Torah are counted from ‘the persons they had made in Haran’ (Genesis 12:5), when Abraham was fifty-two, which is AM 2000."),
 ("batch-03.json", "b03-04", "en", "“two thousand [years] of desolation” [Sanhedrin 97a]", "“two thousand [years] of desolation” [Sanhedrin 97a; Avodah Zarah 9a]"),
 ("batch-03.json", "b03-06", "en", "[It may refer] to the seven sciences,", "[It may refer either] to the seven sciences,"),
 ("batch-03.json", "b03-06", "note", "The opening עם is difficult. The translation provisionally treats the clause as another suggested interpretation.",
  "Stern prints עם at the opening. It is probably a misprint for אם, ‘either,’ answered by אם לשנות האדם, ‘or to a person’s years,’ below. The translation reads it so: two interpretations that other commentators gave."),
 ("batch-04.json", "b04-02", "en", "It was an impure land, covered in the blood of idols,",
  "It was “a land that is not cleansed” [Ezekiel 22:24], rolled in the blood [cf. Isaiah 9:4] of idols,"),
]
REF = re.compile(r"\[(?!ref: )([^\[\]]*\d[^\[\]]*)\]")
def mark_refs(text):
    """Batches 3-4 wrote references as plain brackets. Give them the 'ref: ' mark of the first two sections.
    A bracket with a digit is a reference unless it is a civil date (BCE / CE)."""
    return REF.sub(lambda m: m.group(0) if re.search(r"\bB?CE\b", m.group(1)) else f"[ref: {m.group(1)}]", text)

files = {}
for f, uid, field, old, new in EDITS:
    rows = files.setdefault(f, json.loads((DATA / f).read_text(encoding="utf-8-sig")))
    row = next(r for r in rows if r["id"] == uid)
    assert row[field].count(old) == 1, (uid, field, old[:30], row[field].count(old))
    row[field] = row[field].replace(old, new)
n = 0
for f in ["units.json", "batch-02.json", "batch-03.json", "batch-04.json"]:
    rows = files.setdefault(f, json.loads((DATA / f).read_text(encoding="utf-8-sig")))
    for r in rows:
        new = mark_refs(r["en"]); n += new != r["en"]; r["en"] = new
    (DATA / f).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(EDITS), "edits applied;", n, "units with reference marks normalised")
