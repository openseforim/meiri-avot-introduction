# Introduction to Avot

Menaḥem ha-Meiri’s historical introduction to *Beit ha-Beḥirah* on *Avot*, also known as *Seder ha-Kabbalah*, in Hebrew and English.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/meiri-avot-introduction](https://openseforim.org/meiri-avot-introduction/)**

- **Status:** Complete · all 36 pages (ff. 1r–18v), through the Rabbanim and colophon
- **Cite:** Menaḥem ha-Meiri, Introduction to Avot, Open Seforim, ed. Ezra Brand, <https://openseforim.org/meiri-avot-introduction/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/meiri-avot-introduction/issues) on this repository.
<!-- end of top block -->

| Status | Extent |
| --- | --- |
| Collated and translated | Opening section, folios 1r–2r, 14 bilingual units |
| Collated and translated | Adam through the Dispersion, folios 2r–2v, 9 bilingual units |
| Collated and translated | Abraham, folios 2v–3r, 9 bilingual units |
| Collated and translated | From Isaac to Sinai, folios 3r–3v, 7 bilingual units |
| Collated and translated | Moses and Prophecy, folios 3v–4r, 10 bilingual units |
| Collated and translated | From Moses to Joshua, folios 4r–4v, 10 bilingual units |
| Collated and translated | The Judges and the First Temple, folios 4v–5r, 10 bilingual units |
| Collated and translated | Ezra and the Great Assembly, folios 5r–5v, 10 bilingual units |
| Collated and translated | Oral Transmission and the First Records, folios 5v–6r, 14 bilingual units |
| Collated and translated | From Antigonus to Hillel, folios 6r–7r, 15 bilingual units |
| Collated and translated | Hillel, Shammai, and the Two Houses, folios 7r–8r, 11 bilingual units |
| Collated and translated | Rulers and Sages of the Second Temple, folios 8r–8v, 13 bilingual units |
| Collated and translated | The Tannaim after the Destruction, folios 8v–9r, 13 bilingual units |
| Collated and translated | Identifying the Tannaim in the Mishnah, folios 9r–10r, 13 bilingual units |
| Collated and translated | The Tannaim in Seder Zeraim, folios 10r–10v, 15 bilingual units |
| Collated and translated | The Tannaim in Seder Moed, folios 10v–11r, 13 bilingual units |
| Collated and translated | The Tannaim in Seder Nashim, folio 11r, 8 bilingual units |
| Collated and translated | The Tannaim in Seder Nezikin, folio 11v, 8 bilingual units |
| Collated and translated | The Tannaim in Seder Kodashim and Seder Toharot, folios 11v–12r, 8 bilingual units |
| Collated and translated | Tannaim in Baraitot: Zeraim and Moed, folios 12r–12v, 9 bilingual units |
| Collated and translated | Tannaim in Baraitot: Nashim, Nezikin, and Kodashim, folios 12v–13r, 7 bilingual units |
| Collated and translated | Tannaim in Baraitot: Toharot, folios 13r–14r, 6 bilingual units |
| Collated and translated | Other Baraitot, the Mishnah, and the Transition to the Amoraim, folios 14r–15v, 19 bilingual units |
| Collated and translated | The Amoraim and the Savoraim, folios 15v–16r, 11 bilingual units |
| Collated and translated | The Geonim, folios 16r–16v, 9 bilingual units |
| Collated and translated | The Rabbanim and Colophon, folios 16v–18v, 30 bilingual units |
| Base witness | Berkeley copy of S. G. Stern’s Vienna 1854 edition |

The Hebrew starts from [Wikisource revision 3073323](https://he.wikisource.org/w/index.php?title=מאירי_על_הש%22ס/אבות/פתיחה&oldid=3073323) and is checked against the [Berkeley scan](https://babel.hathitrust.org/cgi/pt?id=uc1.a0000013912&seq=19). The Harvard scan is a second copy of the same edition; its full-size images were used for line-by-line collation (see PLAN.md). The text is also available on [AlHaTorah](https://mishna.alhatorah.org/Dual/Meiri/Avot/0) as a comparison witness. Collation with Palagi’s Salonica 1821 edition is pending a legible witness. The English is by GPT (OpenAI; sections 1–17, reviewed by Claude) and Gemini 4 Neon Medium (Google; sections 18 onward), directed by Ezra Brand. The introduction is 36 pages in Stern (ff. 1r–18v); all 36 pages are translated. Biblical numbering follows Sefaria.

The source units and Wikisource change logs are in the data folder. Batches 10–17 compare with the Wikisource page available on 08-Dec-2026. To build, run python 3.13 with scripts/build_site.py from the repository. The script uses the sibling openseforim-site checkout and pilot folio images in the sibling openseforim-scans repository. Run scripts/preview.py with Python 3.13 to preview the result.

The Hebrew and English are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The page scans are marked public domain by HathiTrust.

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared
build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not
committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit:
`py -3.13 -m pip install -e ../openseforim-kit`).
