# Doplnková kontrola zarovnaní – 400AP/162

30. november 2026. Nadväzuje na druhé čítanie 446 skupín korešpondencie Viktora Emanuela II. s princom Napoleonom a na audit 73 hesiel kľúča D. Predmetom tohto doplnku je 36 výberových riadkov bez spoľahlivej priamej glosy. Dva ďalšie z pôvodných 38 riadkov označených ako „aligned“ už boli overené z priamo napísaných glôs: 4143:3 a 4160:3.

**Výsledok: získaných a vizuálne prečítaných všetkých deväť predtým chýbajúcich snímok otvorených textov. Pri 33 z 36 skúmaných riadkov navrhnutá hodnota zodpovedá príslušnej pasáži otvorenej kópie; pri troch zostáva konkrétny problém s poradím alebo rozsahom skupiny. Nejde o potvrdenie 33 jednoznačných kódových priradení.**

| Výsledok doplnkovej kontroly | Riadky | Význam |
|---|---:|---|
| Kontextová zhoda a podpora z už auditovanej priamej glosy inde v kľúči B | 4 | 7630=que je; 8926=pour que; 6187=serait; 8237=rai. Podpora hodnoty kódu; nie dôkaz všetkých hraníc správy. |
| Kontextová zhoda bez dokázanej jednoznačnosti hraníc | 29 | Hľadané slovo/fráza je čitateľná na otvorenom svedkovi; presná segmentácia zostáva odvodená. |
| Sporné poradie | 1 | 4134:50, 8800=une? |
| Sporný rozsah | 1 | 4136:13, 6925=à Paris |
| Sporná hranica medzi skupinami | 1 | 4147:52, 3155=d’en |

## Nové pramenné podklady

Všetky identifikátory patria do série `DAFANCH97_MIC03600…`, oficiálny obrazový variant `medium.jpg`, Archives nationales, 400AP/162. Boli získané priamo z obrazového servera AN. Kontrolné súčty a presné odkazy sú v `source_manifest.json`. Snímky sú určené len na súkromnú auditnú kontrolu a nie sú priložené k odovzdávanému balíku.

| Zašifrovaná snímka | Teraz skontrolovaný otvorený svedok |
|---|---|
| 4129 | 4128 |
| 4131 | 4130 |
| 4134 | 4133 |
| 4136 | 4135 |
| 4138–4139 | 4137 |
| 4142 | 4141 |
| 4147 | 4145, 4146, 4148 |

Ide o sedem telegramových jednotiek na ôsmich číselných snímkach. Pracovné prepisy relevantných otvorených pasáží sú v `clear_witness_passages.tsv`. Interpunkcia a akcenty sú zjednotené, neisté miesto je označené; nejde o úplnú diplomatickú edíciu. Hodnoty navrhnuté prvým čitateľom boli pri tejto kontrole už známe, preto tento krok nie je slepým testom.

## Tri konkrétne sporné výberové riadky

**4134:50 — 8800=une? (riadok 311).** Otvorená kópia 4133 uvádza poradie „ou directement par une personne à Paris“. Navrhnuté priradenia skupín 47–51 však dávajú `ou / directement / à Paris / une? / personne`. Aj pri odstránení medzier a interpunkcie sa poradie nezhoduje. Rozdiel už prvý čitateľ pripomínal v poznámke ku skupine 49; teraz je overený aj na externom obraze. Správy sú obsahovo príbuzné, ale tento úsek nedokazuje doslovné zarovnanie ani samostatnú hodnotu 8800.

**4136:13 — 6925=à Paris (riadok 318).** Otvorený svedok 4135 skutočne obsahuje spojenie „enverrai à Paris“. Už auditovaná priama glosa na B 4161:5 však znie `6925 / Paris` (riadok 419). Otvorený text s predložkou nedokazuje, že predložka patrí práve k číslu 6925. Bez rozhodnutia susednej hranice alebo kancelárskej odchýlky neprijímame rozšírenie na `à Paris`.

**4147:52 — 3155=d’en (riadok 373).** Otvorený svedok 4145 má čitateľné spojenie „content d’en finir avec“. Pôvodný rozpis priradil nasledujúcim skupinám `3155=d’en`, `6988=finir?`. Dve priamo auditované glosy na 4151:48 a 4155:31 však majú `6988=r` (riadky 389 a 409). Pri pevnom `r` by doslovné súvislé pokrytie vyžadovalo rozdelenie `denfini / r`; to je iba podmienený príklad, nie nové prijaté heslo pre 3155. Pôvodná prekrytá poznámka na číselnom liste zostáva neistá. Prítomnosť slova v otvorenej kópii neoprávňuje prepísať ju na priamu glosu.

## Ďalšie obmedzenia úplného zarovnania

- V 4131 zostávajú mimo výberových riadkov 283 a 289 staršie rozpory: odhad `929=colonel?` oproti priamo auditovanému `929=comme`, `8739=si` oproti doslovnému `8739=é`, a `1812=le ministère` oproti priamo čitateľnému `1812=car le`. Na 4130 je pasáž s plukovníkom čitateľná, ale sama tieto rozpory nevyrieši.
- Otvorená kópia 4133 má navyše záverečné „Je vous embrasse“, ktoré v navrhnutom lexikálnom výstupe 64 skupín 4134 nie je. Úplná doslovná totožnosť sa preto netvrdí.
- Otvorená kópia 4141 nepokrýva úvodné číselné skupiny telegramu 4142. Kontrolovaný riadok 356 leží až v hlavnom texte.
- Porovnávajú sa celé slová, viacslovné výrazy aj fragmenty. Samotné rovnaké počty skupín a slov nemôžu potvrdiť hranice.

**V tomto doplnku nebolo potvrdené žiadne úplné jednoznačné doslovné zarovnanie celej telegramovej jednotky.** Toto je hranica vykonanej kontroly, nie tvrdenie, že všetky navrhnuté hodnoty sú nesprávne.

## Čo sa mení v auditnom registri

Zachovaných je všetkých 446 riadkov, ich poradie, pôvodné polia aj všetky doterajšie `REVIEW_*` polia. Pridané sú štyri stĺpce `ALIGNMENT_status`, `ALIGNMENT_candidate`, `ALIGNMENT_source_frames`, `ALIGNMENT_evidence`. Hodnoty z otvorených kópií sa nezapisujú do poľa určeného pre doslovnú medziriadkovú glosu.

Pôvodné komentáre o chýbajúcich snímkach opisujú stav pri pôvodnom čítaní. Nové stĺpce tento stav aktualizujú: snímky už nechýbajú, no pri časti riadkov zostáva nedokázaná jednoznačná segmentácia. Nový status neznamená automatickú zmenu pôvodného verdiktu `illegible`, ktorý bol v obmedzenom zozname dovolených verdiktov použitý aj pre neoverené hodnoty.

Štatistiky pôvodného náhodného výberu, audit čísel a 73 hesiel kľúča D sa týmto krokom nemenia. Slovníky v repozitári neboli prepísané.

## Reprodukcia

`alignment_followup_36.tsv` obsahuje všetkých 36 rozhodnutí s pôvodnými identifikátormi. `build_alignment_addendum.py` vytvorí doplnený register zo zachovaného pôvodného auditného vstupu a explicitných rozhodnutí. Overenie kontroluje 446 zachovaných riadkov, 36 doplnených riadkov, deväť zdrojových snímok a nezmenené pôvodné polia. Na zopakovanie výpočtu treba súkromne doplniť zdrojové JPG podľa manifestu; balík ich neobsahuje. Skript reprodukuje zápis rozhodnutí, nenahrádza paleografické čítanie.


---

# Pôvodná správa – stav pred doplnkovou kontrolou

# Second-reader audit — final pass, with unresolved evidence identified

**All 446 supplied sample rows have been opened and inspected, and all REVIEW fields are filled. All 73 book-check entries have been inspected. This is not a claim that every reading or alignment is independently confirmed.** The final pass adds 153 rows; every earlier review is preserved. Original fields, row identities, order and all 446 source records are unchanged.

| Result across 446 sample rows | Rows |
|---|---:|
| agree | 249 |
| value_wrong | 15 |
| code_wrong | 2 |
| position_wrong | 18 |
| illegible / not independently verifiable | 162 |

**Read the last category carefully:** 99 rows have a legible numeral but no written lexical gloss, so the supplied inferred value is **unverified**. Their comments start VALUE UNVERIFIED. The other 63 concern uncertain digits, overwritten words or unreadable gloss endings. Thus 162 does **not** mean 162 unreadable numbers. The requested verdict list has no unverified-value option; `illegible` is used conservatively for those 99 unsupported value comparisons, with an explicit explanation. Their REVIEW_value is `-`, as required when no word is written above the group. That is not an assertion that the code has no possible meaning.

## Random-sample results, by key

All 150 random rows were inspected. The content rate divides definite literal content differences by rows with assessable code and gloss. Illegible readings and position disputes are excluded; they are not presumed correct. Case, accents and apostrophe typography alone are not errors. Fragment/suffix expansions are treated as literal differences, as required by the audit.

| Key | Random rows inspected | Assessable code + gloss | Definite content differences | Content rate | Uncertain | Position disputes |
|---|---:|---:|---:|---:|---:|---:|
| A | 60/60 | 56 | 2 | **2/56 = 3.6%** | 4 | 0 |
| B | 60/60 | 45 | 2 | **2/45 = 4.4%** | 11 | 4 |
| C | 15/15 | 14 | 0 | **0/14 = 0%** | 1 | 0 |
| D | 15/15 | 6 | 1 | **1/6 = 16.7%** | 2 | 7 |

These are conditional rates among readable, correctly located rows, not estimates of the unresolved rows. D's small denominator is especially limiting. If position disputes are counted as row failures, B has **6/49 = 12.2%** and D **8/13 = 61.5%** among non-illegible random rows; those are mixed content/indexing failure rates, not wrong-digit rates.

The five definite random-row differences are:

| Location | First reader | Independent literal reading | Kind |
|---|---|---|---|
| A 4070:61 | 8575 / et qui | **8575 / ce qui** | Wrong gloss |
| A 4085:25 | 7221 / bonne | **7221 / bornes** | Wrong gloss |
| B 4097:13 | 3661 / manière | **5661 / manière** | Initial elongated-s 5 |
| B 4155:35 | 2632 / es | **2632 / s** | Expanded written suffix |
| D 4363:30 | 331 / les | **331 / le** | Book-normalized plural differs from literal gloss |

## Do the aligned groups hold?

**Not independently established for 36 of the 38 selected alignment rows. No blanket endorsement or blanket rejection of those alignments is warranted.** Numerals have been checked, but first-reader quotations of a clear text are not an independent image witness.

Two items are misclassified by the sample as having no label:

- **4143:3 — 10311 / Rome:** Rome is directly written above the number.
- **4160:3 — 6614 / doit:** doit is directly written above the number.

Both are confirmed from direct glosses, rather than from an independent test of one-to-one alignment. The other 36 have no independently verified aligned value; this includes the unclear boxed annotation around 4147:52.

The following companion clear-text images are referenced by the package but **absent from its images directory**:

| Cipher copy | Missing comparison image(s) |
|---|---|
| 4129 | 4128 |
| 4131 | 4130 |
| 4134 | 4133 |
| 4136 | 4135 |
| 4138–4139 | 4137 |
| 4142 | 4141 |
| 4147 | 4145, 4146, 4148 |

The first reader's `telegrams.tsv` supplies quotations and alignment claims; it even describes some middle groups on 4131 and 4134 as uncertain. Reusing those assignments would not close a second-reader audit. **The missing nine images are the concrete requirement for closing these alignment checks.** No missing word or digit was reconstructed to replace that evidence.

## Dictionary conflict decisions

All **168 conflict-designated occurrences** have been inspected. A decision is made at occurrence level: a clear handwritten gloss is stronger evidence than an unlabelled inferred assignment. A unique code value is not invented where the manuscript itself gives different labels. The complete per-code register below includes every conflict code, all locations, direct readings and unresolved cases.

Key A decisions, all occurrences inspected:

| Code | Decision |
|---|---|
| 370 | Both sampled glosses read outre; correct 4085:22 from entre. |
| 10224 | Ratazzi / Rattazzi is literal name spelling variation. |
| 1834 | Six clear sont occurrences; 4078:71 reads tous, not est; 4078:56 remains uncertain. |
| 6360 | Five encore occurrences and clear doit at 4072:26. Retain the source-level difference. |
| 5264 | Fragment effe versus full effet; do not silently expand the fragment. |
| 2095 | par rapport and en général both clearly present. Source-level conflict remains. |
| 1459 | aussi with a syllable marker, aussitôt and aurait are visible. Preserve the documentary mismatch. |
| 8573 | envoyé / envoie are both visible; preserve the literal forms. |

For key C, **687 = par** at 4116b:40 and :77, but **part** at :103. All three are direct glosses. The one C random uncertainty is the struck/overwritten label above 13476 at 4116b:24; the numeral is clear.

Particularly consequential B decisions:

- **7155 at 4140:10:** the written fragment is **gin**, not expanded gins. Other unlabelled or unclear occurrences cannot certify a uniform full value.
- **4037:** le is confirmed at 4096:33 and 4108:11; **4154:24 has de, not se**. The dark 4157 occurrence is not certified. Preserve the direct source difference.
- **8640:** direct et je occurs on 4117, 4123 and 4169; direct déjà occurs on 4109. The overwritten ending on 4154 remains uncertain. Do not select one merely to erase the conflict.
- **6947:** direct ou at 4122:21 and 4123:33; unlabelled assignments elsewhere remain unverified. The 4110 sampled position is shifted.
- **1210:** direct mais at 4121:35 and 4132:37; on 4110 vu le is over the following 269, not over actual 1210.
- **7436:** te is directly written at 4132:20 and t' at other labelled occurrences. **4119:79 has no separate gloss**; its supplied t' is not directly written there. Most other unlabelled occurrences remain unverified.
- **8739:** 4108:6 directly reads é, not i. The unlabelled 4131 and 4155 occurrences do not independently establish a competing value.
- **2161:** both il and literal apporté are visible on 4112; the final e is over following 5629. This source-level lexical conflict remains.
- **321:** 4112:13 has au, not du; another direct au occurs at 4154:53. Unlabelled routing occurrences do not resolve a different dictionary assignment.
- **2620 / espère, 929 / comme, 7797 / pas de, 6998 / par** have clear labelled support. The tiny par/pas ending at 4151:42 and the putative ?620 / et que at 4118:20 remain uncertain, not accepted countervalues.
- **2830:** several direct forms are visible, including envoie and envoyé; several terminal e/er strokes remain uncertain. Preserve literal endings rather than normalizing all occurrences to one tense. Many other occurrences lack a gloss entirely.
- **10238:** direct sais at 4121:26 and 4140:16. The earlier 10?38 / s'il is not completed by inference. **5894 / arriver** is confirmed on 4158 after enlargement; the other uncertain ?894 and arrive[?] occurrences remain qualified.
- **2736, 6400, 6712 and the dark 4157 readings** retain the precise uncertainty documented in the TSV. No disputed digit is chosen because a dictionary value would fit.

## Key D against the book

**All 73 entries inspected; 72 word heads/families confirmed, one final suffix at 1625 illegible.** `key_D_book_check_reviewed.tsv` is unchanged from the earlier book review; original entry fields are preserved.

| Disagreement | Decision |
|---|---|
| 614 | R02 pu, s, t is clear. In the minute the liquidation gloss spans several numbers; isolated qui is an inferred segmentation, not a separately written label. |
| 729 | R02 régen, t, e, ce clear. Minute number remains 7?9. Book 799 = ainsi does not authorize guessing 799. |
| 834 | R02 c'est de versus minute au: both documentary readings retained. |
| 2661 | Preserve the book's franch-word family and the minute's literal francs separately. |
| 1625 | Do not guess the last book suffix or normalize it to the minute's readable prix. |

## Position errors and systematic issues

The **18 position_wrong decisions** comprise nine rows on 4364 and nine on 4110; detailed literal counts are in each TSV comment. On 4364 the supplied sequence omits surviving **43–750–223** and treats revisions inconsistently. On 4110 a partly cut **487…** and a partly covered **28… / prudence** were omitted without placeholders, shifting later positions by one and then two. Missing digits are not guessed. Completely cancelled entries on 4118 are excluded from its active-group count; replacement numbers in a single revised grid slot are not counted as separate transmitted groups.

The demonstrated recurring problems are:

1. **Unlabelled inferred values being treated as if they were written glosses.** This is the main evidential limit in many B conflicts; 99 newly inspected numbers are clear but their meanings lack a direct gloss.
2. **Joining or expanding labels across group boundaries:** 4112 apporté + e, followed by au + sein; 4155's written suffix s versus supplied es; 4140 gin versus gins.
3. **Normalizing literal labels from the book or expected language**, such as le becoming les, or source-level verb forms being made uniform.
4. **Strongly slanted or elongated-s digits, overwriting and fold/footer overlap.** The definite 5661/3661 correction is a 5-form issue. The earlier 6305/6505 decision on 4112 is retained from batch 3. Unresolved digits elsewhere remain question marks.
5. **Omitted damaged-but-present groups shifting positions.** A positional mismatch must not be counted repeatedly as a wrong-digit reading.

The final pass establishes **three additional literal-gloss differences and no additional definite digit correction**. The initial blind drafts and later image-based corrections are retained in the working checkpoint; drafts were not promoted into corrections merely because they differed from the first reader.

## Every definite content disagreement

This table excludes position disputes and unresolved alternative readings; those remain individually reported in the TSV.

| Location | Key | Verdict | First reader | Reviewed literal reading |
|---|---|---|---|---|
| 4070:61 | A | value_wrong | 8575 / et qui | 8575 / ce qui |
| 4073:48 | A | value_wrong | 1459 / aussitôt | 1459 / aussi= |
| 4078:71 | A | value_wrong | 1834 / est | 1834 / tous |
| 4085:22 | A | value_wrong | 370 / entre | 370 / outre |
| 4085:25 | A | value_wrong | 7221 / bonne | 7221 / bornes |
| 4097:13 | B | code_wrong | 3661 / manière | 5661 / manière |
| 4103:37 | B | value_wrong | 4629 / et ils | 4629 / et il |
| 4108:6 | B | value_wrong | 8739 / i | 8739 / é |
| 4112:7 | B | code_wrong | 6505 / odieux | 6305 / odieux |
| 4112:11 | B | value_wrong | 2161 / apportée | 2161 / apporté |
| 4112:12 | B | value_wrong | 5629 / au sein | 5629 / e |
| 4112:13 | B | value_wrong | 321 / du | 321 / au |
| 4119:79 | B | value_wrong | 7436 / t' | 7436 / - |
| 4140:10 | B | value_wrong | 7155 / gins | 7155 / gin |
| 4154:24 | B | value_wrong | 4037 / se | 4037 / de |
| 4155:35 | B | value_wrong | 2632 / es | 2632 / s |
| 4363:30 | D | value_wrong | 331 / les | 331 / le |

## Per-code conflict register — all selected occurrences inspected

In the following table, `unverified` means a legible number with no direct gloss; it is **not** a confirmed dictionary value. `position_wrong` readings concern a different group at the requested position. Readings with question marks or illegible words are not adopted corrections. The source code in the first column is the first reader's code used to select the conflict.

| Key / source code | Direct, definite gloss evidence | Unresolved / unsupported occurrences | Decision |
|---|---|---:|---|
| A 370 | 4072:16 370 / outre; 4085:22 370 / outre | 0/2 | Direct reading outre supported. |
| A 1459 | 4073:48 1459 / aussi=; 4086:21 1459 / aurait; 4089:56 1459 / aussitôt | 0/3 | Preserve differing direct source forms; no forced unique value. |
| A 1834 | 4064:18 1834 / sont; 4067:28 1834 / sont; 4070:78 1834 / sont; 4074:10 1834 / sont; 4077:64 1834 / sont; 4078:71 1834 / tous; 4085:10 1834 / sont | 1/8 | Preserve differing direct source forms; no forced unique value. 1 uncertain/unverified. |
| A 2095 | 4066:1 2095 / par rapport; 4086:12 2095 / en général | 0/2 | Preserve differing direct source forms; no forced unique value. |
| A 5264 | 4065:23 5264 / effe; 4089:50 5264 / effet | 0/2 | Preserve differing direct source forms; no forced unique value. |
| A 6360 | 4064:34 6360 / encore; 4069:14 6360 / encore; 4069:87 6360 / encore; 4071:24 6360 / encore; 4072:26 6360 / doit; 4078:23 6360 / encore | 0/6 | Preserve differing direct source forms; no forced unique value. |
| A 8573 | 4062:4 8573 / envoyé; 4073:56 8573 / envoie | 0/2 | Preserve differing direct source forms; no forced unique value. |
| A 10224 | 4070:31 10224 / Ratazzi; 4084:3 10224 / Rattazzi | 0/2 | Preserve differing direct source forms; no forced unique value. |
| B 321 | 4112:13 321 / au; 4154:53 321 / au | 1/3 | Direct reading au supported. 1 uncertain/unverified. |
| B 929 | 4118:15 929 / comme | 1/2 | Direct reading comme supported. 1 uncertain/unverified. |
| B 1210 | 4121:35 1210 / mais; 4132:37 1210 / mais | 3/5 | Direct reading mais supported. 2 uncertain/unverified. 1 position dispute(s); do not use as lexical evidence. |
| B 1426 | 4155:12 1426 / mon | 1/2 | Direct reading mon supported. 1 uncertain/unverified. |
| B 1812 | 4154:16 1812 / car le | 1/2 | Direct reading car le supported. 1 uncertain/unverified. |
| B 1826 | 4096:20 1826 / ne | 3/4 | Direct reading ne supported. 3 uncertain/unverified. |
| B 2161 | 4112:2 2161 / il; 4112:11 2161 / apporté | 0/2 | Preserve differing direct source forms; no forced unique value. |
| B 2620 | 4123:65 2620 / espère; 4154:28 2620 / espère | 3/5 | Direct reading espère supported. 3 uncertain/unverified. |
| B 2736 | None independently certified | 2/2 | No independent lexical resolution. 2 uncertain/unverified. |
| B 2830 | 4116:14 2830 / envoie; 4119:60 2830 / envoie; 4122:30 2830 / envoyé; 4140:32 2830 / envoyé; 4161:12 2830 / envoie | 10/15 | Preserve differing direct source forms; no forced unique value. 8 uncertain/unverified. 2 position dispute(s); do not use as lexical evidence. |
| B 2914 | None independently certified | 2/2 | No independent lexical resolution. 2 uncertain/unverified. |
| B 2949 | None independently certified | 2/2 | No independent lexical resolution. 2 uncertain/unverified. |
| B 3344 | None independently certified | 7/7 | No independent lexical resolution. 7 uncertain/unverified. |
| B 4037 | 4096:33 4037 / le; 4108:11 4037 / le; 4154:24 4037 / de | 1/4 | Preserve differing direct source forms; no forced unique value. 1 uncertain/unverified. |
| B 4045 | 4111:35 4045 / tant | 1/2 | Direct reading tant supported. 1 uncertain/unverified. |
| B 4545 | 4111:33 4545 / en se | 1/2 | Direct reading en se supported. 1 uncertain/unverified. |
| B 5894 | 4158:12 5894 / arriver | 2/3 | Direct reading arriver supported. 2 uncertain/unverified. |
| B 6055 | None independently certified | 5/5 | No independent lexical resolution. 5 uncertain/unverified. |
| B 6400 | 4149:12 6400 / si je | 2/3 | Direct reading si je supported. 2 uncertain/unverified. |
| B 6563 | 4112:21 6563 / besoin de; 4149:14 6563 / besoin de; 4151:36 6563 / besoin | 2/5 | Preserve differing direct source forms; no forced unique value. 2 uncertain/unverified. |
| B 6587 | 4140:8 6587 / pra | 4/5 | Direct reading pra supported. 4 uncertain/unverified. |
| B 6712 | None independently certified | 2/2 | No independent lexical resolution. 2 uncertain/unverified. |
| B 6818 | None independently certified | 2/2 | No independent lexical resolution. 2 uncertain/unverified. |
| B 6947 | 4122:21 6947 / ou; 4123:33 6947 / ou | 5/7 | Direct reading ou supported. 4 uncertain/unverified. 1 position dispute(s); do not use as lexical evidence. |
| B 6988 | 4151:48 6988 / r; 4155:31 6988 / r | 4/6 | Direct reading r supported. 4 uncertain/unverified. |
| B 6998 | 4123:12 6998 / par | 2/3 | Direct reading par supported. 2 uncertain/unverified. |
| B 7033 | 4119:65 7033 / et | 1/2 | Direct reading et supported. 1 uncertain/unverified. |
| B 7155 | 4140:10 7155 / gin | 6/7 | Direct reading gin supported. 6 uncertain/unverified. |
| B 7436 | 4118:25 7436 / t'; 4119:79 7436 / -; 4122:28 7436 / t’; 4132:20 7436 / te; 4169:14 7436 / t’ | 5/10 | Preserve differing direct source forms; no forced unique value. 4 uncertain/unverified. 1 position dispute(s); do not use as lexical evidence. |
| B 7797 | 4123:4 7797 / pas de | 1/2 | Direct reading pas de supported. 1 uncertain/unverified. |
| B 8640 | 4109:10 8640 / déjà; 4117:8 8640 / et je; 4123:46 8640 / et je; 4169:13 8640 / et je; 4169:21 8640 / et je | 1/6 | Preserve differing direct source forms; no forced unique value. 1 uncertain/unverified. |
| B 8739 | 4108:6 8739 / é | 2/3 | Direct reading é supported. 2 uncertain/unverified. |
| B 9189 | None independently certified | 2/2 | No independent lexical resolution. 2 uncertain/unverified. |
| B 10238 | 4121:26 10238 / sais; 4140:16 10238 / sais | 2/4 | Direct reading sais supported. 2 uncertain/unverified. |
| C 687 | 4116b:40 687 / par; 4116b:77 687 / par; 4116b:103 687 / part | 0/3 | Preserve differing direct source forms; no forced unique value. |
