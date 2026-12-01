# The codes of Victor Emmanuel II and Prince Napoléon, 1867–1878

Jozef Krajčovič (`kjfriedo`), with an AI model (Claude). Work in progress, started 30 November 2026.

## The source
**Archives nationales (Paris), 400AP/162, dossier "Victor-Emmanuel II, roi d'Italie"** (Fonds Napoléon, papers of Prince Napoléon-Jérôme; inventory FRAN_IR_053754). The dossier is digitized and online in the AN *Salle des inventaires virtuelle*. The pages are cited here by their microfilm frame `DAFANCH97_MIC036004062` and so on; in the tables, `frame` = the last four digits. **No images are stored in this repository.** To see a page, open the [AN viewer for the Fonds Napoléon](https://www.siv.archives-nationales.culture.gouv.fr/siv/IR/FRAN_IR_053754), go to 400AP/162, choose "Consulter les archives numérisées associées", and go to the frame.

Frames 4062–4170 hold the telegrams from King Victor Emmanuel II to his son-in-law Prince Napoléon. They include:
- copies made by the French *Cabinet des dépêches* (Ministère de l'Intérieur), August 1867 – March 1868: Turin and Florence to Paris, on the Nigra–Malaret affair, the Mentana crisis and the French return to Rome;
- Italian, Swiss, British and French telegraph forms, 1870–1877 (Florence, Turin, Rome and Naples → Nyon/Prangins, London and Paris; "Comte de Moncalieri"; from 1874 often sent to Count Vimercati in Paris with a cover note, "je vous prie transmettre dépêche chiffrée suivante au Prince Napoléon").

Frames 4363–4364 are a minute by the Prince himself (Paris, 24 December 1878), with code numbers written over the words to encipher.

**On most copies the value of each group is written above it**, often with the plaintext below. So each telegram is a ciphertext–plaintext pair, and the codebook can be rebuilt from them.

## Four keys
| key | dates | frames | system | example |
|---|---|---|---|---|
| **A** | Aug 1867 – Mar 1868 | 4062–4092 | the King's code, codes 182–10224 | *de* = 1034, *te* = 6995 |
| **B** | Dec 1870 – Nov 1877 | 4096–4169 | the King's second code, codes 18–13420 | *de* = 7546, *te* = 643 |
| **C** | 31 May 1873 | 4116 (inner dispatch) | a dispatch signed "Émile", forwarded unread by the King ("chiffrée selon chiffre que je ne connais pas"); codes 28–13476 | *au* = 317, *amiral* = 505 |
| **D** | 24 Dec 1878 | 4363–4364 | the Prince's own code: **AN 400AP/169, registers R01/R02** (December 1862; = R05/R06 "B") | 20 *Mai(s)*, 89 *or*, 99 *vou(s)*, 107 *on ne*, 114 *port(é)*, 172 *veu(t)* |

Key D was identified by looking up six of its codes in the code books of 400AP/169 (frames `DAFANCH97_MIC039000187`–`188`): all six agree. Keys A, B and C are not in those books.

A and B share five codes, and each has a different value in the other key (for example 7546 = *instruction* in A, *de* in B). The script builds one dictionary per key.

## The code
Both keys are numeric codes with groups of up to five digits (key A 182–10224, key B 50–13416). They have homophones: in key A, for example, *à* = 182, 1483 and 7977. They also have syllable and suffix groups, which the clerk marks with "=". Examples: 482 = *-r*, 262 = *-e*, and 6248 2954 = *Mena-bre(a)*.

**Key A has alphabetical runs placed in shuffled order** (`scripts/block_test.py`). Of pairs of codes one apart, 82 % are in alphabetical order. The figure falls to 63 % at a distance of 50 and to 53 % at 500, where 50 % means no order. Examples:
- 319 *pu*, 320 *publique*, 321 *publication*, 323 *publie*, 326 *puis*;
- 502 *-s*, 503 *et*, 504 *et à*, 506 *étant*, 507 *état*;
- 712 *sera*, 713 *serai*, 732 *servi*, 735 *ses*, 736 *s'est*.

So the codebook is in alphabetical order within short sections, such as columns or pages, but the sections are numbered in a shuffled order. This is neither a plain one-part nor a fully two-part code. The overall rank correlation of code and alphabetical order is only +0.10 (`scripts/order_test.py`; shuffled 95 % range ±0.07). It means that an unknown code can sometimes be placed by its neighbours inside a run.

Key B shows a weaker version of the same pattern: 64 % for neighbouring codes, falling to 53 % at a distance of 50.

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
| `data/key_D_book_check.tsv` | key D codes looked up in 400AP/169 R02, with a verdict per code |
| `scripts/order_test.py` | overall rank correlation of code and alphabetical order, with a shuffle control |

Run: `python3 scripts/build_dictionary.py`, then `python3 scripts/block_test.py`.

Status per code in the dictionaries:
- `confirmed`: the same value at two or more places;
- `single`: one occurrence;
- `variant`: the same word with a different inflection or article in the interlinear label;
- `conflict`: different values. This is either a misreading by us or a slip on the copy. Conflicts are listed, never resolved silently.

## Key D read from the code book (30 November 2026)
The Prince's minute of 24 December 1878 (frames 4363–4364) has 73 distinct codes. Each was looked up in the decipher register **400AP/169 R02** (Table à déchiffrer, December 1862; frames `DAFANCH97_MIC039000187`–`214`). The result is in `data/key_D_book_check.tsv`.

| result | codes |
|---|---|
| book entry agrees with the word in the minute | 67 |
| partial agreement (2661 *francs* / book *franch-*; 1625 *prix* / book *pris(e)*) | 2 |
| disagreement: 614 (minute *li-qui-da-tion*, book *pu*), 729 (minute *ainsi*, book *régen-*), 834 (minute *au*, book *c'est de*) | 3 |
| word struck in the minute (1781) | 1 |

Nine of the 67 agree only because the book corrected my first reading of the Prince's handwriting:
- 243 *on*;
- 331 *les*;
- 751 + 1411 *ren-te*;
- 909 *certes*;
- 930 = the question mark;
- 1205 *ou*;
- 1601 *à ce*;
- 1646 *que l'on*;
- 1694 *paraît*.

The notes in `groups.tsv` mark each of these. The three disagreements may be the Prince's slips, other registers, or misreadings of his figures. They have not been resolved.

So key D is confirmed as R01/R02 of 400AP/169. The book was still in use in 1878, sixteen years after it was made.

## Second reader (audit of 30 November 2026)
A second reader (ChatGPT) checked a sample of 446 groups against the images, blind to the first reading, and checked all 73 key D entries against the code book. The results are in `audit/2026-11-30_second_reader/`; the images are not included.

**Error rate on the random sample** (150 groups; only rows where both the number and the label could be read and the group was correctly located):

| key | definite differences |
|---|---|
| A | 2 / 56 (3.6 %) |
| B | 2 / 45 (4.4 %) |
| C | 0 / 14 |
| D | 1 / 6 |

**All 17 definite differences are corrected** in `groups.tsv`, and each note keeps the first reading. Two are wrong digits (4097:13 3661 → **5661**, a long-s 5; 4112:7 6505 → **6305**). The other fifteen are labels, for example:
- 8575 *ce qui*, not *et qui*;
- 7221 *bornes*, not *bonne*;
- 8739 *é*, not *i*;
- 4037 *de*, not *se*;
- 7155 *gin*, not *gins*;
- 331 *le*. I had normalised it to *les* from the code book; the minute has *le*.

**Positions.** Three groups that were cut off or covered on the images had been left out:
- 4110: 487… and 28… *prudence*;
- 4364: 43-750-223.

They are now placeholders, and the later positions are renumbered. On 4364 the second reader also counts struck-out numbers as groups; here only the numbers that stand are counted.

**Aligned values are not confirmed.** The second reader checked the nine clear-text sheets for the eight pages without labels. In 33 of 36 rows the value fits the clear text, but the boundaries between groups are not proven. Three rows do not fit:
- 4134:50 (word order);
- 4136:13 (6925 is *Paris* where it has a label, not *à Paris*);
- 4147:52 (boundary with 6988 = *r*).

In `dictionary_B.tsv`, the 187 codes that never have a written label are marked `aligned_only`. Treat them as proposals, not as readings.

**Conflicts are kept, not forced.** The second reader confirms that several codes really carry two labels in the documents. Examples are 2095 *par rapport* / *en général*, 6360 *encore* / *doit*, and 8640 *et je* / *déjà*. These may be the clerks' slips or the code's homophony, and the dictionaries keep both values.

**Key D against the book.** 72 of the 73 book entries are confirmed; the last suffix of 1625 is illegible. In the minute, 729 may be 7?9 (2 or 9), so the 729 disagreement may be a misreading of the minute, not of the book.

## Reading conventions
- Several clerks write **5 as a long ſ**. Every such digit is noted in `groups.tsv`. In one hand (frames 4066, 4085, 4086) 3 looks like 9 and 1 like 7; the notes say where this was corrected from another telegram.
- The value is the word written above the group, copied as written. Where it disagrees with the plaintext below, the note says so.
- Uncertain digits are marked `uncertain` in the note.

## Progress (30 November 2026)
All cipher telegrams in frames 4062–4170 are transcribed, plus the minute on 4363–4364. Frames 4171–4446 hold letters and the succession file, not cipher telegrams.

| key | pages with groups | groups | distinct codes | confirmed at 2+ places | conflicts |
|---|---|---|---|---|---|
| A (1867–1868) | 28 | 1,468 | 761 | 219 | 8 |
| B (1870–1877) | 43 | 1,647 | 869 | 209 | 34 |
| C (1873) | 1 | 135 | 106 | 15 | 1 |
| D (1878) | 2 | 102 | 76 | 12 | 0 |

These counts are per page: a telegram that runs over two or three pages counts once per page. About forty more frames are in clear, empty, or second exposures; `telegrams.tsv` lists them all.

**How the values were obtained.** For key A, and for about half of the key B pages, the value of each group is written above it on the copy. Some key B telegrams have no labels at all: frames 4129, 4131, 4134, 4136, 4138–4139, 4142 and 4147. On those pages the groups were aligned one to one with the clear text written on a separate sheet. The note column says `aligned` for each such group. These values are weaker evidence than written labels, and many of the 34 key B conflicts come from them.

**A check on the transcription.** Frame 4127 is the received telegraph form of the dispatch copied with values on 4122–4123. Its 109 groups agree with the labelled copy group for group (`scripts/compare_copies.py`).

**What is still weak:**
- 4103 and 4111–4112 are first passes;
- key B has 34 conflicts, listed by `build_dictionary.py`;
- a second reader checked a 446-group sample (see below); the rest has been read once.

## Licence
Tables, script and text: CC BY 4.0, Jozef Krajčovič. The documents themselves: Archives nationales, 400AP/162, cited by frame and not reproduced.
