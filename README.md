# The code of Victor Emmanuel II and Prince Napoléon, 1867–1873

Jozef Krajčovič (`kjfriedo`), with an AI model (Claude). Work in progress, started 30 November 2026.

## The source
**Archives nationales (Paris), 400AP/162, dossier "Victor-Emmanuel II, roi d'Italie"** (Fonds Napoléon, papers of Prince Napoléon-Jérôme; inventory FRAN_IR_053754). The dossier is digitized and online in the AN *Salle des inventaires virtuelle*. The pages are cited here by their microfilm frame `DAFANCH97_MIC036004062` and so on; in the tables, `frame` = the last four digits. **No images are stored in this repository.** To see a page, open the [AN viewer for the Fonds Napoléon](https://www.siv.archives-nationales.culture.gouv.fr/siv/IR/FRAN_IR_053754), go to 400AP/162, choose "Consulter les archives numérisées associées", and go to the frame.

Frames 4062–4143 hold about fifty enciphered telegrams from King Victor Emmanuel II to his son-in-law Prince Napoléon. They include:
- copies made by the French *Cabinet des dépêches* (Ministère de l'Intérieur), 1867: Turin and Florence to Paris, around the Nigra–Malaret affair and the Mentana crisis;
- Italian and Swiss telegraph forms, 1870–1873 (for example Turin → Nyon, "Comte de Moncalieri", Prangins).

**On most copies the value of each group is written above it**, often with the plaintext below. So each telegram is a ciphertext–plaintext pair, and the codebook can be rebuilt from them.

## The code
Numeric code with groups of up to five digits (at least 182–10221). It has homophones: for example, *à* = 182, 1483, 7977. It also has syllable and suffix groups that the clerk marks with "=", such as 482 = *-r*, 262 = *-e* and 5233 = *are* (Mal-are-t). One-part or two-part is not yet known.

The code is **not** any of the codes already known in the Prince's papers:
- the 1859 Prince key (BnF NAF 11355; see `dbourdeau/cyphersolver`, `targets/eugenie1859/kjfriedo/`);
- the code books "Chiffres utilisés par le prince Napoléon", 1862–1888, in AN 400AP/169. The ten registers there run to at most 2800–3000. The personal code with the King of Italy, dated 1888, has 1483 = *Moravie*, while here 1483 = *à*.

So the codebook used in 1867–1873 does not survive among those books.

## Files
| file | content |
|---|---|
| `data/telegrams.tsv` | one row per telegram: frame, date, time, place, addressee, office number, number of groups, plaintext on the copy |
| `data/groups.tsv` | one row per group: frame, position, code, value written on the copy, reading note |
| `data/dictionary.tsv` | generated: one row per code with its value(s), occurrences and status |
| `scripts/build_dictionary.py` | builds `dictionary.tsv` and lists conflicts and homophones |

Run: `python3 scripts/build_dictionary.py`

Status per code in `dictionary.tsv`:
- `confirmed`: the same value at two or more places;
- `single`: one occurrence;
- `variant`: the same word with a different inflection or article in the interlinear label;
- `conflict`: different values. This is either a misreading by us or a slip on the copy. Conflicts are listed, never resolved silently.

## Reading conventions
- The clerk writes **5 as a long ſ**. Every such digit is noted in `groups.tsv`.
- The value is the word written above the group, copied as written. Where it disagrees with the plaintext below, the note says so.
- Uncertain digits are marked `uncertain` in the note.

## Progress
See `data/telegrams.tsv` for the telegrams transcribed so far. Frames still to do are listed in `docs/TODO.md`.

## Licence
Tables, script and text: CC BY 4.0, Jozef Krajčovič. The documents themselves: Archives nationales, 400AP/162, cited by frame and not reproduced.
