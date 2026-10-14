# Notes de session — contribution inverse-puissance — 14 octobre 2026

Consigne parent : préserver G039 (434 modules / 2761 déclarations), construire
les constantes inverse-puissance depuis les vrais minima et la vraie limite
entière par classe ; seules deux nouvelles sources et des notes distinctes
sont modifiées par cette contribution. Aucun Claude, sous-agent, commit,
push, publication, contact, paiement ou licence nouvelle.

Instructions locales, README, STATE et RESEARCH_QUESTION consultés avant
l'implémentation. Dépendances utiles relues : GHClassLimit (G039),
GHIntegerSecondOrderBound (G035), InversePowerBounds et ScalarRootLimit.
La dernière fournit l'identité géométrique exacte, également valide à 1.

Les deux premières compilations du module d'algèbre ont échoué sur des
détails d'élaboration : deux commandes `ring` après des buts déjà fermés
par `field_simp`, puis le dépliage de la division pointwise des fonctions.
La correction utilise `Pi.div_def`, présent dans cette version de Mathlib.
Chaque source, journal et paramètre de ces essais est conservé séparément.
Il n'y a eu ni hypothèse mathématique ajoutée, ni modification des anciens
modules pour ces corrections.

La troisième compilation de GeneralTensorInversePowerLimits réussit en
3,219 s, sans avertissement. La première compilation du raccord terminal
GeneralTensorGHClassConsequences réussit en 2,819 s, sans avertissement.
Chaque compilation emploie le verrou partagé, `-j2`, plafond 540 secondes,
et le lanceur prescrit qui vérifie l'immutabilité de la source pendant
la compilation. Aucune source compilée n'a été modifiée pendant son essai.

Commandes exactes (depuis la racine du dépôt) :

    flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_class_positivity_20261014/compile.py DegreeSix.GeneralTensorInversePowerLimits --tag inverse_power
    flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_class_positivity_20261014/compile.py DegreeSix.GeneralTensorGHClassConsequences --tag inverse_power

Le premier module compte deux définitions et huit théorèmes ; le second
un théorème terminal. Les 11 noms et empreintes finales sont consignés dans
`inverse_power_result.json`, avec les quatre comptes rendus de compilation.
L'absence de sorry, admit, native_decide et axiome dans les nouvelles sources
est contrôlée. L'audit global indépendant des axiomes et l'intégration au
prochain certificat restent à la charge de l'orchestration parent.

Le jalon local ferme les DEUX constantes tensoriellement normalisées pour
chaque classe de la période G039. Il préserve D et P avant tous les résidus
et couvre explicitement les classes de constante nulle. Le pont causal
général et les autres obligations citées dans `inverse_power_scope.md`
restent ouverts. Le goal partagé n'a pas été consulté ni modifié.
