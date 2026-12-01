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
