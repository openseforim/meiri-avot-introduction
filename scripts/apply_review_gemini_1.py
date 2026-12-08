"""Harmonize inline Stern's editor's notes in batch-14.json and batch-17.json to bottom footnotes."""
import sys

sys.stdout.reconfigure(encoding="utf-8")

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

EDITS = {
    "batch-14.json": [
        (
            "b14-05",
            "en",
            "He likewise wrote that Rabbi Yose ben Ha-Meshullam is found only in Terumot. I also found him in the Mishnah in the third and sixth chapters of Ketubot [the printed editor: nothing of this is in Ketubot; read Bekhorot 3:3 and 6:1] [ref: Mishnah Bekhorot 3:3; 6:1].",
            "He likewise wrote that Rabbi Yose ben Ha-Meshullam is found only in Terumot. I also found him in the Mishnah in the third and sixth chapters of Ketubot [ref: cf. Mishnah Bekhorot 3:3; 6:1].",
        ),
        (
            "b14-05",
            "note",
            "Stern’s editor, following Sefer Yuḥasin, reads Bekhorot for Ketubot. The two Bekhorot passages name Rabbi Yose ben Meshullam. Meiri reports Terumot as Maimonides’ citation.",
            "Stern’s editor: Nothing of this is in Ketubot; following Sefer Yuḥasin, read Bekhorot [ref: Mishnah Bekhorot 3:3; 6:1] (Bekhorot 24b, 37a). Meiri reports Terumot as Maimonides’ citation.",
        ),
        (
            "b14-06",
            "en",
            "He likewise wrote that Rabbi Eliezer ben Judah of Bartota is found only in Megillah [the printed editor reads Orlah] [ref: Mishnah Orlah 1:4]. I also found him in the Mishnah in the third chapter of Tevul Yom [ref: Mishnah Tevul Yom 3:4] and the first chapter of Makhshirin, although “of Bartota” is absent in the latter.",
            "He likewise wrote that Rabbi Eliezer ben Judah of Bartota is found only in Megillah [ref: cf. Mishnah Orlah 1:4]. I also found him in the Mishnah in the third chapter of Tevul Yom [ref: Mishnah Tevul Yom 3:4] and the first chapter of Makhshirin, although “of Bartota” is absent in the latter.",
        ),
        (
            "b14-06",
            "note",
            "Stern’s editor found no corresponding passage in Makhshirin. He points instead to Avot 3:7, Oholot 3:5, Zavim 1:1, and Tevul Yom 3:5. In the modern text consulted, the Oholot and Zavim names lack the epithet ‘of Bartota’ and Zavim spells the given name Eliezer.",
            "Stern’s editor: ‘Megillah’ is a printer’s error for Orlah [ref: Mishnah Orlah 1:4]. He also found no corresponding passage in Makhshirin, pointing instead to Avot 3:7, Oholot 3:5, Zavim 1:1, and Tevul Yom 3:5. In the modern text consulted, the Oholot and Zavim names lack the epithet ‘of Bartota’ and Zavim spells the given name Eliezer.",
        ),
    ],
    "batch-17.json": [
        (
            "b17-02",
            "en",
            "91. Judah ben Abba. [Stern’s editor] I looked for Judah ben Abba in Yevamot and found only Rabbi Judah ben Bava. Perhaps Meiri had in mind the mishnah in which Neḥemiah of Beit Deli reports that Judah ben Bava alone permitted a woman to remarry on the testimony of one witness [ref: Yevamot 122a]. Meiri may have read ‘Abba’ in place of ‘ben Bava.’ In Sefer Yuḥasin, under yod, I found that Rabbi Judah ben Abba was a colleague of Rabbi Yose the Priest. The author wondered whether this was Rabbi Judah ben Bava, since the two have the same name and lived at the same time. With due respect, this surprises me. Maimonides lists Rabbi Judah ben Bava and Rabbi Judah ben Abba separately in the first chapter of his introduction to Zeraim, among the Tannaim named in the Mishnah. It follows that they are two people, and that also appears to be Meiri’s view.",
            "91. Judah ben Abba [ref: cf. Yevamot 122a].",
        ),
        (
            "b17-02",
            "note",
            "The long parenthesis is Stern’s editor’s discussion. It records a proposed variant while also giving grounds to preserve Meiri’s Judah ben Abba as a distinct name.",
            "Stern’s editor: I looked for Judah ben Abba in Yevamot and found only Rabbi Judah ben Bava; perhaps Meiri had in mind Neḥemiah of Beit Deli’s report on Yevamot 122a [ref: Yevamot 122a] and read ‘Abba’ for ‘ben Bava.’ In Sefer Yuḥasin (yod), the author wondered whether Rabbi Judah ben Abba (colleague of Rabbi Yose the Priest) was Rabbi Judah ben Bava; with due respect, this surprises me, since Maimonides lists both separately in his introduction to Zeraim, showing they are two distinct sages, which also appears to be Meiri’s view.",
        ),
        (
            "b17-05",
            "en",
            "In Nedarim. 96. Rabbi Neḥemiah [ref: Nedarim 31b]. [Stern’s editor: He has already appeared in Terumot, where Meiri included him as entry 36. He is also mentioned in Maasrot, Yoma, and Yevamot.]",
            "In Nedarim. 96. Rabbi Neḥemiah [ref: Nedarim 31b].",
        ),
        (
            "b17-05",
            "note",
            "Stern’s editor points to Mishnah Terumot, chapter 8 (8:7 in the linked numbering), Mishnah Maasrot 3:5, Yoma 60a, and Yevamot 50b.",
            "Stern’s editor: He already appeared in Terumot (entry 36, ch. 8; [ref: Mishnah Terumot 8:7]), and is also mentioned in Maasrot [ref: Mishnah Maasrot 3:5], Yoma [ref: Yoma 60a], and Yevamot [ref: Yevamot 50b].",
        ),
        (
            "b17-07",
            "en",
            "In Sotah. 98. Rabbi Eliezer son of Rabbi Yose the Galilean [ref: Sotah 27b]. 99. Rabbi Joshua ben Hyrcanus [ref: Sotah 27b]. 100. Rabbi Simeon ben Eleazar [ref: Sotah 48a]. [Stern’s editor] He was already named in Kilayim [ref: Mishnah Kilayim 9:8]. 101. Rabbi Ishmael ben Piavi. No teaching is quoted from him there. They say of him that when he died the splendor of the priesthood ceased [ref: Sotah 49a].",
            "In Sotah. 98. Rabbi Eliezer son of Rabbi Yose the Galilean [ref: Sotah 27b]. 99. Rabbi Joshua ben Hyrcanus [ref: Sotah 27b]. 100. Rabbi Simeon ben Eleazar [ref: Sotah 48a]. 101. Rabbi Ishmael ben Piavi. No teaching is quoted from him there. They say of him that when he died the splendor of the priesthood ceased [ref: Sotah 49a].",
        ),
        (
            "b17-07",
            "note",
            "Stern’s spelling is פיאבי. The Sotah text consulted spells it פאבי.",
            "Stern’s editor (entry 100): Rabbi Simeon ben Eleazar was already named in Kilayim [ref: Mishnah Kilayim 9:8]. For entry 101, Stern’s spelling is פיאבי; the Sotah text consulted spells it פאבי.",
        ),
    ],
}


def main() -> None:
    total = 0
    for filename, changes in EDITS.items():
        path = DATA / filename
        rows = json.loads(path.read_text(encoding="utf-8-sig"))
        by_id = {row["id"]: row for row in rows}
        for uid, field, old, new in changes:
            row = by_id[uid]
            cur = row.get(field, "")
            if cur != old:
                raise ValueError(f"Mismatch in {filename} {uid}.{field}:\n  got: {cur!r}\n  exp: {old!r}")
            row[field] = new
            total += 1
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Applied {total} edits cleanly.")


if __name__ == "__main__":
    main()
