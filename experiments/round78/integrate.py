"""Append reviewed round78 results; preserve all historical claim bytes."""
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
CLOSED=[16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151]


def read(name):return json.loads((ROOT/name).read_text())

def dump(path,data):path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')


def main():
    config=read('experiments/round78/freeze_config.json')
    assert config['status']=='ALL_SCIENTIFIC_LEAVES_REVIEWED_AND_TERMINAL'
    summary=read('experiments/round78_independent/finite_stationarity.json')['summary']
    assert summary['fully_excluded_supports']==CLOSED
    remaining=dict(status='PASS_REVIEWED_ROUND78_CATALOGUE_UPDATE',
      independent_labels_before=154,newly_excluded_independent_labels=CLOSED,
      independent_labels_remaining=136,
      independent_phase_sign_obligations_before=664,
      independent_phase_sign_obligations_excluded=214,
      independent_phase_sign_obligations_unclosed=450,
      mixed_labels_not_excluded=[113,161,164,165],mixed_signed_obligations_not_excluded=7,
      known_realized_optimal_mixed_signed_obligations=[[113,1]],
      mixed_signed_obligations_without_known_realization=6,
      D6_bridge_is_tracking_correction_to_existing_result=True,
      compatibility_with_alignment_is_not_forced_alignment=True,
      boundary_connectivity_is_not_boundary_phase_classification=True,
      universal_degree_bound=32,largest_certified_instance_degree=6,
      major_breakthrough_established=False)
    dump(HERE/'remaining_after.json',remaining)
    additions=[
      {'id':'FCL-259',
       'statement':'Raccord D6→SC51[113]+ : le témoin global déjà établi au tour52 réalise hard1000strict avec contexte[0,1,-1,-1],14masses positives,14égalités et14écarts stricts. Son énergie et le corps commun de la selle construite ont degré6. Aucune selle optimale de cette classe ne peut avoir tous ses potentiels ou toutes ses masses dans un même corps réel de degré≤2.',
       'hypotheses':'Contrat IG/CP/PB canonique,T3,k1,m16,r10,q7mod45 ; action avant observation, encodeur/transducteur communs, mémoire m, horloge extérieure, aucune graine persistante gratuite ; paramètres fixés avant limite ; support entier exposé par le même dual de chaque couche.',
       'dependencies':['D6/FCL-218 déjà établi','CP/FCL-219 et SG77/FCL-257','Raccord exact autonome des cellules, marges, duals et stationnarité'],
       'status':['Correction du suivi récent113 sans réalisation ; degré6 causal déjà connu au labo',
          'Le complément CPq3mod45 a soft161 mais hard1110 : il ne réalise pas161/hard1000',
          'Interprétation exacte : unique approximation rang1 dans une métrique rationnelle PD, distance de degré6',
          'Audit borné de neuf anciens témoins et18orientations, aucune absence générale déduite',
          'Compatibilité164/165 avec H1 ne force pas H1 ; aucun alignement global établi',
          'Preuve analytique et calcul exact distincts ; aucune formalisation compilée'],
       'evidence':['proofs/degree_six_catalogue_bridge.md','experiments/round78_aligned/verification.json',
          'experiments/round78_aligned/history_verification.json','experiments/round78_review/audit.md'],
       'novelty':'Le mécanisme abstrait ED6 est antérieur dans les deux primaires ciblés ; priorité du résultat causal non établie.'},
      {'id':'FCL-260',
       'statement':'SG78 : avec au moins une catégorie absente, les marges des deux couches imposent la connexion du graphe des catégories présentes dans toute la branche canonique T3,k1,c,h>0. Aucune congruence CP n’est nécessaire sur cette frontière. Le bloc physique a dimensionN−3 et son énergie est définie positive ; le système physique est équivalent à la stationnarité complète sur les catégories présentes.',
       'hypotheses':'Contrat IG/CP/PB, transport invariant sous échange des deuxA, populations canoniques non négatives,s±1,l,r>0,c,h>0 ; supprimer les catégories nulles avant W^{-1}. Deux centrages modaux et orthogonalité pondérée à la direction de type ; aucune PD5 annoncée siN<8.',
       'dependencies':['Bilans de composantes des deux couches','Trois directions propres pondérées et énergie somme de carrés','SG77 seulement pour combiner avec le cas huit populations positives sousCP'],
       'status':['Preuve analytique uniforme,80motifs de présence et1840coupures exactes',
          'Contrôles rationnels illustratifs distincts de la preuve, contre-vérification indépendante',
          'Masses nulles et intervalles dégénérés conservés ; potentiel rationnel seulement si transport rationnel',
          'Ne réalise ni exclut à lui seul un support ; ne classe pas les phases de frontière',
          'Aucune formalisation compilée, nouvelle borne de degré ou priorité historique'],
       'evidence':['proofs/population_boundary_connectivity.md','experiments/round78_boundary/verification.json',
          'experiments/round78_review/sg_population_boundary.md','experiments/round78_review/initial_boundary/boundary_verification.json'],
       'novelty':'Extension locale de régularité, audit de priorité globale non réalisé.'},
      {'id':'FCL-261',
       'statement':'IC78 exclut uniformément18supports doux indépendants sous hard1000strict :16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151. Toutes leurs phases physiques SC51 et les deux signes sont couverts. Restent136des154supports auparavant non fermés.',
       'hypotheses':'IG/CP/PB,T3,k1,huit populations entières strictement positives,c,h>0,une paire dure ; supports entiers exposés par leur dual commun même à masse nulle ; compatibilité et prixlibreζ du rang5 conservés ; paramètres fixés avant limite.',
       'dependencies':['IC76 reconstruction affine des marges et polynôme critique','SG77 régularité sousCP, vérification indépendante de275matrices de bord PD','Identités Farkas rationnelles et plafonds l,r<3K ; CRT CP nécessaire ; Sturm et signes exacts'],
       'status':['16/17 exclus analytiquement par les seules marges douces et intégralité',
          '163certificats directs ;51domaines entiers finis prouvés,26sans profilCP et25listesCP exhaustives',
          '159pinceaux :275bords échouent le circuit,43singletons,61sans racine intérieure,55racines hors branche',
          '214sur664obligations signées exclues ;450sans plafond trouvé restent ouvertes',
          '11supports de rang6 et7de rang5 ; aucun transfert par simple inclusion de supports',
          'Preuve analytique et vérification exacte, contre-revue indépendante ; aucune formalisation compilée'],
       'evidence':['proofs/independent_profile_obstructions_78.md','experiments/round78_independent/claim_proposal.json',
          'experiments/round78_independent/finite_stationarity.json','experiments/round78_review/audit.md','reports/round78_validation.json'],
       'novelty':'Exclusions locales candidates ; aucune antériorité globale ou percée majeure établie.'}
    ]
    audits=[{'source':s['url'],'date':'2026-10-12',
       'status':'Lecture primaire ciblée : '+', '.join(s['read_passages']),
       'report':'experiments/round78/public_source_audit.json',
       'effect_on_scientific_claims':s['verified_content']+' '+s['local_inference_separate']} for s in read('experiments/round78/public_source_audit.json')['sources']]
    path=ROOT/'reports/claims.json';prior=path.read_text();registry=json.loads(prior)
    assert len(registry['claims'])==258 and len(registry['external_source_audits'])==6
    registry['claims'].extend(additions);registry['external_source_audits'].extend(audits)
    marker='\n  ],\n  "external_source_audits"';position=prior.index(marker)
    block='\n'.join('  '+line for line in json.dumps(additions,indent=2,ensure_ascii=False).splitlines()[1:-1])
    text=prior[:position]+',\n'+block+prior[position:]
    position=text.rindex('\n  ]');block='\n'.join('  '+line for line in json.dumps(audits,indent=2,ensure_ascii=False).splitlines()[1:-1])
    text=text[:position]+',\n'+block+text[position:]
    assert json.loads(text)==registry and text.startswith(prior[:prior.index(marker)]+',')
    path.write_text(text)
    section='''
## Jalon78 — dix-huit supports indépendants exclus et raccord D6→113+

IC78/FCL-261 exclut18supports doux indépendants :
16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151.
Toutes leurs phases physiques SC51 et les deux signes sont couverts sous
IG/CP/PB,T3,k1,huit populations positives,c,h>0,hard1000strict et exposition
des supports entiers, même à masse nulle. Restent136des154supports.
Les plafonds l,r<3K sont prouvés par des identités Farkas rationnelles ;
51domaines entiers finis sont donc exhaustifs.159pinceaux et275points de bord
sont contrôlés exactement,43singletons conservés.16/17 ont aussi une preuve
analytique par les seules marges douces.214sur664obligations sont exclues.

FCL-259 corrige le suivi récent : D6/52 réalise déjà113+ avec14masses positives,
14égalités et14écarts stricts. Le degré6 était établi au tour52 ; ce tour
raccorde son indice et prouve l’obstruction à une selle en corps de degré≤2.
Son complément a soft161 mais hard1110 : il ne réalise pas161/hard1000.
Les cartes113,161,164,165 restent non exclues ; parmi leurs7obligations
signées,113+ est réalisée et optimale,6n’ont pas ce raccord connu.
Compatibilité avec H0∪H1 ne signifie pas alignement forcé, notamment164/165.
Les formulations historiques77 plus fortes sont rectifiées ici ; leurs
artefacts gelés restent conservés.

SG78/FCL-260 prouve la connexion avec des populations nulles sur les seules
catégories présentes, sansCP sur cette frontière. La dimension physique est
N−3 ; aucune matrice5 positive n’est annoncée siN<8.80motifs et1840coupures
sont reconstruits indépendamment. Combiné avecSG77, ce résultat couvre la
régularité de la branche canoniqueCP non négative pourc,h>0 ; les phases de
frontière et le raccord causal global demandent encore leurs preuves.

Deux consultations publiques Claude Opus5.5High terminées en346,318s et
261,864s, timeout3600s chacune. AgentsCodex de recherche Sol6.1Max.
L’audit corrige des sur-affirmations sur les racines intérieures et les
familles singulières ; aucun algorithme complet ni famille entièreIG importé.
Deux textes primaires proches confirment que le mécanisme géométriqueED6
est classique. La priorité du résultat causal n’est pas établie.

Borne universelle32 et degré maximal certifié6 inchangés. Aucune formalisation
compilée ou percée majeure externe établie ; objectif majeur actif.
Voir reports/round78_review.md et reports/round78_validation.json.

'''
    for name in ('README.md','STATE.md','RESEARCH_QUESTION.md'):
        path=ROOT/name;content=path.read_text();position=content.index('\n')+1
        assert '## Jalon78' not in content
        path.write_text(content[:position]+section+content[position:])
    path=ROOT/'reproduce.py';text=path.read_text()
    anchor='    round_seventy_seven_auxiliary = json.loads(command(["-B", "-m", "experiments.round77.reproduce_aux"], echo_output=False))\n'
    assert text.count(anchor)==1
    text=text.replace(anchor,anchor+'    round_seventy_eight = json.loads(command(["-B", "-m", "experiments.round78.reproduce"], echo_output=False))\n')
    anchor='                      "cp_connectivity_and_public_method_77": {k:v for k,v in round_seventy_seven_auxiliary.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(anchor)==1
    text=text.replace(anchor,anchor+'                      "independent_obstructions_and_population_boundary_78": {k:v for k,v in round_seventy_eight.items() if k not in ("sha256", "elapsed_seconds")},\n')
    path.write_text(text)
    path=ROOT/'experiments/round4/entropy_provenance.json';provenance=read(str(path.relative_to(ROOT)))
    provenance['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();dump(path,provenance)
    for source,dest in (('experiments/round78_aligned/proof.md','proofs/degree_six_catalogue_bridge.md'),
                       ('experiments/round78_boundary/proof.md','proofs/population_boundary_connectivity.md'),
                       ('experiments/round78_independent/derivation.md','proofs/independent_profile_obstructions_78.md')):
        (ROOT/dest).write_bytes((ROOT/source).read_bytes())
    print(json.dumps(dict(status='INTEGRATED_FOR_GLOBAL_VALIDATION',claims=261,external_source_audits=8,independent_labels_remaining=136)))


if __name__=='__main__':main()
