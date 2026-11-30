# The code of Victor Emmanuel II and Prince Napoléon, 1867–1873

Jozef Krajčovič (`kjfriedo`), with an AI model (Claude). Work in progress, started 30 November 2026.

## The source
**Archives nationales (Paris), 400AP/162, dossier "Victor-Emmanuel II, roi d'Italie"** (Fonds Napoléon, papers of Prince Napoléon-Jérôme; inventory FRAN_IR_053754). The dossier is digitized and online in the AN *Salle des inventaires virtuelle*. The pages are cited here by their microfilm frame `DAFANCH97_MIC036004062` and so on; in the tables, `frame` = the last four digits. **No images are stored in this repository.** To see a page, open the [AN viewer for the Fonds Napoléon](https://www.siv.archives-nationales.culture.gouv.fr/siv/IR/FRAN_IR_053754), go to 400AP/162, choose "Consulter les archives numérisées associées", and go to the frame.

Frames 4062–4143 hold the telegrams from King Victor Emmanuel II to his son-in-law Prince Napoléon. They include:
- copies made by the French *Cabinet des dépêches* (Ministère de l'Intérieur), August 1867 – March 1868: Turin and Florence to Paris, on the Nigra–Malaret affair, the Mentana crisis and the French return to Rome;
- Italian, Swiss and British telegraph forms, 1870–1873 (Florence and Turin → Nyon/Prangins, "Comte de Moncalieri"; Rome → London).

**On most copies the value of each group is written above it**, often with the plaintext below. So each telegram is a ciphertext–plaintext pair, and the codebook can be rebuilt from them.

## Two keys
The telegrams use **two different keys** of the same kind:
- **Key A, August 1867 – March 1868** (the French copies). For example, *de* = 1034, *des* = 663, *te* = 6995.
- **Key B, December 1870 – 1872** (the Italian, Swiss and British forms). For example, *de* = 7546, *des* = 5120, *te* = 643.

Of the 51 codes first read in key B, five also occur in key A, and all five have a different value there (for example 7546 = *instruction* in A, *de* in B). The two keys are kept apart: `telegrams.tsv` gives the key of each telegram, and the script builds one dictionary per key.

## The code
Both keys are numeric codes with groups of up to five digits (key A 182–10224, key B 50–13416). They have homophones: in key A, for example, *à* = 182, 1483 and 7977. They also have syllable and suffix groups, which the clerk marks with "=". Examples: 482 = *-r*, 262 = *-e*, and 6248 2954 = *Mena-bre(a)*.

**Key A has alphabetical runs placed in shuffled order** (`scripts/block_test.py`). Of pairs of codes one apart, 82 % are in alphabetical order. The figure falls to 63 % at a distance of 50 and to 53 % at 500, where 50 % means no order. Examples:
- 319 *pu*, 320 *publique*, 321 *publication*, 323 *publie*, 326 *puis*;
- 502 *-s*, 503 *et*, 504 *et à*, 506 *étant*, 507 *état*;
- 712 *sera*, 713 *serai*, 732 *servi*, 735 *ses*, 736 *s'est*.

So the codebook is in alphabetical order within short sections, such as columns or pages, but the sections are numbered in a shuffled order. This is neither a plain one-part nor a fully two-part code. The overall rank correlation of code and alphabetical order is only +0.10 (`scripts/order_test.py`; shuffled 95 % range ±0.07). It means that an unknown code can sometimes be placed by its neighbours inside a run.

Key B has too few codes yet for this test.

The code is **not** any of the codes already known in the Prince's papers:
- the 1859 Prince key (BnF NAF 11355; see `dbourdeau/cyphersolver`, `targets/eugenie1859/kjfriedo/`);
- the code books "Chiffres utilisés par le prince Napoléon", 1862–1888, in AN 400AP/169. The ten registers there run to at most 2800–3000. The personal code with the King of Italy, dated 1888, has 1483 = *Moravie*, while here 1483 = *à*.

So the codebook used in 1867–1873 does not survive among those books.

## Files
| file | content |
|---|---|
| `data/telegrams.tsv` | one row per telegram: frame, date, time, place, addressee, office number, number of groups, plaintext on the copy |
| `data/groups.tsv` | one row per group: frame, position, code, value written on the copy, reading note |
| `data/dictionary_A.tsv`, `data/dictionary_B.tsv` | generated: one row per code with its value(s), occurrences and status, for each key |
| `scripts/build_dictionary.py` | builds the two dictionaries and lists conflicts and homophones |
| `scripts/block_test.py` | local alphabetical order of neighbouring codes |
| `scripts/order_test.py` | overall rank correlation of code and alphabetical order, with a shuffle control |

Run: `python3 scripts/build_dictionary.py`, then `python3 scripts/block_test.py`.

Status per code in the dictionaries:
- `confirmed`: the same value at two or more places;
- `single`: one occurrence;
- `variant`: the same word with a different inflection or article in the interlinear label;
- `conflict`: different values. This is either a misreading by us or a slip on the copy. Conflicts are listed, never resolved silently.

## Reading conventions
- Several clerks write **5 as a long ſ**. Every such digit is noted in `groups.tsv`. In one hand (frames 4066, 4085, 4086) 3 looks like 9 and 1 like 7; the notes say where this was corrected from another telegram.
- The value is the word written above the group, copied as written. Where it disagrees with the plaintext below, the note says so.
- Uncertain digits are marked `uncertain` in the note.

## Progress (30 November 2026)
Frames 4062–4103 are done; frames 4104–4143 are still to do (`docs/TODO.md`).

| key | telegrams with groups | groups | distinct codes | confirmed at 2+ places | conflicts |
|---|---|---|---|---|---|
| A (1867–1868) | 28 | 1,468 | 761 | 219 | 8 |
| B (1870–1872) | 5 | 150 | 133 | 10 | 0 |

These counts are pages, not telegrams: a telegram that runs over two or three pages counts once per page. Nine more frames are in clear, empty, or a second exposure.

Frame 4103 (London, 3 January 1872) is a first pass only: its figures are large and overlap, and every group needs a second reading. All of this is one reader's work. A second reader has not checked it.

## Licence
Tables, script and text: CC BY 4.0, Jozef Krajčovič. The documents themselves: Archives nationales, 400AP/162, cited by frame and not reproduced.
