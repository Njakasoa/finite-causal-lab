"""Record PL69 after all favorable independent freezes; preserve old claims."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[2]
SUMMARY='''## Jalon69 — les cartes114/115 se réduisent à trois cas asymétriques

PL69/FCL-243 exclut les 14 contextes signés autres que hard10,t>1
par 290 cellules : 1 133 550 positions de coefficients, 936 124 positifs
et 1 102 faces physiquement exclues. La cellule restante du diagnostic68
est fermée par la somme de deux témoins. Un contrôle indépendant reconstruit
la couverture et les coefficients ; aucune exception arithmétique de face.

Les marges excluent115− dans hard10,t>1. Sur l=r, CP et les marges
éliminent114+ et115+ ; la famille restante114− est exclue uniformément
par un résultant à 35 coefficients Bernstein strictement positifs, minimum
1701/64. Les masses nulles et matrices singulières restent admises.

Restent seulement114−,114+,115+ avec hard10,t>1 et l≠r dans ces deux
cartes, toujours sous sept colonnes douces tendues, IG/CP/PB et huit
populations positives. Les 42 cartes mixtes, 158 sans circuit, populations
absentes et raccord global restent distincts. H0∪H1 demeure ouvert ; borne32
et degré maximal certifié6 inchangés. Pas de formalisation compilée, de
nouvelle priorité historique ou de percée majeure établie. Objectif actif.

Le balayage exact 3≤l,r≤12 et ses 97 résultants sans racine restent bornés.
Les échecs de multiplicateurs et la comparaison CO locale réfutée sont
conservés. Voir proofs/pure_line_asymmetric_reduction_final.md,
reports/round69_review.md et reports/round69_next_steps.md.

Claude Opus5.5 High reste prévu avec timeout3600s. L'envoi du seul prompt68
attend l'accord précis déjà demandé après rejet automatique ; aucun nouvel
appel Claude. Trois contre-revues Sol6.1Max, aucun Astra. Pas de push.

'''


def main():
    # Root convention: invoke only after all three explicit favorable GEL69.
    for folder in('round69_analytic','round69_construct','round69_certificate_review'):
        manifest=json.loads((ROOT/'experiments'/folder/'manifest.json').read_text())
        assert manifest['status'].startswith('FROZEN')and'FAVORABLE'in manifest['status']
    for name in('README.md','STATE.md','RESEARCH_QUESTION.md'):
        path=ROOT/name;text=path.read_text();assert'## Jalon69'not in text
        first,rest=text.split('\n',1);path.write_text(first+'\n\n'+SUMMARY+rest.lstrip('\n'))
    claim={'id':'FCL-243',
       'statement':'PL69 : tout point-selle global des cartes pures ligne114/115 doit être114−,114+ ou115+, dans le contexte hard10,t>1 avec l≠r.',
       'hypotheses':'IG/CP/PB ; T=3 ; huit populations entières positives ; c=2l−r>0,h=2r−l>0 ; hard1000 strict et une seule paire dure utilisable ; sept colonnes douces tendues pour le même dual, u=z=aX. Masses nulles et matrices singulières admises.',
       'dependencies':['FCL-240 : exposition et CO','FCL-242 : reconstruction uniforme des cinq équations et des14masses','Congruences CP nécessaires du jalon52 ; aucun retrait automatique de colonne tendue'],
       'status':['Preuve analytique contre-relue favorablement Sol6.1Max',
           '14contextes :290cellules,1133550positions,936124positifs,1102faces toutes p/q/h/c nulles ; constructions exactes indépendantes',
           '115−,hard10,t>1 : somme de masses non négatives égale−2q<0',
           'Diagonale l=r : réduction CP/marges et famille114− exclue par35coefficients tensoriels stricts ; minimum1701/64 ; inversion exacte de base',
           'Balayage3≤l,r≤12 borné :97résultants à cinq coefficients stricts ; aucune exclusion uniforme asymétrique',
           'Pas de formalisation compilée ; H0∪H1 ouvert, borne32 et degré maximal certifié6 inchangés'],
       'evidence':['proofs/pure_line_asymmetric_reduction_final.md','experiments/round69/certificate_below.json',
           'experiments/round69/verification_below.json','experiments/round69/verification_marginal_identities.json',
           'experiments/round69/verification_diagonal_resultant.json','experiments/round69_analytic/verification.json',
           'experiments/round69_construct/verification.json','experiments/round69_certificate_review/verification.json',
           'reports/round69_review.md','reports/round69_validation.json'],
       'novelty':'Réduction interne uniforme à trois cas asymétriques. Aucun nouvel audit primaire de priorité69 ; aucune nouveauté historique ni percée majeure extérieure établie. Claude68 attend toujours un accord précis sur le prompt, sans nouveau résultat importé.'}
    path=ROOT/'reports/claims.json';text=path.read_text();assert len(json.loads(text)['claims'])==242
    marker='\n  ],\n  "external_source_audits"';assert text.count(marker)==1;position=text.index(marker)
    formatted='\n'.join('    '+line for line in json.dumps(claim,indent=2,ensure_ascii=False).splitlines())
    path.write_text(text[:position]+',\n'+formatted+text[position:])
    path=ROOT/'reproduce.py';text=path.read_text()
    old='    round_sixty_eight = json.loads(command(["-B", "-m", "experiments.round68.reproduce"], echo_output=False))\n'
    new='    round_sixty_nine = json.loads(command(["-B", "-m", "experiments.round69.reproduce"], echo_output=False))\n'
    assert text.count(old)==1 and'round_sixty_nine'not in text;text=text.replace(old,old+new)
    old='                      "pure_line_54_55_exclusion": {k:v for k,v in round_sixty_eight.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new='                      "pure_line_asymmetric_reduction": {k:v for k,v in round_sixty_nine.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(old)==1;path.write_text(text.replace(old,old+new))
    provenance=ROOT/'experiments/round4/entropy_provenance.json';text=provenance.read_text()
    old_hash=json.loads(text)['sha256']['reproduce.py'];assert text.count(old_hash)==1
    provenance.write_text(text.replace(old_hash,sha256(path.read_bytes()).hexdigest()))
    print('Tracking updated: FCL-243; six historical files only.')
if __name__=='__main__':main()
