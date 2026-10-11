# Tour40 central — piste choisie et périmètre

Base39 a5f0afc, archives≤39 préservées. Propriété : ce dossier et
proofs/central_line_events.md seulement. Python standard/Fraction,
un calcul actif à la fois, alarme≤570secondes par expérience.

Première piste : reconstruire les masses dures θ,η sur les événements
p10/p01 et identifier les contraintes de positivité absentes des anciens
certificats. Le blocage Bernstein39 n'est pas un contre-exemple au signe :
un coefficient critique négatif a ses quatre correcteurs constants nuls.
Le nouvel objectif est une contrainte ou une partition motivée par les
masses reconstruites, sans relancer cet ansatz à l'identique.

Aucune nouvelle exclusion, irrationalité globale, rationalité générale,
priorité historique ou formalisation compilée n'est encore établie.

Première partition motivée : STu et COx imposent, dans l'ordre ν<λ,
λ>(l+r)/(4l+r)>1/3. Le premier calcul remplace donc [0,1] par [1/3,1]
avant toute nouvelle tentative ; les masses reconstruites restent la
piste suivante si cette relaxation est encore trop large.

Commandes exécutées :

* `python experiments/round40_central/lambda_cut_attempt.py --s -1 --triangle low --ordering 'A>B' --event p10 --simplex 0` : échec d'environnement, `python` absent (127).
* Même commande avec `python3` : échec du certificat Bernstein, conservé
  dans `lambda_cut_s-1_low_p10_0.json`, 17.91secondes. Des coefficients
  fixes négatifs subsistent aux indices λ7/8. Aucune conclusion de signe.

Simplification symbolique des masses (à contrevérifier) : dans la
normalisation inverse, `tau=3(p+q)(2q−p)` et `R=Mhat Vn−bhat D`, les
variations dures satisfont `qtheta[y]=−tau NX`, `qtheta[w]=tau NX`,
`qeta[y]=0`, `qeta[w]=tau NX`. Ainsi `theta=R[y]/(tau NX)` et
`eta=−(R[y]+R[w])/(tau NX)`. Le dénominateur commun est linéaire,
strictement positif si `NX>0`, `c>0`, contrairement à son écriture
générique comme un carré au tour39.

Commandes suivantes et traces conservées :

* `python3 experiments/round40_central/check_model.py` : PASS7identités
  et9reconstructions, première écriture carrée, 96.20secondes.
* `python3 experiments/round40_central/mass_obstruction_attempt.py --s -1 --triangle low --ordering 'A>B' --event p10 --simplex 0 --lower 1/3 --orientation 1` : LP_NO_WITNESS, 11.82secondes.
* Même commande avec `--orientation -1` : LP_NO_WITNESS, 11.97secondes.
* `python3 experiments/round40_central/gap_tail_attempt.py --all --lower 1/2 --upper 1` : calcul continu des16domaines, 39.67secondes ; plusieurs certificats de gap non négatif, stricte positivité alors testée trop fortement aux sommets.
* `python3 experiments/round40_central/check_model.py --all` : PASS112identités et144reconstructions, 80.91secondes.
* `python3 experiments/round40_central/lambda_cut_attempt.py --s -1 --triangle low --ordering 'A>B' --event p10 --lower 1/3 --upper 1/2 --orientation 1` :10cartesPASS, κ0, 80.62secondes (degré de bande8 conservé de l'essai ancien).
* `python3 experiments/round40_central/gap_tail_attempt.py --p10-gt --lower 1/2 --upper 1` :36cartes strictement positives par analyse exhaustive des faces nulles, 8.78secondes.
* Constructions dédiées `build.py --s ±1 --triangle low/high` : voir
  `review.md`, certificats degrécritique6 sans ancien correcteur S.
* Contrôles indépendants `check.py --s ±1 --triangle low/high` : voir
  `verification_s*.json` et `review.md`.

Les expériences ne sont pas des scans de noyaux. Elles construisent des
identités exactes et des certificats continus sur les domaines annoncés.
