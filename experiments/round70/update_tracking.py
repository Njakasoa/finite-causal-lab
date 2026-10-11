"""Record PL70 after favorable independent freezes; preserve all old claims."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[2]
SUMMARY='''## Jalon70 — seule la carte pure ligne114− reste ouverte

PL70/FCL-244 exclut uniformément114+ et115+ par l'identité
E=36*C*(p+q)*Q : cinq cellules,25025positions de coefficients,
18060positifs et19faces physiquement exclues. La reconstruction indépendante
contrôle matrices, domaines, couverture et inverse de base. Masses nulles
et matrices singulières restent admises ; sept colonnes douces tendues
pour le même dual sont requises.

Avec PL66–PL69, seule114−,hard10,t>1,l≠r demeure ouverte parmi les
cartes pures ligne. Sa réduction entière donne a0≥2 ou a0=1,k1..4.
NR70 prouve ∂tNh<0 uniformément pourk2/3 par30coefficients stricts,
minima45 et17919/64 ; cela prépare la reconstruction de t sans exclure114−.
Deux profils relaxés non entiers ont Q<0, même avec a<1. Les échecs
de subdivisions et ces contre-exemples sont conservés.
Deux profilsCPintérieurs ont aussiQ<0 : ajouter CP seul ne suffit pas.

Les7918contrôles sans racine restent bornés. Une bande distincte jusqu'à
l=1000 contient1900profilsCPmarginaux et1479racines, toutes rejetées
par l'exposition. Ce diagnostic n'est pas une exclusion uniforme114−.
Les42cartes mixtes,158sans circuit,populations absentes et raccord global
restent distincts. H0∪H1 ouvert, borne32 et degré maximal certifié6
inchangés ; aucune formalisation compilée, priorité historique ou percée
majeure établie. Objectif majeur actif.

Voir proofs/pure_line_positive_resultant_obstruction.md,
reports/round70_review.md et reports/round70_next_steps.md.
Trois contre-revues Sol6.1Max, aucun Astra. Claude Opus5.5High reste
prévu avec timeout3600s : son prompt68 précis attend l'accord déjà demandé
après rejet automatique ; aucun nouvel envoi. Pas de push ou publication.

'''

def main():
    # Invoke only AFTER all three explicit favorable GEL70.
    for folder in('round70_analytic','round70_construct','round70_certificate_review'):
        manifest=json.loads((ROOT/'experiments'/folder/'manifest.json').read_text())
        assert manifest['status'].startswith(('FROZEN','GEL70_'))and'FAVORABLE'in manifest['status']
    for name in('README.md','STATE.md','RESEARCH_QUESTION.md'):
        path=ROOT/name;text=path.read_text();assert'## Jalon70'not in text
        first,rest=text.split('\n',1);path.write_text(first+'\n\n'+SUMMARY+rest.lstrip('\n'))
    claim={'id':'FCL-244',
      'statement':'PL70 : exclusion uniforme des cartes pures ligne114+/115+ comme points-selles énergétiques globaux ; avec PL66–PL69, seule114−,hard10,t>1,l≠r reste ouverte parmi les neuf étiquettes pures ligne.',
      'hypotheses':'IG/CP/PB,T=3,huit populations entières positives,c=2l−r>0,h=2r−l>0,hard1000 strict et exactement une paire dure utilisable ; sept colonnes douces tendues pour le même dual,u=z=aX. Masses nulles et matrices singulières admises. Aucun transfert automatique aux sous-supports.',
      'dependencies':['FCL-243 : réduction aux trois cas asymétriques','FCL-242 : reconstruction de la stationnarité et des masses','FCL-240 : exposition et CO','Résultant E=36*C*(p+q)*Q, identité polynomiale vérifiée par multiplication retour indépendante'],
      'status':['Preuve analytique contre-relue favorablement Sol6.1Max',
        'Cinq cellules114+/115+ :25025positions,18060positifs,19faces p/q/h/c nulles ; transformations indépendantes, inverse de base et géométrie exacte',
        'Réduction entière114−nécessaire en cinq branches ; deux quotients réellement négatifs sur profils relaxés non entiers conservés ; aucune exclusion générale114−',
        'NR70 : ∂tNh<0 uniformément poura0=1,k2/3 ;30coefficients tensoriels stricts,minima45 et17919/64 ; reparamétrisationθ=qζ,masse nulle admise',
        '7918contrôles sans racine et bande1900CP/1479racines rejetées par exposition : portées bornées uniquement',
        'Deux profilsCPintérieurs ont Q<0 à un angle rationnel a<1 ; leurs racines violent exposition et trois signes de masses, aucune optimalité annoncée',
        'H0∪H1,42mixtes,158sans circuit,populations absentes,raccord global ouverts ; borne32 et degré maximal certifié6 inchangés ; pas de formalisation compilée'],
      'evidence':['proofs/pure_line_positive_resultant_obstruction.md','experiments/round70/certificate.json','experiments/round70/verification.json','experiments/round70/negative_points_verification.json','experiments/round70_analytic/verification.json','experiments/round70_analytic/normal_verification.json','experiments/round70_construct/verification.json','experiments/round70_construct/verification_large.json','experiments/round70_certificate_review/verification.json','experiments/round70_certificate_review/integer_verification.json','experiments/round70_certificate_review/derivative_verification.json','reports/round70_review.md','reports/round70_validation.json'],
      'novelty':'Progrès interne uniforme et lemme préparatoire. Aucun nouvel audit primaire de priorité70 ; nouveauté historique et percée majeure externe non établies. Claude68 attend toujours l’accord précis déjà demandé, sans nouveau résultat importé.'}
    path=ROOT/'reports/claims.json';text=path.read_text();assert len(json.loads(text)['claims'])==243
    marker='\n  ],\n  "external_source_audits"';assert text.count(marker)==1;position=text.index(marker)
    formatted='\n'.join('    '+line for line in json.dumps(claim,indent=2,ensure_ascii=False).splitlines())
    path.write_text(text[:position]+',\n'+formatted+text[position:])
    path=ROOT/'reproduce.py';text=path.read_text()
    old='    round_sixty_nine = json.loads(command(["-B", "-m", "experiments.round69.reproduce"], echo_output=False))\n'
    new='    round_seventy = json.loads(command(["-B", "-m", "experiments.round70.reproduce"], echo_output=False))\n'
    assert text.count(old)==1 and'round_seventy'not in text;text=text.replace(old,old+new)
    old='                      "pure_line_asymmetric_reduction": {k:v for k,v in round_sixty_nine.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new='                      "pure_line_positive_resultant_obstruction": {k:v for k,v in round_seventy.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(old)==1;path.write_text(text.replace(old,old+new))
    provenance=ROOT/'experiments/round4/entropy_provenance.json';text=provenance.read_text()
    old_hash=json.loads(text)['sha256']['reproduce.py'];assert text.count(old_hash)==1
    provenance.write_text(text.replace(old_hash,sha256(path.read_bytes()).hexdigest()))
    print('Tracking updated: FCL-244; six historical files only.')
if __name__=='__main__':main()
