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
