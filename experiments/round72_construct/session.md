# Session72 — construction et contre-exemples

Base : `89e7464eefa1509dead0900e7b59a75717d45023`.
Configuration héritée : Sol6.1Max. Propriété exclusive :
`experiments/round72_construct/`. Aucun ancien fichier ou suivi modifié par
cette feuille ; aucun sous-agent, Claude, réseau, installation, export,
push ou publication. Un seul calcul à la fois, alarme540s par programme.

Lectures : AGENTS.md, sections actives README/STATE/RESEARCH_QUESTION,
catalogue_alignment64, inventaire64, catalogueSC51, Poly62 et primitives
catégorielles/RREF64/66. Les suivis ne sont pas des dépendances scientifiques.
Aucune spécialisation pureligne u=z n'est importée par le modèle local.

Commandes scientifiques depuis la racine :

```sh
python3 -B -m experiments.round72_construct.pilot > experiments/round72_construct/pilot.log 2>&1
python3 -B -m experiments.round72_construct.mass_pilot > experiments/round72_construct/mass_pilot.log 2>&1
python3 -B -m experiments.round72_construct.newton_pilot > experiments/round72_construct/newton_pilot.log 2>&1
python3 -B -m experiments.round72_construct.exact_roots > experiments/round72_construct/exact_roots.log 2>&1
python3 -B -m experiments.round72_construct.curate > experiments/round72_construct/curate.log 2>&1
python3 -B -m experiments.round72_construct.check > experiments/round72_construct/check.log 2>&1
python3 -B -m experiments.round72_construct.check --output /tmp/round72_construct_check.json
```

Le dernier appel temporaire est le replay terminal ; il ne réécrit aucune
archive. Les pilotes masses/Newton importent le modèle root après son audit
initial et autorisation de la racine. Le contrôleur final injecte son modèle
local indépendant et ne lance pas Newton.

Paramètres fixés : tailles entières3..10, au plus trois premiers profilsCP
réalisant les marges par cas, angles i/8,j/8 pour1≤i,j≤7. Pour Newton : les
109 cas profil déjà sélectionnés sur27 étiquettes, graines(0.2,0.5,0.8)^2,
60 itérations au plus, résidu normalisé<1e−12, déduplication<1e−7 et domaine
d'itération[−0.1,1.1]^2. Aucune extension après la demande de fermeture du lot.

| Calcul | Durée initiale | Résultat |
|---|---:|---|
|premier modèle48−|0,059s|identités PASS|
|pilote gradients|7,693s|80cas,151profils,4942angles|
|pilote masses|17,236s|54cas,3766angles,7points masses+échelle|
|Newton|14,804s|981tentatives,9convergences distinctes|
|première contraction exacte|1,391s|9boîtes contractantes,9rejets|
|premier replay complet corrigé|50,983s|96modèles,1344numérateurs,9racines rejetées|
|rejeu temporaire terminal|51,676s|égalité à l'archive hors durée ;30fichiers inchangés|

Les JSON conservent les durées exactes ; seul elapsed_seconds est exclu des
comparaisons. Aucun appel proche de540s. Les tentatives ciblées de signe aux
angles voisins sont matérialisées par les témoins curatés. Un triangle
convexe de gradients145+ essayés était insuffisant après ajout de w≤1/2 ;
aucune obstruction uniforme n'en est retenue. Les échecs du test fini de26
séparateurs constants sont conservés dans pilot.json.

## Erreurs conservées

1. La seconde expansion scalaire du premier harness utilisait k*u au lieu
de k*w pour un cube doux. La comparaison polynomiale a immédiatement échoué.
Le modèle catégoriel et les pilotes/certificats n'utilisaient pas ce harness.
Source et trace : check_initial_failed.py, check_initial_failed.log.

2. Le pilote masses attendait le champ soft du modèle root, alors que le
modèle local injecté fournit soft_cells. Les96 comparaisons scalaires avaient
passé, puis KeyError. L'adaptateur accepte désormais les deux interfaces.
Source antérieure : mass_pilot_before_adapter.py ; trace :
check_root_format_failed.log.

3. La première sortie de contraction listait tous les polynômes négatifs,
y compris pour les quatre boîtes a>1, sans qualifier les dénominateurs de
masses. Les intervalles et contractions étaient exacts. La correction fait
primer le domaine et réserve l'interprétation des masses aux cinq boîtes
intérieures avec dénominateurs positifs. Archives :
exact_roots_initial_unqualified.py/.json/.log.

Le premier PASS complet suit ces corrections. Les sources corrigées ont été
rejouées avec --output temporaire ; aucune archive ni trace initiale n'a été
remplacée par ce replay. Une première écriture documentaire apply_patch a
aussi été refusée pour préfixe de ligne manquant ; aucune donnée écrite.

## Contrelecture et gel

La racine a contre-lu favorablement modèle, contractions et distinction des
cinq boîtes physiques/quatre hors domaine. Cette feuille a contre-lu les
preuves CO72/MX72 favorablement. La racine a annoncé leurs versions finales
stables et donné son avis scientifique favorable ainsi que l'autorisation
de GEL72. Le rejeu temporaire est terminal PASS :51,67613230700954s,
égalité JSON hors durée et30 archives octet identiques. La preuve MX72
explicite le contenu du couplage stationnaire lui-même, distinction relue
favorablement. Le manifeste couvre les fichiers propres, les sources
anciennes scientifiques, les deux preuves finales et le modèle root utilisé
en découverte. Les six suivis mutables sont exclus. Aucune formalisation
compilée, exclusion uniforme nouvelle par cette feuille ou priorité
extérieure revendiquée. Après le GEL scientifique explicite, aucun fichier
de ce dossier ne sera modifié.
