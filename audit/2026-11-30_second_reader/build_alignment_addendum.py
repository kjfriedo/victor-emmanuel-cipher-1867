#!/usr/bin/env python3
"""Reproduce the 30 November follow-up; source images are private audit inputs."""
import csv, hashlib, json, pathlib, unicodedata, re, collections, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / 'alignment_followup'
OUT = WORK / 'outputs'
OUT.mkdir(exist_ok=True)
BASE = ROOT / 'deliverables/audit_sample_reviewed.tsv'
with BASE.open() as f:
    reader = csv.DictReader(f, delimiter='\t')
    fields = reader.fieldnames
    rows = list(reader)

# These passages were read from the nine newly retrieved manuscript images.
# They are contextual witnesses, not interlinear glosses or a unique segmentation.
contexts = {
 '4129': ('4128', "J'ai communiqué ta dépêche à Minghetti. Nigra sera tout de suite rappelé en congé. Par rapport à l'autre question il me répond qu'il est dans l'impossibilité pour le moment de pourvoir à ce que tu désires. Si tu veux que je tâche de trouver manière de me le procurer, télégraphie-moi de suite. Dites-moi si tu ne crains pas que résultat final soit douteux."),
 '4131': ('4130', "Je t'envoie ce que tu m'as demandé par l'entremise colonel Nasi qui est chargé de te le remettre à Paris. J'ai dû faire feu de mon bois car le ministère n'a pas voulu intervenir. Fais en manière que personne ne le sache."),
 '4134': ('4133', "Je vous préviens [ce même ?] ministère risque de me compromettre, ne voit pas de bon oeil notre correspondance télégraphique par la voie actuelle. Envoyons-la par Prangins. J'ai reçu tes deux dépêches. Nigra n'ira plus à Paris. Dites-moi comment faire pour t'envoyer argent. Je compte l'envoyer à Prangins ou directement par une personne à Paris. Il faut attendre les événements, alors on saura la marche qu'il faut suivre. Je vous embrasse."),
 '4136': ('4135', "Reçu tes dépêches. Ferai comme tu me dis pour argent. Si je puis enverrai à Paris mais plus probable à Prangins. Je vous préviens qu'après ceci je me trouve dans l'impossibilité d'en envoyer d'autre. Pour Nigra sois sûr qu'il sera changé. Espérons que tout le reste marche bien."),
 '4138': ('4137', "Mon ministère a reçu vives et réitérées instances du Gouvernement français pour que Nigra fût renvoyé à Paris. On dit même que si Nigra ne revient pas cela serait considéré comme un acte de mauvais vouloir de l'Italie envers la France. Je me suis fait faire un changement de destination; il sera envoyé à Pétersbourg ou à Constantinople; Barral ira à Paris. En attendant je renvoie Nigra à Paris pour quelque temps pendant que nous trouverons manière d'arranger son poste. Bien entendu qu'il dira avoir fait une demande pour une autre destination et que j'ai promis de la lui donner. Il devra encore finir quelques affaires qui regardent les ordres religieux qu'il a déjà commencé à traiter avec le Gouvernement français"),
 '4139': ('4137', "et qu'il faut qu'il finisse. Il doit ensuite prendre congé du gouvernement français. J'ai éprouvé des difficultés pour avoir ce que je dois t'envoyer, c'est cela le motif du retard, je te l'enverrai immanquablement à Prangins. [Je t'embrasse: written separately near the top.]"),
 '4142': ('4141', "Suis bien en doute répondre car je ne sais absolument rien des intentions gouvernement prussien; je ne crois pas qu'elles soient hostiles car dans ce cas j'en aurais été prévenu. Je serai Rome premiers jours février, alors pourrai te dire quelque chose, et selon les informations que j'aurai tu pourras juger s'il te convient venir ou non."),
 '4147': ('4145,4146,4148', "[4148:] Je vous prie transmettre dépêche chiffrée suivante à ma fille la Princesse Clotilde. Je vous salue. [4145:] Je ferai ton décret pour le fils de ta dame, mais j'ai besoin d'avoir les renseignements nécessaires pour délibération. J'envoie décret dans quelques jours. Si je ne puis pas m'arranger autrement je t'écrirai pour un emprunt d'argent, car je serais content d'en finir avec mes dettes que j'ai contractées quasi toutes pour le compte du gouvernement. Il faudrait savoir si en cas de besoin je puis compter sur ton mari ou sur Vimercati pour cette recherche. En [4146:] attendant tâche de sonder le terrain pour savoir si en cas de besoin il pourrait y avoir possibilité de réussite. Je vous embrasse.")
}
notes = {
 '273': "communiqué is readable on 4128; no unique code boundary established.",
 '274': "Nigra is readable on 4128; other unreviewed same-key occurrences agree, but are not new independent readings here.",
 '276': "à l'autre is readable; the boundary between 800 and 8466 is inferred.",
 '277': "impossibilité is readable; its allocation to 2382 remains inferred.",
 '278': "si tu veux is readable; repeated 10698 is consistent with tu.",
 '279': "que je tâche is readable; independently audited B 4111:11 has 7630 / que je (sample 144).",
 '280': "tâche is readable; 11169 appears again in 4147 but that alignment is also inferred.",
 '283': "The clear copy begins Je t'envoie; no separate gloss is written over 4989 on 4131.",
 '289': "Fais en manière is readable. Middle section of this telegram has dictionary conflicts; no whole-message exact match certified.",
 '298': "bon oeil is readable on 4133; inferred group boundary.",
 '299': "télégraphique is readable; télégraph / ique split between 481 and 8793 remains inferred.",
 '300': "voie actuelle is readable; inferred group boundary.",
 '311': "4133 has ou directement par une personne à Paris. Proposed 4134:47–51 gives ou / directement / à Paris / une? / personne. This is not an order-preserving literal alignment. Do not certify 8800=une from this block.",
 '312': "Il faut attendre is readable after the disputed preceding block; il is compatible with 2141, not a proof of all preceding positions.",
 '313': "la marche qu'il faut suivre is readable; the terminal block is context-compatible.",
 '314': "qu'il faut suivre is readable; 6951=faut is compatible but remains inferred, as does 9712=faut earlier.",
 '315': "suivre is readable. Clear copy additionally has Je vous embrasse, absent from the proposed 64-group lexical output.",
 '316': "Reçu tes dépêches is readable; inferred boundary for 484.",
 '318': "The clear copy has enverrai à Paris, but audited B 4161:5 reads 6925 / Paris (sample 419). Presence of à in the phrase does not establish that it belongs inside 6925.",
 '326': "a reçu is readable. Other same-key occurrences transcribe reçu / reçue, but were not newly read here.",
 '328': "pour que is readable; independently audited B 4111:16 has 8926 / pour que (sample 147).",
 '330': "cela serait considéré is readable; independently audited B 4111:54 has 6187 / serait (sample 179).",
 '331': "mauvais vouloir is readable; inferred boundary.",
 '332': "il sera envoyé is readable; inferred boundary.",
 '334': "Bien entendu is readable; inferred phrase-group boundary.",
 '335': "une autre destination is readable; inferred boundary.",
 '336': "et que j'ai promis is readable; inferred boundary.",
 '337': "j'ai promis is readable. A different-key 4116b occurrence cannot certify key B.",
 '338': "ordres religieux is readable; inferred boundary.",
 '340': "et qu'il faut qu'il finisse is readable; inferred boundary.",
 '343': "c'est cela le motif is readable; inferred boundary.",
 '356': "car je ne sais is readable after the cipher's introductory groups, not covered by the clear text. No whole-message exact match.",
 '372': "je t'écrirai is readable; independently audited B 4132:22 reads 8237 / rai (sample 293).",
 '373': "4145 clearly has content d'en finir avec. Old assignments 3155=d'en and 6988=finir conflict with direct B 6988=r on 4151:48 and 4155:31 (samples 389,409). With r fixed, a possible contiguous split would require denfini / r; that is a conditional alternative, not a newly adopted value for 3155.",
 '375': "sur ton mari is readable; the repeated code 10929 is compatible with ton.",
 '377': "sur Vimercati is readable; inferred group boundary."
}
supported = {'279','328','330','372'}
disputed = {'311':'order_disputed','318':'scope_disputed','373':'boundary_disputed'}
extra = ['ALIGNMENT_status','ALIGNMENT_candidate','ALIGNMENT_source_frames','ALIGNMENT_evidence']
selected = []
for row in rows:
    row.update({k:'' for k in extra})
    if row['id'] not in notes:
        continue
    status = disputed.get(row['id'], 'external_gloss_supported' if row['id'] in supported else 'context_compatible_not_unique')
    row.update(dict(zip(extra,[status,row['value_transcribed'],contexts[row['frame']][0],notes[row['id']]])))
    selected.append(row)
assert len(rows)==446 and len(selected)==36
assert len({r['id'] for r in rows})==446
assert all(r['REVIEW_value']=='-' for r in selected if r['id']!='373')
for path, data, cols in [(OUT/'audit_sample_reviewed.tsv',rows,fields+extra), (OUT/'alignment_followup_36.tsv',selected,fields+extra)]:
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols,delimiter='\t');w.writeheader();w.writerows(data)
with (OUT/'clear_witness_passages.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['cipher_frame','clear_frames','reading_scope','plaintext'])
    for k,(source,txt) in contexts.items():w.writerow([k,source,'working passage transcription; accents/punctuation normalized; not a diplomatic edition',txt])
manifest=[]
for p in sorted((WORK/'source_images').glob('*.jpg')):
    manifest.append({'frame':p.stem[-4:],'identifier':p.stem,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'url':f'https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/{p.stem}-medium.jpg'})
assert len(manifest)==9
(OUT/'source_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
counts=collections.Counter(r['ALIGNMENT_status'] for r in selected)
(OUT/'followup_checks.json').write_text(json.dumps({'sample_rows_preserved':len(rows),'followup_rows':len(selected),'status_counts':dict(counts),'new_source_images':len(manifest),'complete_telegram_literal_alignments_certified':0,'review_columns_unchanged':True},indent=2)+'\n')
print(json.dumps(dict(counts)))
