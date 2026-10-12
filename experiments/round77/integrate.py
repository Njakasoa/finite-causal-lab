"""Integrate only reviewed77 leaves; retain all earlier claim bytes."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
GROUPS=('g48','g109','g162')
EXCLUDED=[48,49,51,109,110,111,112,162]


def read(name):return json.loads((ROOT/name).read_text())
def dump(path,value):path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')


def main():
    certificates=[read(f'experiments/round77_construct/certificate_{g}.json') for g in GROUPS]
    for g in GROUPS:
        assert read(f'experiments/round77_construct/verification_{g}.json')['status'].startswith('PASS')
        assert read(f'experiments/round77_review/final_{g}/verification.json')['status']=='PASS_INDEPENDENT_RATIONAL_REVIEW'
    totals={k:sum(d[k] for d in certificates) for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')}
    obligations=[pair for d in certificates for pair in d['obligations']]
    assert len(obligations)==len(set(map(tuple,obligations)))==13
    assert totals['cells']==190
    sources=Counter(c['source'] for d in certificates for case in d['cases'] for c in case['cells'])
    maps=Counter(c['angle_map'] for d in certificates for case in d['cases'] for c in case['cells'])
    auxiliary='experiments/round77_review/final_auxiliary/'
    exposure=read(auxiliary+'exposure/exposure_verification.json')
    mutations=read(auxiliary+'mutation_verification.json')
    connectivity=read(auxiliary+'connectivity/connectivity_verification.json')
    for document in (exposure,mutations,connectivity):assert document['status'].startswith('PASS')
    classification=read('experiments/round77_singular/classification_verification.json')
    bridge=read('experiments/round77_singular/reduction_bridge_verification.json')
    assert classification['status']=='PASS' and bridge['status']=='PASS'
    assert classification['partition_audit']['all_partitions']==4140
    public=read('experiments/round77/public_review_verification.json')
    assert public['status'].startswith('PASS') and len(public['runs'])==2
    classical=read('experiments/round77_classical/verification.json')
    assert classical['group_count']==10
    prior=read('experiments/round76/remaining_after.json')
    rows=[row for row in prior['remaining'] if row['index'] not in EXCLUDED]
    removed=[row for row in prior['remaining'] if row['index'] in EXCLUDED]
    old_obligations=[[row['index'],s] for row in removed for s in row['open_signs']]
    assert sorted(old_obligations)==sorted(obligations)
    assert len(rows)==4 and all(row['aligned_compatible'] for row in rows)
    remaining={'status':'PASS_EXACT_CATALOGUE_UPDATE',
       'remaining_mixed_labels':len(rows),'remaining_outside_alignment_labels':0,
       'remaining_signed_obligations':sum(len(row['open_signs']) for row in rows),
       'remaining_outside_alignment_signed_obligations':0,
       'newly_excluded_labels':EXCLUDED,'newly_excluded_signed_obligations':obligations,
       'remaining':rows,'not_existence_or_optimality_claim':True}
    assert remaining['remaining_signed_obligations']==7
    dump(HERE/'remaining_after.json',remaining)
    dump(HERE/'aggregation_audit.json',{'status':'PASS_EXACT_AGGREGATION',**totals,
       'source_histogram':dict(sources),'angle_map_histogram':dict(maps),
       'new_signed_obligations':obligations,'fully_excluded_labels':EXCLUDED,
       'rejected_mutations':mutations['count'],'not_global_closure':True})

    additions=[
      {'id':'FCL-256',
       'statement':'MM77 exclut les huit dernières cartes mixtes hors H0∪H1 :48,49,51,109,110,111,112,162 ; treize obligations signées nouvellement certifiées. Il reste quatre étiquettes mixtes compatibles et sept obligations signées, aucune hors H0∪H1 dans ce catalogue.',
       'hypotheses':'IG/CP/PB, T=3, huit populations entières positives, c,h>0, hard1000 strict, exactement une paire dure utilisable et sept colonnes douces tendues pour le même dual et le même couplage effectif. Deux angles indépendants, masses nulles et singularités admises. Les colonnes diagonales supplémentaires sont raccordées à DL65 sur les unions59/116/117/167.',
       'dependencies':['MX72 pour la reconstruction complète de masses et gradients','MM74–MM76 pour les exclusions antérieures','Audit du dual et DL65 pour les diagonales'],
       'status':['Preuve analytique par contradiction de masses ou gradients nécessaires',
          f'{totals["cells"]} simplexes ; {totals["coefficient_slots"]} positions Bernstein ; {totals["positive_coefficients"]} coefficients positifs ; {totals["excluded_zero_faces"]} faces nulles non physiques',
          'Listes rationnelles intégrales et reconstructions catégorielles indépendantes comparées',
          f'{mutations["count"]} corruptions ciblées rejetées ; contre-revue favorable',
          'Aucune existence ou optimalité annoncée pour113/161/164/165 ; aucune fermeture globale'],
       'evidence':['proofs/mixed_mass_obstructions_77.md','experiments/round77_review/audit.md',
          'experiments/round77/remaining_after.json','reports/round77_validation.json'],
       'novelty':'Réduction locale certifiée ; priorité historique et portée majeure externe non établies.'},
      {'id':'FCL-257',
       'statement':'SG77 : tout transport catégoriel invariant à deux couches satisfaisant les marges CP avec huit populations positives a un graphe agrégé connecté. Sa matrice énergétique projetée de dimension5 est définie positive, y compris lorsque certaines masses de transport sont nulles.',
       'hypotheses':'T=3,k=1,profil canonique A2/S1 ; populations (l−a,a,r−b,b,l−a+s,a−s,r−b−s,b+s)>0, s=±1, c=2l−r>0,h=2r−l>0 ; deux transports effectifs non négatifs avec leurs marges de couches, et congruence CP nécessaire conservée. Potentiels invariants sous échange des deux modes A, projection physique à trois contraintes. Pas de conclusion automatique sur le Laplacien complet de tous les états/modes.',
       'dependencies':['Bilans de composantes dans les deux couches et comptage des modes hauts','Congruence CP nécessaire : le seul découpage exceptionnel impose L|s avec L≥3','Énergie de graphe à poids positifs et paramétrisation injective P:R5→H5⊂R8','IC76 pour la réduction locale en faisceau de rang4'],
       'status':['Preuve analytique uniforme ; énumération exacte des4140partitions, huit candidates déconnectées rejetées par identités',
          'Reconstruction indépendante des127coupures et contre-exemples aux suppressions de CP ou de la seconde couche',
          'Raccord au bloc physique de dimension5 contre-relu, stationnarité5⇔8 par les directions propres pondérées ; conditions de noyau conservées dans les exemples hors contrat',
          'La condition PD de IC76 est automatique sur tout point de transport réellement admissible sous ce contrat ; les154supports indépendants restent non fermés',
          'Populations absentes et raccord causal global non couverts ; borne globale32 inchangée'],
       'evidence':['proofs/cp_transport_connectivity.md','experiments/round77_singular/classification_verification.json',
          'experiments/round77_singular/reduction_bridge_verification.json',
          'experiments/round77_review/final_auxiliary/connectivity/connectivity_verification.json','reports/round77_review.md'],
       'novelty':'Raccord arithmétique local candidat ; outil laplacien classique lu séparément, audit de priorité globale non réalisé.'},
      {'id':'FCL-258',
       'statement':'Outils auxiliaires77 : quotient rationnel positif d’un faisceau PSD sur un intervalle non dégénéré, borne de degré2rangD−2 des points critiques isolés ; une unique quadrique rationnelle avec contraintes linéaires rationnelles mixtes possède un témoin dans un corps réel commun de degré≤2 dès qu’elle possède un témoin réel, même pour une Hessienne indéfinie.',
       'hypotheses':'Faisceau symétrique rationnel positif sur[a,b],a<b et second membre orthogonal au noyau commun ; branche non plate et rangD≥2 pour un degré critique. Pour la quadrique : nombre fini de contraintes affines rationnelles larges/strictes, gradient restreint à la strate active, une seule équation quadratique.',
       'dependencies':['Élimination rationnelle, dérivée d’inverse, Schur et convexité matricielle','Densité rationnelle dans une strate affine et constance sur le lieu critique','Lectures primaires ciblées Boyd–Vandenberghe et Chung ; aucune attribution supplémentaire de mémoire'],
       'status':['Preuves analytiques et dix groupes illustratifs d’identités exactes distincts',
          'Deux consultations publiques Claude Opus5.5High terminées normalement en287,789s et249,896s avec timeout3600s, sans outils ni contexte privé',
          'Facteur2 faux dans le Taylor de Claude corrigé exactement ; argument de signe conservé',
          'Aucune formalisation compilée, complexité polynomiale, résolution de plusieurs quadriques ou application causale automatique'],
       'evidence':['proofs/rational_pencils_and_quadrics.md','experiments/round77_classical/verification.json',
          'experiments/round77/public_source_audit.json','experiments/round77/public_review_verification.json'],
       'novelty':'Outils auxiliaires reconstruits ; aucune priorité historique nouvelle ou percée majeure revendiquée.'}
    ]
    audits=[{'source':s['primary_pdf_url'],'date':'2026-10-12',
       'status':'Lecture ciblée du texte primaire : '+', '.join(s['sections_read']),
       'report':'experiments/round77/public_source_audit.json',
       'effect_on_scientific_claims':s['scope']} for s in read('experiments/round77/public_source_audit.json')['sources']]
    path=ROOT/'reports/claims.json';prior_text=path.read_text();registry=json.loads(prior_text)
    assert len(registry['claims'])==255 and len(registry['external_source_audits'])==4
    registry['claims'].extend(additions);registry['external_source_audits'].extend(audits)
    marker='\n  ],\n  "external_source_audits"';position=prior_text.index(marker)
    block='\n'.join('  '+line for line in json.dumps(additions,indent=2,ensure_ascii=False).splitlines()[1:-1])
    text=prior_text[:position]+',\n'+block+prior_text[position:]
    position=text.rindex('\n  ]')
    block='\n'.join('  '+line for line in json.dumps(audits,indent=2,ensure_ascii=False).splitlines()[1:-1])
    text=text[:position]+',\n'+block+text[position:]
    assert json.loads(text)==registry and text.startswith(prior_text[:prior_text.index(marker)]+',')
    path.write_text(text)

    section=f'''
## Jalon77 — toutes les cartes mixtes restantes sont compatibles avec H0∪H1

MM77/FCL-256 exclut48,49,51,109,110,111,112,162 : treize obligations signées,
{totals["cells"]} simplexes, {totals["coefficient_slots"]} positions Bernstein,
{totals["positive_coefficients"]} coefficients positifs, {totals["excluded_zero_faces"]} faces nulles non physiques.
Le contrat conserve IG/CP/PB,T=3,huit populations positives,c,h>0,hard1000
strict,une paire dure et sept colonnes douces tendues pour le même dual.
Masses nulles, singularités et deux angles restent admis ; les diagonales
supplémentaires sont raccordées à DL65 sur59/116/117/167.
Restent113,161,164,165 et sept obligations signées ; aucune hors H0∪H1
dans ce catalogue. Leur réalisation et leur optimalité restent ouvertes.

SG77/FCL-257 prouve la connexion du graphe catégoriel des deux couches sous
CP et huit populations positives. Les4140partitions sont classées ; les
huit découpages possibles sont éliminés analytiquement. Le bloc énergétique
invariant projeté5 est défini positif même aux masses nulles. Le raccord
indépendant par127coupures et les contre-exemples hors contrat sont conservés.
La condition PD de IC76 est automatique sur un transport réellement admissible
sous ce contrat ; les154supports indépendants restent non fermés.

FCL-258 conserve des outils rationnels de faisceaux et de quadriques, avec
preuves analytiques et dix groupes exacts illustratifs. Deux revues publiques
Claude Opus5.5High terminées en287,789s et249,896s, chacune avec timeout3600s.
Un facteur2 erroné de Taylor est corrigé ; aucune donnée interne74 transmise.
Trois agents Sol6.1Max pour construction, noyaux et contre-revue. Les sources
primaires Chung et Boyd–Vandenberghe sont lues de façon ciblée, sans audit
global de priorité. Les outils génériques ne sont pas des théorèmes causaux.

Populations absentes et raccord global restent ouverts. Borne universelle32
et degré maximal certifié6 inchangés. Aucune formalisation compilée, priorité
historique ou percée majeure externe établie ; objectif majeur actif.
Voir reports/round77_review.md et reports/round77_validation.json.

'''
    for name in ('README.md','STATE.md','RESEARCH_QUESTION.md'):
        path=ROOT/name;content=path.read_text();position=content.index('\n')+1
        assert '## Jalon77' not in content
        path.write_text(content[:position]+section+content[position:])
    path=ROOT/'reproduce.py';text=path.read_text()
    anchor='    round_seventy_six_auxiliary = json.loads(command(["-B", "-m", "experiments.round76.reproduce_aux"], echo_output=False))\n'
    assert text.count(anchor)==1
    extra=''.join(f'    round_seventy_seven_{g} = json.loads(command(["-B", "-m", "experiments.round77.reproduce_group", "--group", "{g}"], echo_output=False))\n' for g in GROUPS)
    extra+='    round_seventy_seven_auxiliary = json.loads(command(["-B", "-m", "experiments.round77.reproduce_aux"], echo_output=False))\n'
    text=text.replace(anchor,anchor+extra)
    anchor='                      "independent_supports_and_public_method_76": {k:v for k,v in round_seventy_six_auxiliary.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(anchor)==1
    extra=''.join(f'                      "mixed_mass_77_{g}": {{k:v for k,v in round_seventy_seven_{g}.items() if k not in ("sha256", "elapsed_seconds")}},\n' for g in GROUPS)
    extra+='                      "cp_connectivity_and_public_method_77": {k:v for k,v in round_seventy_seven_auxiliary.items() if k not in ("sha256", "elapsed_seconds")},\n'
    path.write_text(text.replace(anchor,anchor+extra))
    path=ROOT/'experiments/round4/entropy_provenance.json';provenance=read(str(path.relative_to(ROOT)))
    provenance['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();dump(path,provenance)
    for source,destination in (('experiments/round77_construct/mass_obstruction_77.md','proofs/mixed_mass_obstructions_77.md'),
                                ('experiments/round77_singular/classification.md','proofs/cp_transport_connectivity.md')):
        (ROOT/destination).write_bytes((ROOT/source).read_bytes())
    table='\n'.join('| '+' | '.join(str(d[k]) for k in ('group','cells','coefficient_slots','positive_coefficients','excluded_zero_faces'))+' |' for d in certificates)
    report=f'''# Bilan scientifique77

Les huit dernières cartes mixtes hors H0∪H1 sont exclues sous le contrat
précis MM77 :48,49,51,109,110,111,112,162. Ce résultat réduit le catalogue
mixte aux quatre cartes compatibles113,161,164,165 ; il ne démontre pas
leur faisabilité ou optimalité, ni l'alignement de tous les supports.

## Certificats exacts et portée

| Groupe | Simplexes | Positions Bernstein | Coefficients positifs | Faces nulles exclues |
|---|---:|---:|---:|---:|
{table}

Treize obligations signées, {totals["cells"]} simplexes,
{totals["coefficient_slots"]} positions exactes. Les listes rationnelles,
inverses de conversion et géométries sont reconstruites indépendamment.
Les séparateurs combinent un numérateur de masse nécessairement non négatif
avec les gradients nuls, ou un gradient signé. Leur forme varie selon les
cellules : aucune identité universelle constante n'est annoncée.
L'histogramme final comporte23Gb stricts directs,23masses directes et
144combinaisons. Les treize exclusions sont uniformes sur le domaine continu
de marges étudié ; elles n'utilisent pas la congruence CP, ni une division
par déterminant, ni une source d'échelle finale. Leurs hypothèses de contenu
effectif, exposition et stationnarité restent nécessaires.
{mutations["count"]} corruptions ciblées sont rejetées. Le dual complet et
les diagonales59/116/117/167 sont contrôlés séparément. Masses nulles,
singularités et angles indépendants ne sont pas supprimés du contrat.

La recherche continue initiale relaxait CP et l'intégralité. Ses racines
locales sont conservées puis rejetées exactement par des masses négatives.
Les échecs de recherche et de lancement restent archivés. La preuve finale
provient de la couverture exacte du domaine, pas de l'absence de résultat
d'un solveur flottant ou d'une grille.

## Connexion arithmétique et singularités

SG77 utilise les marges des deux couches. Pour une composante, elles imposent
AL=SL,AH=SH et AL/l=AH/r. Avec huit populations positives, un graphe
déconnecté aurait exactement deux composantes, chacune rencontrant les
quatre blocs. L'audit classe4140partitions et huit découpages candidats.
Le seul cas non immédiatement contradictoire impose l=r=L,
2a=L+s,2b=L−s. La congruence CP impose alors L|s, impossible pour
s=±1 et L≥3. La preuve est uniforme en populations et masses admissibles ;
l'énumération porte sur les partitions finies, pas sur une grille de profils.

La connexion donne un noyau catégoriel réduit aux constantes. Le sous-espace
physique H5, paramétré injectivement par P:R5→H5⊂R8, élimine ce noyau :
la restriction de l’énergie à H5 est définie positive,
y compris lorsque certaines masses s'annulent. Le relecteur reconstruit
les127coupures et le raccord primaire. Le Laplacien de tous les états/modes,
hors bloc invariant, n'est pas déclaré défini positif par cet argument.
Un témoin de frontière CP(4,3,1,2,−1),Q≡7mod18,contexte(1,0,−1),
possède un intervalle dur singletonθ=1/3 et deux masses dures nulles.
Le contrôleur indépendant y vérifie raw8rang7 et physique5rang5, sans
imposer une stationnarité fictive dans une direction de transport absente.

Un transport déconnecté rationnel à huit populations positives existe si CP
est retiré ; son noyau physique et toute sa famille affine stationnaire sont
conservés. Un profil CP avec couche dure seule déconnectée montre aussi la
nécessité de conserver les deux couches. Les exemples à B non orthogonal
au noyau sont rejetés par compatibilité, sans inversion singulière.

Le pont avec IC76 retire sa condition PD sur tout point réellement admissible
sous CP/huit populations positives. Il conserve rang5, prix libre, masses
forcées nulles, intervalles dégénérés et stationnarité sur les faces ; son
énoncé détaillé reste dans experiments/round77_singular. Aucun des154supports
indépendants n'est exclu par la seule connexion. Le passage à une borne
globale6 demanderait encore les autres strates et le raccord causal global.

## Deux consultations Claude et outils classiques

Claude Opus5.5High a terminé deux appels publics, une seule fois chacun,
en287,789s et249,896s, avec timeout3600s et outils désactivés. Seuls deux
problèmes génériques de faisceaux et de quadriques ont été transmis.
Le payload privé74 déjà en attente n'est pas lu ou transmis.

La racine reconstruit séparément les preuves : noyau intérieur constant,
quotient rationnel positif, stricte convexité sauf branche plate, borne
2rangD−2 ; distinction entre énergie limite et vecteur pseudo-inverse ;
un seul zéro de quadrique rationnelle sous contraintes linéaires mixtes
admet un témoin dans un même corps réel de degré≤2, sans hypothèse de signe
de la Hessienne. Dix groupes illustratifs sont vérifiés exactement.

Une erreur de facteur2 dans le Taylor de Claude est corrigée et contrôlée.
Les références non lues et extensions inutiles ne sont pas importées.
Les lectures ciblées des textes primaires Chung et Boyd–Vandenberghe portent
seulement sur les outils classiques de laplacien, convexité matricielle,
pseudo-inverse et Schur. Le désaccord bibliographique d'une page de Chung
et les tentatives d'accès échouées restent explicitement consignés.
Aucun audit de priorité globale de ces nouvelles applications n'est annoncé.

Deux échecs d'adaptation du schéma de manifeste SG dans l'outil root sont
archivés avant intégration. Le premier diagnostic était incorrect et a été
rectifié explicitement : les clés exactes files_sha256/source_sha256 sont
désormais reconnues, puis les19empreintes de la feuille SG sont vérifiées.
Aucun certificat scientifique gelé n'est modifié par cette correction.
Le premier contrôle auxiliaire de corps quadratique avait également une
soustraction mal transcrite ; son code initial et son erreur sont conservés.

## Limites et suite

Quatre cartes mixtes compatibles et sept obligations signées subsistent ;
les154supports indépendants, populations absentes et raccord global sont
ouverts. Borne universelle32 et degré maximal certifié6 inchangés. Aucune
formalisation compilée, priorité historique ou percée majeure établie.
L'objectif majeur reste actif.

Le rejeu global77 fournit trois groupes et une partie auxiliaire, chaque
expérience≤540s, calculs séquentiels. Les résultats complets et la conservation
des255affirmations et4010fichiers historiques hors six suivis sont consignés
dans reports/round77_validation.json après exécution. Les415tests historiques
inchangés et les consultations Claude ne sont pas relancés.

La prochaine cible est l'exclusion ou la construction exacte des racines
IC76 admissibles sur les154supports, avec les deux duals complets. Le théorème
SG77 simplifie cette tâche en supprimant les singularités dans son contrat.
Un alignement global H0∪H1 ne suit pas encore de la fermeture du seul
catalogue mixte. Les populations absentes exigent une analyse propre.
'''
    (ROOT/'reports/round77_review.md').write_text(report)
    print(json.dumps({'status':'INTEGRATED_FOR_GLOBAL_VALIDATION','claims':258,**totals}))


if __name__=='__main__':main()
