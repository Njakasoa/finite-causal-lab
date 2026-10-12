# Session75 — revue indépendante des obstructions mixtes

Propriété exclusive : `experiments/round75_review/`. L'historique74 et les
fichiers globaux restent confiés à la racine. Aucun gel sans son instruction
explicite. Aucun sous-agent, contact, appel Claude, installation, push ou
publication. Python standard et arithmétique `Fraction` ; un seul calcul
propre actif et alarme540s pour chaque commande scientifique.

Lectures documentaires avant calcul : AGENTS.md, sections actives README.md,
STATE.md et RESEARCH_QUESTION.md, interface/quantificateurs, MM74 et MX72,
modèle/checker/duals/mutations de round74_review, conteneur Poly62, nouveaux
probes75 et preuve familiale216/217. La racine a explicitement retenu les
calculs au début pour respecter quatre processus globaux, puis les a
autorisés après terminaison de son petit contrôle. Aucun calcul scientifique
n'a précédé cette autorisation.

Le modèle huit catégories74 est copié dans75. Le contrôle de couverture et
la conversion homogène74 sont également copiés localement et adaptés au
nouveau certificat explicite. Seul le conteneur rationnel Poly62 est importé
de l'historique ; aucun modèle ou vérificateur constructeur74/75 n'est
importé. Les seules données externes au sous-lot sont les cellulesSC51,
contextesSC64 et certificats canoniques à comparer.

Commandes lancées depuis le dépôt avec `/bin/bash`, `login=false`,
`workdir` absolu et `require_escalated`, conformément au contexte du parent :

    python3 -B -m experiments.round75_review.check --output experiments/round75_review/review_216_217
    python3 -B -m experiments.round75_review.exposure --output experiments/round75_review/review_216_217
    python3 -B -m experiments.round75_review.mutations --output experiments/round75_review/review_216_217

Les flux sont redirigés dans les fichiers `check_216_217.log/.stderr`,
`exposure_216_217.log/.stderr` et `mutations_216_217.log/.stderr` du sous-lot.
Chaque commande accepte `--output DIRECTORY` et n'écrit que dans ce
répertoire, outre les flux gérés par l'appelant.

Premier contrôle indépendant : PASS14.247546s ;64simplexes,
190080positions,166320coefficients positifs et134faces nulles exclues.
Duaux : PASS0.049422s ;12domaines et84colonnes manquantes strictes,
diagonales incluses, aucune colonne supplémentaire. Mutations :
PASS18.390035s ;26corruptions rejetées. Ces premières sorties sont
conservées et la racine et le constructeur ont reçu les conclusions.

Les bornes de masse dure θ≤2ρ, θ≤2αS et θ≤U sont ajoutées comme trois
identités exactes explicites au modèle indépendant après ce premier passage.
Un contrôle final de ce code courant sera consigné avant tout gel.

Avis scientifique favorable216/217 sous le contrat MM75 précis. Aucun
constat d'antériorité, formalisation compilée ou clôture globale. Les
échecs de recherche du constructeur ne sont pas des contre-exemples
physiques. La racine garde les mises à jour du registre, STATE.md et du
raccord global.

## Extension et résultat final

La racine a explicitement étendu le mandat aux huit branches signées
126..129. Les contextes reconstruits sont (0,1,−1), avec ordre physique
b≤a. Le premier contrôle passe en 60.981510s : 164simplexes,
869880positions, 768703coefficients positifs et237faces nulles exclues.
Les trois cellules126−23,127−0,1 utilisent a=u,b=uv. Le contrôle combine
les gradients originaux avant substitution et vérifie l'inverse polynomial
exact de cette substitution. La stricte positivité reste limitée à v<1.

Le contrôle dual indépendant dérive b≤a par un coût réduit strictement
négatif sur tout a<b. Les diagonales ajoutent ligne01 pour126/127 et
ligne20 pour128/129. Les huit égalités restent présentes pour un même
dual : les unions sont exactement116 ou117 etDL65 est requis. Le
contrôle de portée refuse une diagonale absente, une masse ajoutée omise,
une union erronée et l'absence du raccordDL65.

Commandes canoniques exécutées après stabilisation du code, toujours un
seul processus propre actif et alarme540s :

    python3 -B -m experiments.round75_review.check --certificate experiments/round75_construct/certificate_216_217.json --output experiments/round75_review/final_216_217
    python3 -B -m experiments.round75_review.check --certificate experiments/round75_construct/certificate_126_129.json --output experiments/round75_review/final_126_129
    python3 -B -m experiments.round75_review.exposure --index 126 --index 127 --index 128 --index 129 --index 216 --index 217 --output experiments/round75_review/final_auxiliary
    python3 -B -m experiments.round75_review.mutations --output experiments/round75_review/final_auxiliary

L'ordre effectif a été mutations,216/217,126..129,exposition ; aucune
exécution simultanée. Logs conservés : `mutations_final`,
`check_final_216_217`, `check_final_126_129`, `exposure_final`, avec fichiers
`.log` et `.stderr` séparés. Les quatre fichiers d'erreurs sont vides.

Les sorties finales donnent respectivement PASS13.557494s, PASS59.744107s,
PASS0.135999s et PASS21.817313s. Le lot contient228simplexes,
1059960positions,935023coefficients positifs et371faces nulles exclues.
L'exposition contrôle28domaines et196coûts :192stricts,4diagonaux nuls
raccordés aux unions116/117. Les36mutations sont toutes rejetées.

Les36empreintes de dépendances déclarées au total dans les quatre sorties
finales ont été relues et correspondent aux fichiers courants (avec
recouvrement entre listes). Les deux archives de coefficients finales
sont byteidentiques aux premiers calculs :

| Archive | Octets | SHA256 |
|---|---:|---|
|final_216_217/coefficients.json|5411448|e2e551cf2ba6a02ccb766f6d75362a4aa21e587211f6dd1844e85fbbed30f75b|
|final_126_129/coefficients.json|29922199|bf86dd5c3753e4ad724f25dcdb9912ec65ef485ab2f628b8d429a39da5a09c91|

Avis mathématique final favorable aux six étiquettes pour leurs deux
signes, sous le contrat précis et avec le raccordDL65 déclaré. La racine
et le constructeur ont reçu les conclusions ; la racine peut utiliser
ses expériences de raccord global. Aucun défaut, exception arithmétique
ou résultat numérique importé. Aucun calcul propre ne reste actif.

La racine a donné ensuite son autorisation explicite de gel, limitée aux
documents, manifeste et empreintes ; code et sorties scientifiques restent
inchangés. Le manifeste final est `manifest.json`. Après sa création et
vérification, aucune autre écriture dans ce sous-lot n'est autorisée sans
nouvelle instruction. Une tentative d'ajout documentaire par patch a été
refusée pour contexte de ligne introuvable, puis corrigée avant gel ;
aucun code ni résultat scientifique n'a changé lors de cette correction.
