"""Review of 08-Dec-2026 (Claude), third round: line-by-line collation of sections 5-17 (ff. 3v-11r,
Berkeley seq 24-39) against the full-size Harvard images of Vienna 1854.
Each 'he' edit below is a place where the print differs from the reader's Wikisource-based Hebrew.
Not corrected: plene and defective spellings, abbreviation marks, the print's forms of names.
Run once: py -3.13 scripts/apply_review_claude_3.py"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
DATA = Path(__file__).resolve().parents[1] / "data"

# (batch, unit id, field, old, new). Field 'note+' adds a sentence to the note (or makes the note).
EDITS = [
 # ---- 05 Moses and prophecy (f. 3v-4r)
 ("05", "b05-07", "he", "שפע אלוהי", "שפע אלהי"),
 ("05", "b05-08", "he", "וזהו ששבחו הכתוב", "והוא ששבחו הכתוב"),
 ("05", "b05-10", "he", "היה שלמה המלך", "יהיה שלמה המלך"),
 # ---- 08 Ezra and the Great Assembly (f. 5v)
 ("08", "b08-02", "he", "עם יחזקאל בר בוזי כהנא דהוה", "ליחזקאל בר בוזי דהוה"),
 ("08", "b08-02", "he", "ואתמלל", "ואיתמלל"),
 ("08", "b08-02", "en", "to Ezekiel son of Buzi, the priest, who was", "to Ezekiel son of Buzi, who was"),
 ("08", "b08-04", "he", "ואמר עוד שאף גם זאת", "ואמר שאף גם זאת"),
 ("08", "b08-04", "en", "It further says that even this", "It says that even this"),
 # ---- 09 Oral transmission (f. 6r-6v)
 ("09", "b09-03", "he", "שכך הן הל״מ", "שכך היא הל״מ"),
 ("09", "b09-05", "he", "אשם הוא אשום אשם לה׳", "אשם הוא אשם אשם לה׳"),
 ("09", "b09-10", "he", "שמזמן אנשי כנה״ג", "שבזמן אנשי כנה״ג"),
 ("09", "b09-10", "en", "from the time of the Men of the Great Assembly they began",
  "in the time of the Men of the Great Assembly they began"),
 ("09", "b09-12", "he", "נודרי נזירות בישראל, עליך הכתוב אומר. נזיר להזיר “לה׳”",
  "נודרי נזירות, עליך הכתוב אומר נדר נזיר להזיר לה׳"),
 ("09", "b09-12", "en", "who take Nazirite vows in Israel. Of you Scripture says, “to take a Nazirite vow for the Lord”",
  "who take Nazirite vows. Of you Scripture says, “the vow of a Nazirite, to set himself apart for the Lord”"),
 # ---- 10 Hillel (f. 7r)
 ("10", "b10-06", "he", "והוצרכו לכך, או ע״י איזה שקנטר", "והוצרכו לכך ע״י איזה שקנטר"),
 ("10", "b10-06", "he", "שיעוד כן", "שיעיד כן"),
 ("10", "b10-06", "en",
  "They may have lost sight of how to derive the ruling by Talmudic inference and needed to do so. Or a challenger may have objected, and the sons of Beteira, unable to prevail in the argument, were embarrassed.",
  "Or what they lost sight of was how to derive the ruling by Talmudic inference, and they needed that because someone taunted them and objected to the practice. The sons of Beteira could not prevail in the argument and were embarrassed."),
 ("10", "b10-11", "he", "והמת מטמא בכעדשה", "והמת בכעדשה"),
 # ---- 11 Hillel's house (f. 7v)
 ("11", "b11-06", "he", "כמ״ש בברכות (כ״ח ע״א)", "כמ״ש בפרק תפלת השחר (כ״ח ע״א)"),
 ("11", "b11-06", "en", "as stated in Berakhot [ref: Berakhot 27b; 28a]",
  "as stated in the chapter “The Morning Prayer” [ref: Berakhot 27b; 28a]"),
 ("11", "b11-09", "he", "ושני בתי דינין של כ״ג אחד בהר הבית", "ושני בתי דינין של ג׳ אחד בהר הבית"),
 ("11", "b11-09", "en", "Two other courts of twenty-three sat, one on the Temple Mount",
  "Two courts of three sat, one on the Temple Mount"),
 ("11", "b11-09", "note", "The parallel in Sanhedrin 88b differs in how it locates the two courts. The translation follows Meiri’s wording.",
  "Stern prints ושני בתי דינין של ג׳, ‘two courts of three’ (scan), as in the Tosefta. In Sanhedrin 88b the two courts are of twenty-three, and their places differ. The translation follows Meiri’s wording."),
 # ---- 12 Second Temple (f. 8v)
 ("12", "b12-12", "he", "היו עמו רבן שמעון ב״ג הזקן", "היו עמו ר׳ שמעון ב״ג הזקן"),
 # ---- 13 Tannaim after the destruction (f. 9r)
 ("13", "b13-09", "he", "מן הדורהג׳", "מן הדור הג׳"),
 # ---- 14 The count of the sages (f. 9v)
 ("14", "b14-04", "he", "בר׳ אליעזר ן׳ חסמא", "בר׳ אלעזר ן׳ חסמא"),
 ("14", "b14-04", "en", "Rabbi Eliezer ben Ḥisma", "Rabbi Eleazar ben Ḥisma"),
 ("14", "b14-05", "he", "(א״ה צ״ל שהוא בבכורות בפ״ג כ״ד ע״ב שם במשנה רפ״ו דל״ז ע״א וכמ״ש היוחסין)",
  "(א״ה בכתובות לא נמצא שום רמז מזה כלל וצ״ל שהוא בבכורות בפ״ג דכ״ד ע״ב שם במשנה רפ״ו דל״ז ע״א וכמ״ש בס׳ יוחסין)"),
 ("14", "b14-05", "en", "[the printed editor identifies the passages as Bekhorot 3:3 and 6:1]",
  "[the printed editor: nothing of this is in Ketubot; read Bekhorot 3:3 and 6:1]"),
 ("14", "b14-08", "he", "ג״כ בג׳ של תענית", "ג״כ בד׳ של תענית"),
 ("14", "b14-08", "en", "in the third chapter of Taanit, f. 19", "in the fourth [read: third] chapter of Taanit, f. 19"),
 ("14", "b14-08", "note+", "Stern prints בד׳ של תענית, ‘in the fourth’ (scan). The mishnah is in the third chapter."),
 # ---- 15 Catalogue, Zeraim (f. 10r-10v)
 ("15", "b15-05", "he", "ר״א בן צדוק בפ״ב (מ״ד)", "ר״א בן צדוק בפ״ג (מ״ד)"),
 ("15", "b15-05", "note+", "For Rabbi Eliezer ben Zadok Stern prints בפ״ג, ‘in chapter 3’ (scan). The mishnah is Peah 2:4."),
 ("15", "b15-07", "he", "למרתה בת ביתום", "למרתה בת ביתוס"),
 ("15", "b15-12", "he", "ר׳ אלעזר חסמא פ״ג", "ר׳ אלעזר ן׳ חסמא פ״ג"),
 # ---- 16 Catalogue, Moed (f. 10v-11r)
 ("16", "b16-01", "he", "(די״ג וי״ב)", "(די״ב וי״ג)"),
 ("16", "b16-03", "he", "שבבימיהם", "שבימיהם"),
 ("16", "b16-07", "he", "(די״ג ע״ב)", "(די״ב ע״ב)"),
 ("16", "b16-12", "he", "שמצאנוהי", "שמצאנוהו"),
]

files = {}
for batch, uid, field, *rest in EDITS:
    name = f"batch-{batch}.json"
    rows = files.setdefault(name, json.loads((DATA / name).read_text(encoding="utf-8-sig")))
    row = next(r for r in rows if r["id"] == uid)
    if field == "note+":
        row["note"] = (row["note"] + " " if row.get("note") else "") + rest[0]
    else:
        old, new = rest
        assert row[field].count(old) == 1, (uid, field, old[:40], row[field].count(old))
        row[field] = row[field].replace(old, new)
for name, rows in files.items():
    for row in rows:  # the page mark must still be found once in the Hebrew
        ps = row.get("pageStart")
        if ps and ps.get("before"):
            assert row["he"].count(ps["before"]) == 1, (row["id"], "pageStart.before")
    (DATA / name).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(EDITS), "edits applied in", len(files), "files")
