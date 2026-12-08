"""Review of 08-Dec-2026 (Claude), second round: sections 5-17 (ff. 3v-11r), after GPT's run.
Readings marked 'scan' were read on the full-size Harvard images (Berkeley for the page tops Harvard cuts).
References were looked up in the local Sefaria corpus. Run once: py -3.13 scripts/apply_review_claude_2.py"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
DATA = Path(__file__).resolve().parents[1] / "data"

AUTHORS = "‘The greatest of the authors’ is Meiri’s name for Maimonides."

# (batch, unit id, field, old, new). Field 'note+' adds a sentence to the note (or makes the note).
EDITS = [
 # ---- 05 Moses and prophecy
 ("05", "b05-05", "en", "in one of our works", "in some of our works"),
 # ---- 06 Moses to Joshua
 ("06", "b06-02", "en", "You may well wonder, as a wise person, how they persisted so long in error, generation after generation.",
  "You may well wonder at a wise [people] [ref: cf. Deuteronomy 4:6], how they persisted so long in error, generation after generation."),
 ("06", "b06-02", "note+", "Stern prints בעד חכם (scan). It is perhaps a misprint for בעם חכם, ‘at a wise people,’ which the English follows."),
 ("06", "b06-03", "en", "But know that the common people are naturally inclined to believe in what they have apprehended, more than one who withholds belief in what he does not apprehend.",
  "But know that the common people are by nature nearer to believing in what they have apprehended than to believing in what they do not apprehend."),
 ("06", "b06-03", "note+", "Stern prints יותר מי שאינו מאמין במה שאינו משיגו (scan), which is awkward. The English gives the sense that the comparison requires."),
 ("06", "b06-04", "he", "לקטר למלכת השמים", "לקטר למלאכת השמים"),
 ("06", "b06-04", "he", "והוא שנאמר לאחד מן החכמים אי הוית", "והוא שנאמר לאחד מן החכמים בפרק חלק (דק״ב) אי הוית"),
 ("06", "b06-04", "en", "This is what was said to one of the sages:", "This is what was said to one of the sages in the chapter Ḥelek:"),
 ("06", "b06-04", "note+", "Stern prints למלאכת השמים (scan), a known variant spelling. The local text of Jeremiah 44:18 has למלכת. Meiri names the chapter, Ḥelek. The folio number in parentheses is the editor’s."),
 ("06", "b06-08", "en", "He appeared there before the Lord and remained there forever.",
  "He appeared there before the Lord and remained there forever [ref: cf. I Samuel 1:22]."),
 ("06", "b06-08", "en", "guiding them in life and teaching them for their benefit.",
  "guiding them in life and teaching them for their benefit [ref: cf. Isaiah 48:17]."),
 ("06", "b06-09", "he", "ויעבדו ישראל", "ויעבוד ישראל"),
 # ---- 07 Judges and First Temple
 ("07", "b07-08", "en", "The great leaders of our community in Narbonne are also held,", "Our great nesi’im in Narbonne are also held,"),
 # ---- 08 Ezra and the Great Assembly
 ("08", "b08-10", "en", "When Alexander saw his splendor, he honored him because", "When Alexander saw him, he honored and exalted him, because"),
 # ---- 09 Oral transmission
 ("09", "b09-07", "en", "First, a daughter’s co-wife is forbidden to the brothers.", "First, a daughter’s co-wife is permitted to the brothers."),
 ("09", "b09-07", "note", "Stern prints מותרת, “permitted.” The translation follows Yevamot 16a, which has אסורה, “forbidden,” in Haggai’s ruling. The printed Hebrew is retained.",
  "Stern prints מותרת, ‘permitted’ (scan), and the English follows the print. In Yevamot 16a Haggai’s ruling is אסורה, ‘forbidden.’"),
 ("09", "b09-09", "en", "as the leading commentators explain there. In the Commentary on the Mishnah I found that the foremost of the codifiers places",
  "as the greatest of the rabbis [Rashi] explains there. In the Commentary on the Mishnah I found that the greatest of the authors [Maimonides] places"),
 ("09", "b09-09", "note+", "‘The greatest of the rabbis’ is Meiri’s name for Rashi, and ‘the greatest of the authors’ is his name for Maimonides."),
 # ---- 10 Antigonus to Hillel
 ("10", "b10-02", "en", "Yose ben Yochanan", "Yose ben Yoḥanan"),
 ("10", "b10-06", "en", "The story is told in the chapter “The Second Passover” [ref: Pesachim 66a].",
  "The story is told in the Talmud, in Pesaḥ Sheni [ref: Pesachim 66a]."),
 ("10", "b10-06", "note+", "Pesaḥ Sheni, ‘the second Pesaḥ,’ is the medieval name for the part of tractate Pesaḥim on the paschal offering (chapters 5–9)."),
 ("10", "b10-10", "en", "as we explained in our commentary on Horayot", "as we explained in this work of ours, on tractate Horayot"),
 # ---- 11 Hillel and Shammai
 ("11", "b11-02", "he", "ור׳ חייא […] גדולי המתוכחים לו […] להלן)", "ור׳ הוא היה ששי להלל כדעת גדולי המחברים או שביעי להלל כדעת רבינו המח׳ ז״ל לקמן)"),
 ("11", "b11-02", "pageStart.before", "המתוכחים לו", "המחברים או שביעי"),
 ("11", "b11-02", "note", "A few words in the remainder are unclear in the scan.",
  "The editor adds that Rabbi was sixth from Hillel on Maimonides’ count, or seventh on Meiri’s count below (read on the Harvard and Berkeley scans)."),
 ("11", "b11-02", "en", "That is, Rav Huna, the leader in Babylonia,", "That is, Rav Huna, the nasi in Babylonia,"),
 ("11", "b11-05", "en", "who was killed with the royal martyrs", "who was killed with those executed by the [Roman] government"),
 ("11", "b11-06", "en", "as stated in the chapter “The Morning Prayer” [ref: Berakhot 27b; 28a]", "as stated in Berakhot [ref: Berakhot 27b; 28a]"),
 ("11", "b11-07", "en", "The foremost of the codifiers wrote", "The greatest of the authors [Maimonides] wrote"),
 ("11", "b11-07", "note", "Meiri’s ‘foremost of the codifiers’ is Maimonides.", AUTHORS),
 ("11", "b11-11", "en", "Yose ben Yochanan", "Yose ben Yoḥanan"),
 # ---- 12 Second Temple rulers
 ("12", "b12-05", "en", "After him came the rule of Ashkenaz and Rome, Alexandra, for about two years.",
  "After him [his wife] reigned, [whose name was] Alexandra, for about two years."),
 ("12", "b12-05", "note", "Stern’s phrase about Ashkenaz, Rome, and Alexandra is difficult. Wikisource substitutes a sentence stating that Yannai’s widow Alexandra ruled for nine years. The translation gives the printed words.",
  "Stern prints מלכות אשכנז ורומה אלכסנדרה, ‘the kingdom of Ashkenaz and Rome, Alexandra,’ which has no sense here. It is probably a corruption of מלכה אשתו ושמה אלכסנדרה, ‘his wife reigned, and her name was Alexandra’: the letters are close. The English follows that reading. Wikisource substitutes a sentence stating that Yannai’s widow Alexandra ruled for nine years."),
 ("12", "b12-06", "en", "And in the Seder ha-Kabbalah we find that there was [a reign] among them.",
  "And yet in Sefer ha-Kabbalah we find that there was [a reign] among them."),
 ("12", "b12-08", "en", "It follows [in Meiri’s argument] that he is a different person", "If so, he is a different person"),
 ("12", "b12-08", "en", "as we have explained in our commentary on the last chapter of Sotah", "as we have explained in this work, on the last chapter of Sotah"),
 ("12", "b12-09", "en", "the foremost of the codifiers wrote", "the greatest of the authors [Maimonides] wrote"),
 ("12", "b12-09", "note+", AUTHORS),
 ("12", "b12-10", "note+", "The name meant is probably Elyehoenai ben Ha-Kof (Mishnah Parah 3:5): אליהו is its first half, and Wikisource’s bracket supplies the rest."),
 ("12", "b12-12", "en", "Rabbi Judah ben Bava, and many others", "Rabbi Judah bar Abba, and many others"),
 ("12", "b12-12", "note+", "Stern prints ר׳ יהודה בר אבא (scan). On this name and Rabbi Judah ben Bava, see the editor’s discussion at entry 91 of the catalogue."),
 # ---- 13 Tannaim after the destruction
 ("13", "b13-07", "en", "Rabbi Eleazar ben Shammua, Rabbi Akiva, Rabbi Judah ben Dama, and Rabbi Judah the Baker were killed because of the anger provoked by Bar Koziva.",
  "Rabbi Eleazar ben Shammua, and Rabbi Akiva were killed because of the anger over Bar Koziva, and also Rabbi Judah ben Dama and Rabbi Judah the Baker."),
 ("13", "b13-08", "en", "and Symmachus, and many others besides.", "and Symmachus."),
 ("13", "b13-09", "en", "Many of those mentioned lived long enough", "There were many besides these. Many of those mentioned lived long enough"),
 ("13", "b13-12", "en", "according to what is found in the Seder ha-Kabbalah", "according to what is found in Sefer ha-Kabbalah"),
 # ---- 14 Identifying the Tannaim
 ("14", "b14-03", "en", "the foremost of the codifiers, of blessed memory,", "the greatest of the authors [Maimonides], of blessed memory,"),
 ("14", "b14-03", "note", "The codifier Meiri is discussing is Maimonides.", AUTHORS),
 ("14", "b14-08", "en", "in the third chapter of Taanit [ref: Mishnah Taanit 3:7], in Yom Tov [Beitzah] [ref: Beitzah 21b], and in the first chapter",
  "in the third chapter of Taanit, f. 19 [ref: Mishnah Taanit 3:7; Taanit 19a], and in the first chapter"),
 ("14", "b14-08", "note", "The Beitzah passage is a baraita in the Babylonian Talmud. It is in chapter 2 there. Meiri’s phrase groups it with his third-chapter reference to Taanit.",
  "Stern prints ודי״ט in the large type after ‘Taanit.’ It is a folio reference, ‘and f. 19’: the mishnah that names Simeon the Timnite (Taanit 3:7) is on Taanit 19a, and entry 71 of the catalogue cites it the same way. The Mishnah has no Simeon the Timnite in Beitzah (Yom Tov)."),
 ("14", "b14-13", "en", "I decided to list them in the order of the tractates,", "I decided to list them not in the order of their time but in the order of the tractates,"),
 # ---- 15 Zeraim
 ("15", "b15-01", "en", "an ancestor of our holy Rabbi", "the grandfather of our holy Rabbi"),
 ("15", "b15-03", "en", "9. Rabbi Judah [ref: Berakhot 2a]", "9. Rabbi Judah [ref: Berakhot 2b]"),
 ("15", "b15-03", "en", "‘It happened that a certain pious man …’.", "‘It happened that a certain pious man …’ [ref: Bava Kamma 103b]."),
 ("15", "b15-03", "note+", "For the ‘pious man’ Stern cites Bava Kamma 113. The statement is on 103b."),
 ("15", "b15-07", "he", "וכן הזכרנו בכללם ליהושע", "וכן לא הזכרנו בכללם ליהושע"),
 ("15", "b15-07", "en", "We likewise mentioned Joshua ben Gamla among them, in Yevamot [ref: Yevamot 61a], where he betrothed",
  "Likewise we did not include Joshua ben Gamla, in Yevamot [ref: Yevamot 61a], who betrothed"),
 ("15", "b15-07", "note", "Stern reads ‘we likewise mentioned’ for Joshua ben Gamla. The next clause groups the cases as reports of incidents that do not by themselves establish scholarship.",
  "Stern prints וכן לא הזכרנו, ‘likewise we did not include’ (scan), as the argument requires. Wikisource omits לא."),
 ("15", "b15-14", "en", "the foremost of the codifiers counted", "the greatest of the authors [Maimonides] counted"),
 ("15", "b15-14", "note", "‘The foremost of the codifiers’ is Maimonides.", AUTHORS),
 # ---- 16 Moed
 ("16", "b16-01", "en", "The foremost of the codifiers included him", "The greatest of the authors [Maimonides] included him"),
 ("16", "b16-01", "note+", AUTHORS),
 ("16", "b16-06", "note+", "The Mishnah names Rabbi Papias in Shekalim 4:7, in the next tractate of the list."),
 # ---- 17 Nashim
 ("17", "b17-02", "he", "דביון למח ששנינו", "דכיון למה ששנינו"),
 ("17", "b17-03", "note+", "The teaching of Zechariah ben Ha-Katzav is in Mishnah Sotah 5:1 (27b), the fifth chapter in the usual division."),
]

files = {}
for batch, uid, field, *rest in EDITS:
    name = f"batch-{batch}.json"
    rows = files.setdefault(name, json.loads((DATA / name).read_text(encoding="utf-8-sig")))
    row = next(r for r in rows if r["id"] == uid)
    if field == "note+":
        row["note"] = (row["note"] + " " if row.get("note") else "") + rest[0]
    elif field == "pageStart.before":
        assert row["pageStart"]["before"] == rest[0], uid
        row["pageStart"]["before"] = rest[1]
    else:
        old, new = rest
        assert row[field].count(old) == 1, (uid, field, old[:40], row[field].count(old))
        row[field] = row[field].replace(old, new)
for name, rows in files.items():
    (DATA / name).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(EDITS), "edits applied in", len(files), "files")
