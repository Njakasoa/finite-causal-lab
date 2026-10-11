# Tour 41 — événement p01, ordre A>B

Base lue : `75a25e9`. Les travaux des tours ≤40 restent gelés.

La cible est le motif dur 1000/P10, `w=x>max(z,u)>0`,
`lambda=z/x`, `nu=u/x`, avec `nu<lambda` et support doux contenu
dans l'événement p01. Le complément 1110 sera traité seulement après
vérification du raccord. Les collisions actives sont distinctes.

Le catalogue gelé donne les colonnes de ligne `(1,0),(0,1),(1,1)`.
Les frontières où la masse de `(1,1)` ou de `(0,1)` est nulle sont
déjà contenues respectivement dans TP39 ou CL40. Cette observation
doit être vérifiée explicitement avant d'être utilisée pour la stricte
positivité. Les domaines fermés nécessaires seront définis avant tout
certificat ; leur relaxation réelle ne prouve aucune réalisation CP.

Pistes initiales : reconstruire les huit masses dures avec CL40.1,
chercher une partition continue motivée par ST et les signes des masses,
et examiner les faces nulles des certificats de gap déjà partiels.
Aucun essai de coefficients constant déjà échoué ne sera simplement
relancé. Toute tentative non concluante sera conservée.

Contraintes de calcul : Python standard/Fraction ; un calcul actif ;
alarme au plus 540 secondes par commande expérimentale.

## Commandes

- Lecture fraîche de `AGENTS.md`, `README.md`, `STATE.md`,
  `RESEARCH_QUESTION.md`, du modèle CL40 et des domaines gelés 39.
- `git status --short` : aucun changement préexistant hors du nouveau
  dossier parent `experiments/round41_claude/`.
- `python experiments/round41_central/inspect_model.py` : échec conservé,
  l'alias `python` est absent (`exit 127`). Toutes les commandes suivantes
  utilisent `python3`.
- `python3 experiments/round41_central/inspect_model.py` : terminé en
  29.39 s ; quatre modèles et huit masses reconstruits exactement ;
  aucun facteur global `lambda−1` pour le gap ou l'équation critique.
- `python3 experiments/round41_central/interval_attempt.py --poly gap --lower 2/3 --upper 1` :
  11.94 s ; 83 cartes strictes sur 112, 29 échecs de coefficients ;
  aucune conclusion générale tirée de ces échecs.
- `python3 experiments/round41_central/interval_attempt.py --poly order_gap --lower 1/3 --upper 1` :
  13.40 s ; 112 cartes strictes sur 112, sur toute la couverture ST.
- `python3 experiments/round41_central/build.py --all` : 13.07 s ;
  quatre certificats, 184800 coefficients, 167892 positifs et 16908 nuls.
- `python3 experiments/round41_central/check.py --all` : PASS en 12.59 s ;
  reconstruction complète indépendante depuis le modèle39, 68 mutations.
- `python3 experiments/round41_central/check_contract.py` : PASS ;
  12 identités de marges, six phases contenues, quatre frontières,
  deux compléments.
- Parent : `experiments/round41/domain_verification.json` PASS,
  112 simplexes, 358 faces, 733 chaînes, quatre mutations.
- Parent : `experiments/round41/order_gap_verification.json` PASS,
  conversion combinatoire directe des 184800 coefficients et faces nulles.

## Première décision structurelle

Les coefficients du gap40 qui échouent p01 se concentrent notamment à
la borne basse `lambda=1/2`. On teste donc une queue continue plus courte,
pas une grille de noyaux. Le gap d'ordre `NU−lambda NX` est également une
obstruction nécessaire plus précise que `NU−NX` dans cette branche.
Il sera essayé directement, sans multiplicateur constant ajouté.

## Résultat et raccord

Le gap d'ordre ferme toute la branche ciblée : K PSD implique D≥0,
et l'adjugée de la stationnarité donne sans division
`D(u−lambda x)=3(p+q)(NU−lambda NX)`. Le membre droit est strictement
positif sur les vrais profils et l'intervalle ST, le membre gauche≤0
lorsque u≤z. D=0 et toutes masses nulles autorisées sont donc couverts.
Le prix réel n'a pas besoin d'être p01 ; les phases voisines5/6/7 et
les autres sous-supports sont inclus. Le complément1110/p10 est exact.

Le parent a approuvé l'adjugée et les deux audits indépendants. Les
autres supports et la collision active complète restent ouverts ;
aucune rationalité globale ni nouveauté externe n'est affirmée.
