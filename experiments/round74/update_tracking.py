"""Append two reviewed74 claims without rewriting the historical claim objects."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[2]

def main():
    assert json.loads((ROOT/'experiments/round74/leaf_freezes.json').read_text())['status']=='FAVORABLE_SCIENTIFIC_REVIEW_COMPLETE'
    summary='''## Jalon 74 — deux cartes mixtes supplémentaires exclues

MM74 ferme les cartes144 et145 pour les deux signes, sous IG/CP/PB, T=3,
huit populations entières positives, c,h>0, hard1000 strict, une paire dure
utilisable et sept colonnes douces tendues pour le même dual. Les masses
nulles, singularités et deux contrastes indépendants sont conservés.

FCL-248 rend explicites dix obstructions signées de marges par covecteurs
Farkas exacts. FCL-249 ferme144−/144+/145+ par la masse douce ligne00 et
les deux gradients, puis utilise145− de FCL-248. Le certificat et sa
reconstruction indépendante couvrent90 simplexes,329670 positions de
coefficients Bernstein,310915 positifs et79 faces nulles non physiques.
La frontière a=b n’ajoute aucune colonne pour144/145 ;109+ utiliseDL65
sur sa diagonale, sans supprimer silencieusement une masse additionnelle.

Restent28 étiquettes mixtes,24 hors H0∪H1, et47 contextes signés après les
obstructions74. Les quatre compatibles113,161,164,165 n’ont pas pour autant
une réalisation ou optimalité démontrée. Les158 supports sans circuit,
populations absentes et raccord global restent ouverts. Borne universelle32
et degré maximal certifié6 inchangés. Pas de formalisation compilée,
priorité externe nouvelle ou percée majeure établie. Objectif majeur actif.

Trois agents Sol 6.1 Max ont assuré construction et contre-vérifications.
Le contrôle de jauges PB vérifie60 identités de contextes signés, sans
nouvelle exclusion. Claude Opus 5.5 High est prévu avec timeout1h pour
ce problème approfondi, mais le contrôle automatique a rejeté l’envoi du
nouveau payload interne74 avant création du processus ; autorisation
spécifique demandée et en attente. Aucun contenu74 transmis à Claude.
Voir proofs/mixed_mass_obstructions.md et reports/round74_review.md.

'''
    for name in ('README.md','STATE.md','RESEARCH_QUESTION.md'):
        p=ROOT/name;s=p.read_text();assert '## Jalon 74' not in s
        first,rest=s.split('\n',1);p.write_text(first+'\n\n'+summary+rest.lstrip('\n'))
    common={'hypotheses':'IG/CP/PB, T=3, huit populations entières strictement positives, c=2l-r>0,h=2r-l>0, hard1000 strict, exactement une paire dure utilisable, sept colonnes douces tendues pour un même dual ; masses nulles et matrices singulières admises. Angles a=z/X,b=u/X indépendants. Aucun transfert par simple inclusion aux sous-supports.',
            'novelty':'Conséquences locales certifiées des modèles archivés ; aucun audit primaire externe de priorité nouveau, aucune percée majeure revendiquée.'}
    claims=[dict(common,id='FCL-248',statement='Les branches signées49-,51-,109+,145-,165-,189-,191-,193-,207-,209- sont exclues uniformément par dix identités Farkas de marges ; le raccord diagonal109+ utilise séparément DL65.',
        dependencies=['SC51 et inventaire64','MX72 pour le support effectif','DL65 sur la diagonale109+'],
        status=['Preuve analytique et vérification rationnelle directe des 140 poids de colonnes et 50 coefficients de marges','Contre-vérification indépendante depuis les huit catégories','Aucun signe opposé fermé par ces seules identités','Aucune formalisation compilée'],
        evidence=['experiments/round74_analytic/margin_certificate.json','experiments/round74_analytic/margin_verification.json','experiments/round74/margin_covector_verification.json','experiments/round74_review/verification.json','proofs/mixed_mass_obstructions.md']),
        dict(common,id='FCL-249',statement='Les cartes mixtes144 et145 sont exclues pour les deux signes :144-/144+/145+ par contradiction de masse au stationnaire complet,145- par FCL-248. Restent28 cartes mixtes,24 hors H0∪H1.',
        dependencies=['FCL-248 pour145-','MX72 : B>0, numérateur N00 et Ga=Gb=0','Raccord dual72 du contenu effectif du support'],
        status=['Preuve analytique par P=-N00+cGa+dGb>0','Certificat rationnel couvrant90 simplexes,329670 positions Bernstein,310915 positives,79 faces nulles physiquement exclues','Couverture, masse et coefficients reconstruits indépendamment puis conversion inverse exacte','Construction et deux contrelectures Sol 6.1 Max favorables ; aucune formalisation compilée','Aucune couverture générale H0∪H1 ni changement de degré'],
        evidence=['experiments/round74_construct/certificate.json','experiments/round74_construct/verification.json','experiments/round74_review/verification.json','experiments/round74_analytic/mass_obstruction_review.md','proofs/mixed_mass_obstructions.md','reports/round74_review.md','reports/round74_validation.json'])]
    p=ROOT/'reports/claims.json';s=p.read_text();before=json.loads(s);assert len(before['claims'])==247
    marker='\n  ],\n  "external_source_audits"';assert s.count(marker)==1;pos=s.index(marker)
    rendered=',\n'.join('\n'.join('    '+line for line in json.dumps(claim,indent=2,ensure_ascii=False).splitlines()) for claim in claims)
    s=s[:pos]+',\n'+rendered+s[pos:];after=json.loads(s)
    assert after['claims'][:-2]==before['claims'] and after['external_source_audits']==before['external_source_audits'];p.write_text(s)
    p=ROOT/'reproduce.py';s=p.read_text();old='    round_seventy_three = json.loads(command(["-B", "-m", "experiments.round73.reproduce"], echo_output=False))\n'
    new='    round_seventy_four = json.loads(command(["-B", "-m", "experiments.round74.reproduce"], echo_output=False))\n'
    assert s.count(old)==1 and 'round_seventy_four' not in s;s=s.replace(old,old+new)
    old='                      "public_openai_math_transfer_audit": {k:v for k,v in round_seventy_three.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new='                      "mixed_mass_obstructions": {k:v for k,v in round_seventy_four.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert s.count(old)==1;p.write_text(s.replace(old,old+new))
    p=ROOT/'experiments/round4/entropy_provenance.json';s=p.read_text();old=json.loads(s)['sha256']['reproduce.py'];assert s.count(old)==1
    p.write_text(s.replace(old,sha256((ROOT/'reproduce.py').read_bytes()).hexdigest()))
    print('Tracking74 updated: FCL-248/FCL-249; six historical files only.')
if __name__=='__main__':main()
