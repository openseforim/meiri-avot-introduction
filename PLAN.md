# Menaḥem ha-Meiri, Introduction to Avot

## Editorial decision · 08-Dec-2026

Use the Berkeley copy of Stern's Vienna 1854 *Beit ha-Beḥirah* as the pilot's base witness. Its opening is legible and its introduction ends intact. The Harvard copy is the same edition and is useful for checking individual impressions where both copies preserve the relevant text. It cannot establish textual variants between editions. Palagi's Salonica 1821 remains the first edition and the priority comparison witness when a legible copy is available.

Stern explains in his preface that he worked from a copy of the Salonica edition acquired from Naḥman Nathan Coronel. He omitted Palagi's separate commentary, retained selected interventions, and distinguished Palagi's material typographically. In the pilot, keep the embedded editorial notes outside Meiri's paired reading rows, with attribution based on the printed editorial notice and note marks. Compare [Stern's preface](https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq=7) and [the notice above Meiri's opening](https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq=19).

## Pilot extent

Start with Meiri's opening formula on folio 1r. End on folio 2r immediately before ומעתה נתחיל, where Meiri moves from his rationale and account of his sources to the chronological narrative beginning with Adam. This covers three scanned sides, [19](https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq=19), [20](https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq=20), and [21](https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq=21).

Use the [Wikisource revision 3073323](https://he.wikisource.org/w/index.php?title=מאירי_על_הש%22ס/אבות/פתיחה&oldid=3073323) as the starting transcription and retain CC BY-SA 4.0 attribution. The source edition of that transcription is unverified. Wikisource and Stern share the correction from the fifth to the sixth millennium in the same position near the end (Berkeley sequence 54). This is evidence of a relationship to the Stern reading, while the immediate transcription source is unknown. Initial comparisons reveal expansions of abbreviations and substitutions in Wikisource, as well as editorial notes present in small type in Stern and absent at the corresponding points in Wikisource. Resolve the passage from the higher-quality page images during collation.

## Reference checks already run

Compared the local Sefaria text of Avot 1:1 through 6:1 at each chapter opening, plus Avot 5:20 for the saying on brazenness. Sefaria's Avot places the saying after Judah ben Tema, whereas Meiri reports a baraita ascribed to Rabbi Judah the Patriarch. The parallel in Berakhot 17a attributes the saying about flourishing in Torah to Rabbi Yoḥanan, whereas Meiri reports it in the name of Rabbi Judah ben Bava. These are parallels with different attributions.

Checked Bava Kamma 30a, Megillah 14a, Sukkah 28a, and Yevamot 62b against the Hebrew and Aramaic of the relevant folios. In Yevamot the count is twelve thousand *pairs* of students. Meiri says twelve thousand students at this point. Checked Isaiah 51:1, Psalms 25:14, Genesis 5:1, Joshua 24:1 and 24:31, Judges 3:9, and Jeremiah 3:14. Verse numbers follow Sefaria. The local corpus has no Avot de-Rabbi Natan file. The added step from elders to judges and from judges to prophets is attested in recension B, chapter 1. See [the 1887 Schechter edition](https://upload.wikimedia.org/wikipedia/commons/2/2d/Avot-de-Rabbi-Natan-Schechter-1887-HB38247.pdf#page=36). The full allusion inventory remains open.


## Pilot delivered · 08-Dec-2026

The local reader covers 14 bilingual sense units and contains ten textual and reference notes. Units p05 and p11 are allowed to cross a folio boundary to keep their sentences intact. Their notes give the word at the boundary or the adjacent words. The scan panel opens the new folio from its marker in the same unit.

- `data/units.json` stores the paired Hebrew and English, folios, and notes.
- `data/wikimedia-changes.csv` records 98 edit groups in reading order from the Wikisource pilot passage to the displayed Hebrew. These include punctuation, spelling and abbreviation differences, as well as references moved out of the Hebrew line. The comparison treats equivalent quote marks and whitespace as typography. It groups nearby unmatched words, so the total is a count of change entries.
- `py -3.13 scripts/build_site.py` generates the reader and runs the shared post-build. `py -3.13 scripts/preview.py` serves it at http://127.0.0.1:8769/meiri-avot-introduction/. The preview registers the new slug in the copy of the shared script it serves. The shared Open Seforim checkout is untouched.
- Browser checks confirmed the home-page entry point, desktop alignment, Hebrew before English at 390 px, and a loaded scan-panel image for f. 2r. File checks confirmed all 14 pairs, the 10 note destinations, 98 CSV records, and that the three generated scan images are byte-for-byte copies of the Berkeley images.

### Review points

- **Hebrew and translation.** The wording around סדר in p06, the incomplete phrase במעלת in p08, and the syntax of והרואה ממנו in p14 are difficult. The reader flags each and uses square brackets where English words are supplied. The opening siglum of the small-type note in p03 remains indistinct. No personal name in this pilot remains unidentified.
- **Unit size.** Several passages remain a full argument or an uninterrupted quotation rather than being broken at every sentence. Judge whether those rows are comfortable on a phone.
- **Palagi’s notes.** The pilot puts the identifiable note in the apparatus linked from its passage. Stern retained selected annotations. A complete account of what Palagi wrote requires the Salonica copy.
- **Title and slug.** The proposed public title is *Introduction to Avot*, with *Seder ha-Kabbalah* as the alternate title in descriptive material. The local slug is `meiri-avot-introduction`.
- **Second edition.** Harvard and Berkeley are two copies of Vienna 1854. The pilot makes no claim to have established variants against Salonica 1821.

## Review · 08-Dec-2026 (Claude)

A review of the four published sections (39 units, ff. 1r–3v), after GPT's run.

- **Scan resolution.** The Berkeley images in `openseforim-scans/scans/meiri-avot-introduction/berkeley-1854/` are the viewer's small images, about 600 × 967 px. That is too small to collate a dense Hebrew page with confidence. The Harvard PDF holds full-size images (about 2,024 × 3,700 px) of the same edition, with the line ends cut on some pages. **For the next sections, read the Hebrew on the Harvard images first, and use Berkeley for the cut line ends**, or get the full-size Berkeley images (HathiTrust: Download, this page, full size).
- **Hebrew checked on the Harvard images:** eight lines with the doubtful readings (בעין האנושי, נמרוד, שאם כל זה, הלומד, והרואה ממנו and the lines beside them). All five readings stand as printed. Two small differences were corrected (ללידתינו in p14; מהכונ׳ in b03-06). The rest of the Hebrew was read for sense only, not letter by letter against the scan. The Harvard PDF's own text layer is too broken (cut line ends, lines out of order) for an automatic comparison.
- **Probable misprints in Stern, now named in the notes:** בעין for במין (b02-01); עם for אם (b03-06), answered by אם לשנות האדם.
- **References added,** each checked in the local corpus: Proverbs 23:9 (p07); Judges 2:7, the source of the plural ויעבדו (p10); II Samuel 14:13 (b03-01); Deuteronomy 32:29 (b03-02); Avodah Zarah 9a, the source of "fifty-two" and "two thousand" (b03-03, b03-04); Ezekiel 22:24 and Isaiah 9:4 (b04-02). The other references were read and look right; they were not all looked up again.
- **Markup.** Sections 3–4 wrote references as plain brackets; they now carry the `ref: ` mark like sections 1–2 (`scripts/apply_review_claude_1.py`).
- **Reader.** `pilot.html` is now `opening.html` (a redirect keeps the old address). The catalogue title has the author, like the other readers. The status gives the extent: 6 of 36 pages.
- **Open:** the Salonica 1821 witness; the incomplete במעלת in p08 (the Harvard line end is cut there); a full letter-by-letter collation of ff. 1r–3v on full-size images.

## Review · 08-Dec-2026 (Claude), second round

A review of the 13 sections that GPT added after the first review (batches 05–17, 155 units, ff. 3v–11r). All units were read, Hebrew against English. 64 edits are in `scripts/apply_review_claude_2.py`.

- **The Hebrew follows Wikisource more than the notes say.** Of about 30 lines read on the full-size Harvard images, 6 differed from the reader's Hebrew: למלאכת השמים and the dropped words בפרק חלק (b06-04), ויעבוד (b06-09), a garbled editor's note (b11-02, now read in full), וכן **לא** הזכרנו (b15-07, where the note said the opposite of the print), two typing errors (b17-02). These are corrected. **The rest of ff. 3v–11r is not collated line by line.** A statement "Stern prints …" in a note is confirmed only where the note says "(scan)".
- **The Harvard images cut the top lines** of some pages (ff. 5v, 7v) as well as the line ends. The Berkeley images supplied those lines.
- **Translation errors corrected:** ודי״ט read as "Yom Tov [Beitzah]" (it is a folio number, Taanit 19a; b14-08); פסח שני read as a chapter name (it is the medieval name of the second part of Pesaḥim; b10-06); גדולי הרבנים as "the leading commentators" (Rashi; b09-09); זקנו as "an ancestor" (grandfather; b15-01); dropped words שלא כסדר זמן תולדותם (b14-13); a sentence end moved to the wrong unit (b13-08/09); וכשראו הדרו ונשאו (b08-10); a translator's hedge inside the text (b12-08).
- **Terms made uniform:** גדולי המחברים is "the greatest of the authors [Maimonides]" (was "the foremost of the codifiers"); ספר הקבלה is Sefer ha-Kabbalah; Yoḥanan (was Yochanan in two places).
- **Where the print is wrong or doubtful, the English now follows the print** and the note gives the parallel (מותרת, b09-07; ר׳ יהודה בר אבא, b12-12). Two exceptions, each with a note: בעד חכם, read as בעם חכם (b06-02), and מלכות אשכנז ורומה אלכסנדרה, read as מלכה אשתו ושמה אלכסנדרה (b12-05). Both are my conjectures.
- **References added or corrected,** each looked up in the local corpus: I Samuel 1:22 and Isaiah 48:17 (b06-08); Deuteronomy 4:6 (b06-02); Berakhot 2b for Rabbi Judah and Bava Kamma 103b for the "pious man" (b15-03); Mishnah Shekalim 4:7 for Rabbi Papias (b16-06); Mishnah Sotah 5:1 (b17-03); Elyehoenai ben Ha-Kof, Mishnah Parah 3:5 (b12-10).
- **Not done:** the `batch-NN-wikisource-changes.csv` files do not have the six Hebrew corrections (the script that makes them is not in the repository). Tractate names are italic in some sections and plain in others. The editor's notes (א״ה) are translated in the text in section 17 and summarised in the notes elsewhere.
- **Open, in order of value:** (1) a line-by-line collation of ff. 3v–11r on full-size images; (2) the Salonica 1821 witness; (3) one rule for the editor's notes.

## Review · 08-Dec-2026 (Claude), third round: collation

The Hebrew of sections 5–17 (ff. 3v–11r, Berkeley seq 24–39) was read line by line against the full-size Harvard images. 40 edits are in `scripts/apply_review_claude_3.py`.

- **Result.** 27 places in the Hebrew differed from the print in more than spelling (three of them typing errors). Most are single words (והוא for וזהו, שבזמן for שמזמן, a dropped or added word). The Wikisource text also has silent corrections of the print, now undone in the Hebrew and named in a note: בד׳ של תענית (b14-08), בפ״ג for Peah 2:4 (b15-05).
- **Changes of sense, with the English corrected:** ליחזקאל בר בוזי, without כהנא (b08-02); שבזמן אנשי כנה״ג, "in the time of" (b09-10); the verse נדר נזיר להזיר לה׳, without בישראל (b09-12); והוצרכו לכך ע״י איזה שקנטר, one clause and not two alternatives (b10-06); ושני בתי דינין של ג׳, two courts of three, as in the Tosefta (b11-09); ר׳ אלעזר ן׳ חסמא (b14-04); the editor's words בכתובות לא נמצא שום רמז מזה כלל (b14-05).
- **An error of the second round, reversed.** The print reads כמ״ש בפרק תפלת השחר (b11-06). GPT's "in the chapter The Morning Prayer" was right; the Hebrew בברכות was Wikisource's.
- **Not corrected by design:** plene and defective spellings, abbreviation marks, the print's forms of names (יאודה, יאושע), ר׳ against רבי.
- **Limits.** The Harvard images cut the top two or three lines of most pages and one to four letters at the line ends. Those lines (the units at the page tops of ff. 4r–11r) were read only for sense on the small Berkeley images. Small-type folio numbers in the catalogue (sections 15–17) were compared only where the reader's number was doubtful: Orlah (b15-14), Ma'aserot 3:8 (b16-02), Eruvin 82b (b16-05), Sotah (b17-07) and Zavim (b14-06) stay as they were, not confirmed.
- **Open:** full-size Berkeley images for the cut lines; the Salonica 1821 witness; the `batch-NN-wikisource-changes.csv` files, which do not have these corrections.

## Batch 18 (Seder Nezikin) · 08-Dec-2026 (Antigravity / Gemini)

Added `data/batch-18.json` (8 units, entries 103–137, folio 11v, Berkeley seq 40), covering Bava Kamma, Bava Metzia, Makkot, Eduyot, and Avot.

- **Collation:** Transcribed and collated line by line from the full-size Harvard PDF images (seq 40), with the Berkeley image (`seq-040.png`) supplying the top lines cut by Harvard (Bava Kamma through Eduyot 109) and line-edge letters.
- **References checked** against the local Sefaria corpus: Bava Kamma 114a; Bava Metzia 83a (Stern prints 83b) and 93b (Yadua the Babylonian, where Stern prints שם); Makkot 23b; Mishnah Eduyot 2:5 (Stern prints 5:7 for Joshua ben Matya), 5:6, 6:2, 7:5, 7:8, 8:1–2; Pirkei Avot 1:2–3, 1:17, 2:2, 2:4, 2:8, 3:6, 3:11, 4:4–5, 4:7, 4:9, 4:15–16, 4:19–21, 5:20, 5:22–23, 6:2, 6:9; Sanhedrin 26a and Mishnah Oktzin 3:12 (in Stern's editor's notes).
- **Print peculiarities preserved and noted:** `קי״א` (111) printed for `קי״ז` (117) on Simeon the Righteous (`b18-06`); `באו׳ ך׳`, `ממנו וכ ולא`, and `שהעידו` in the long editorial note on `b18-04`.
- **Editor's notes:** Translated inline with `[Stern’s editor]`, following section 17 (`batch-17.json`).
- **Wikisource diff:** Saved Wikisource revision 3073323 to `data/wikisource-3073323.txt`, cross-checked `b18-04` (resolving `להרשב״ץ` and `הרמ״ל בה׳ ת״ת רפ״ז` in the small Rashi type), and generated `data/batch-18-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 19 (Seder Kodashim and Seder Toharot) · 08-Dec-2026 (Antigravity / Gemini)

Added `data/batch-19.json` (8 units, entries 138–153, folios 11v–12r, Berkeley seqs 40–41), completing Meiri's catalogue of Tannaim in the Mishnah.

- **Collation:** Baseline from `data/wikisource-3073323.txt` (lines 175–192), collated line by line against Harvard PDF seqs 40–41 and Berkeley `seq-040.png` / `seq-041.png`. Restored print readings including `יוסף ן׳ חנני`, `בהרי מכואר`, `דלעא`, `דפ״ק`, `פ״ג מ״ה` (Yadayim 3:5), `דורמסקים`, and `כל א׳ משניהם`.
- **References checked** against the local Sefaria corpus: Zevachim 2a, Chullin 32a, Temurah 22b, Beitzah 32b, Keritot 25a, Tamid 30b, Mishnah Middot 2:6 (Stern cites 2:5), Mishnah Kinnim 3:6, Mishnah Tahorot 7:9, Mishnah Mikvaot 2:10, Mishnah Makhshirin 1:3, Mishnah Yadayim 3:5 & 4:3, Mishnah Oktzin 3:12, Mishnah Parah 3:5.
- **Wikisource diff:** Generated `data/batch-19-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 20 (Tannaim in Baraitot: Zeraim and Moed) · 08-Dec-2026 (Antigravity / Gemini)

Added `data/batch-20.json` (9 units, introductory paragraph + entries 1–40, folios 12r–12v, Berkeley seqs 41–42).

- **Collation:** Baseline from `data/wikisource-3073323.txt` (lines 193–236), collated line by line against Harvard PDF seqs 41–42 and Berkeley `seq-041.png` / `seq-042.png`. Restored print readings including `פ״ד` (R. Mona), `דוסאי (פ״ג)`, `איסי הבבלי`, `שיניה`, `פ״ג` (printed for `כ״ג`, entry 23), `ג״ל` (reversed for `ל״ג`, entry 33), `ספי״ו`, `אבקולס`, `ר׳ יוחנן בן אליעזר ן׳ קוסריון`, and `סב״פ` (transposed for `ספ״ב`).
- **References checked** against the local Sefaria corpus: Shabbat 134a, Horayot 13b, Gittin 65b, Sukkah 27b.
- **Wikisource diff:** Generated `data/batch-20-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 21 (Tannaim in Baraitot: Nashim, Nezikin, and Kodashim) · 08-Dec-2026 (Antigravity / Gemini)

Added `data/batch-21.json` (7 units, entries 41–65, folios 12v–13r, Berkeley seqs 42–43).

- **Collation:** Baseline from `data/wikisource-3073323.txt` (lines 238–264), collated line by line against Harvard PDF seqs 42–43 and Berkeley `seq-042.png` / `seq-043.png`. Confirmed Stern omits entry 43 (Ketubot, supplied in Wikisource); preserved Stern's reversed numerals (`ב״ן`, `ג״ן`, `ד״ן`, `ז״ן`, `ח״ן`, `ט״ן`), chapter numbers (`פ״ד` / `ספ״ד` in Kiddushin, `פ״ד` in Sanhedrin 53, `פ״י` in Shevuot 56), and `פ״ד מי״ב` (Avot 4:12) in entry 62's editorial note.
- **References checked** against the local Sefaria corpus: Sotah 4a, Pirkei Avot 4:12.
- **Wikisource diff:** Generated `data/batch-21-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Editorial rule for Stern's editor's notes · 08-Dec-2026 (owner decision)

Per Ezra Brand's decision, Stern's parenthetical editorial notes (`א״ה …`) are separated from Meiri's text:
- **English:** Moved out of the main English reading line into the bottom numbered footnotes (`note`) for batches 18–21 and all subsequent batches (`build_site.py` now renders `[ref: …]` links inside `note`).
- **Hebrew:** Retained verbatim in the base-witness text, but automatically styled in smaller muted type (`.editor-note-he` in `docs/style.css`) across all pages to mirror Stern's small Rashi type.

## AlHaTorah comparison check · 08-Dec-2026 (Gemini 4 Argon)

Checked `https://mishna.alhatorah.org/Dual/Meiri/Avot/0` as a comparison witness. Its text (credited to Rabbi Dov Goldstein / `tora.co.il`, copyrighted) belongs to the same Stern-derived digital family as Wikisource revision 3073323, with the 41 `א״ה` editorial notes separated into a side panel and parenthetical citations expanded. Noted on the reader's user-facing pages (`index.html`, section footers, and `README.md`) alongside attribution for Gemini 4 Argon (Google) on sections 18 onward.

## Batch 22 (Tannaim in Baraitot: Toharot) · 08-Dec-2026 (Gemini 4 Argon)

Added `data/batch-22.json` (6 units, entries 66–82 + Stern's editor's 1.5-page supplementary appendix, folios 13r–14r, Berkeley seqs 43–45), completing the entire Tannaim catalogue (both Mishnah and Baraitot).

- **Collation:** Collated against Harvard PDF seqs 43–45 and Berkeley `seq-043.png`–`seq-045.png`. Restored `פתירוס` (entry 69), `ר׳ חנן` (entry 71), `פ״ח` (entry 75), and noted skipped entry 80.
- **References checked** against local Sefaria: Nazir 56b, Bekhorot 10b.
- **Editor's notes:** Moved into footnotes; the 1.5-page editorial supplement (`b22-06`, ff. 13v–14r) is kept verbatim in Hebrew in muted `.editor-note-he` styling and summarized clearly in English and footnote.
- **Wikisource diff:** Generated `data/batch-22-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 23 (Other Baraitot, the Mishnah, and the Transition to the Amoraim) · 08-Dec-2026 (Gemini 4 Argon)

Added `data/batch-23.json` (10 units, folios 14r–15v, Berkeley seqs 45–48).

- **Collation:** Collated against Harvard PDF seqs 46–47 and Berkeley `seq-045.png`–`seq-048.png`. Restored `אמוראים` (`b23-01`), `חידוש` (`b23-02`), `דפ״ה ע״א` (Chullin 85a, `b23-05`), `שנטעו` (`b23-08`), `ור׳ נתן` without `רבי` (`b23-09`), and `כרבי` (`b23-10`).
- **References checked** against local Sefaria: Bava Batra 2a, Chullin 7a, 65a, 85a, 141a, Nedarim 41a, Eruvin 16b, 50b, Sanhedrin 86a, Ketubot 69b, Taanit 21a, Sukkah 28a, Bava Metzia 33a, 86a, Horayot 13b, Berakhot 28a, Beitzah 31a, Yevamot 43a, Mishnah Kelim 13:8, Mishnah Avot 2:2.
- **Wikisource diff:** Generated `data/batch-23-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 24 (The Amoraim and the Savoraim) · 08-Dec-2026 (Gemini 4 Argon)

Added `data/batch-24.json` (5 units, folios 15v–16r, Berkeley seqs 48–49).

- **Collation:** Collated against Harvard PDF seq 49 and Berkeley `seq-048.png` / `seq-049.png`. Preserved Stern's lacuna after `ושמואל`, `יקי״א ע״ב`, `השל״ח`, `כ״ח`, `מדי כתיל`, omission of `ומר בבא`, and `דט״י ע״א`.
- **References checked** against local Sefaria: Ketubot 106a, Chullin 111b, I Kings 22:36.
- **Wikisource diff:** Generated `data/batch-24-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 25 (The Geonim) · 08-Dec-2026 (Gemini 4 Argon)

Added `data/batch-25.json` (3 units, folios 16r–16v, Berkeley seqs 49–50).

- **Collation:** Collated against Harvard PDF seqs 49–50 and Berkeley `seq-049.png` / `seq-050.png`. Preserved Stern's `סיירא`, `ענן ושמואל`, `לארץ ספרד`, dittography on R. Sherira, `ועיניו רואות גדול`, and `מע׳ ס׳` in the editorial note on Saadia.
- **References checked:** Job 7:9.
- **Wikisource diff:** Generated `data/batch-25-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Batch 26 (The Rabbanim and Colophon) · 08-Dec-2026 (Gemini 4 Argon)

Added `data/batch-26.json` (10 units, folios 16v–18v, Berkeley seqs 50–54), completing all 36 pages (ff. 1r–18v) of Meiri's *Introduction to Avot*.

- **Collation:** Collated against Harvard PDF seq 50 and Berkeley `seq-050.png`–`seq-054.png` (Harvard PDF ends mid-section before seq 51, per `SOURCES.md`). Preserved Stern's `אביותום`, `מאוסר (מעושה)`, `בסימן של אותה שנה`, `תתפ״ג`, `מרגטינבור״ק`, `אדוני רבי מו״הר` (without Wikisource's `סיני ועוקר הרים`), and `(החמישי) [הששי]` in the colophon.
- **References checked:** Exodus 33:11, Isaiah 11:9, Psalms 144:14, Proverbs 30:29, Genesis 9:19, Jeremiah 3:14, Job 11:9, Proverbs 8:9, Job 28:11, Psalms 48:3, Joshua 10:13, Song of Songs 2:8, Ezekiel 17:8, Isaiah 59:20, Zechariah 3:7.
- **Wikisource diff:** Generated `data/batch-26-wikisource-changes.csv` via `scripts/make_wikisource_changes.py`.

## Reader corrections · 24-Dec-2026 (Claude)

Two slips in the English, reported by a reader. Both Hebrew readings were confirmed on the Berkeley scan.

- **b23-09** (f. 14v, seq 46): תריסר is "twelve facets" (was "thirteen", the number in the Gemara, Nedarim 41a). The English follows the print and a new note gives the parallel.
- **b26-10** (f. 17r, seq 51): the English now has או רבו ("or most of it") and the second מהם, which starts a new item in the list ("and from some, works on the Talmud itself …").
