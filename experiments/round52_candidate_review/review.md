# Revue indépendante D6 — favorable

Revue analytique et reconstruction exacte indépendantes, 11 octobre2026,
base7b82d19. Le résultat concerne la constante limite IG pour
(m,T,r)=(16,3,10), q≡7mod45. Il réfute la rationalité universelle dans
cette famille et atteint la borne FD de degré6. La priorité historique,
une importance externe majeure et une formalisation compilée ne sont pas
établies. Aucun noyau optimal à q fini n'est construit.

## Contrat opérationnel et profil global

Le contrat demeure celui d'IG/CP/PB : un encodeur et un transducteur communs
à toutes les préparations et politiques adaptatives ; action avant
observation, label initial seulement,16états persistants, horloge externe,
aucune graine persistante extérieure. Fixer m,T,r et la classe de q avant
q→∞. Le tenseur limite B conserve séparément les marges des deux couches.

Les fractions sont fL=4/9 et fH=2/15. J=TrfH=4=3·1+1 et K=lfL+rfH=4.
Le profil PB comprend donc deux modes A avec1haut marqué et3bas marqués,
et un mode S avec2hauts marqués et2bas marqués :
A=(3,3,9,1), S=(4,2,8,2). Toutes les catégories existent. Le théorème PB
compare ce profil à TOUS les profils CP admissibles ; il n'impose aucune
rationalité au couplage, ni aucune égalité entre les contrastes.

## Reconstruction énergétique sans importer le modèle root

`independent.py` construit les huit potentiels physiques à partir de
quatre amplitudes(x,z,u,w), sous y=0. À chaque catégorie on retranche la
moyenne brute de son mode, puis on ajoute

    beta(H−5/8), beta=x/3−z/15+u/9−w/15.

Le contrôleur vérifie les trois centrages modaux et l'orthogonalité au
contraste commun de type. Depuis la forme physique
3Σ_i N_i p_i²−Σ_e B_e(sum_e p)², il reconstruit directement le faisceau4×4.
Il ne réutilise ni les deux corrections de Schur du modèle root, ni les
numérateurs publiés. La liberté douce tau s'annule exactement après y=0.
Les déterminant, numérateurs Cramer et second membre coïncident avec root.
Le numérateur primitif de zu−xw est le même sextique f de D6.

La racine désignée est isolée par Sturm ; le contrôleur réduit ensuite f
modulo53 et vérifie le critère de Rabin pour le degré6. Le déterminant et
les14masses sont strictement positifs par arithmétique d'intervalles
rationnels. Aucun solveur flottant n'est une prémisse.

## Transport et PSD sur les labels

Le programme résout un dual du CARRÉ COMPLET des sommes des potentiels
physiques, indépendamment des formules réduites de D6§5. Les sept
colonnes actives par couche donnent un système de rang6 ; les sept écarts
restants sont strictement positifs. La relecture manuelle confirme aussi
les prix hard : cube−zu+zu(I+J+K), ligneL0−zu+zu n, ligneL1zu n.
Sous zu=xw, les sept écarts imprimés dans D6 sont exacts.

Le levage uniforme répartit chaque masse entre tous les triples étiquetés
de l'orbite, une seule fois. Si les deux catégories A sont distinctes, le
nombre de triples est2n_Ai n_Aj n_Sk ; sinon n_Ai² n_Sk. Le programme
énumère les2880triples autorisés et les48sommets :2136triples ont une
masse positive. Les96marges et les48équations L_Bp=delta sont exactes.
Un arbre de47arêtes relie les48sommets.

Chaque terme B_e[3diag(1_e)−1_e1_eᵀ] est positif semi-défini, car sa forme
est B_e fois la somme des trois différences au carré. La connexion rend
le noyau global constant, donc la restriction à U définie positive.
Il n'est pas nécessaire de supposer la PSD du quotient calculé.

Les duals valent cellule par cellule sur tous les labels. Pour chaque B'
admissible, pᵀL_B'p≤pᵀL_Bp=delta·p. Ainsi

    E_B'(delta)≥2delta·p−pᵀL_B'p≥delta·p=E_B(delta).

C'est un optimum du problème complet, y compris contre les couplages
non invariants. PB donne ensuite l'optimum parmi tous les profils CP.

## Énergie, degré et réalisation entière

Le contrôleur vérifie sans constante résiduelle

    delta·p=b·(x,z,u,w)=pᵀL_Bp=N(theta)/D(theta).

Les charges annulent les jauges et le contraste de type retirés. Les six
puissances1,E,…,E⁵ ont rang6 sur Q ; E génère donc le corps de theta.
Le polynôme minimal publié est aussi annulé exactement. La représentation
du corps de E est identique à celle du vérificateur root.
E≈3,008137596435652 ; C=2025E/524288≈0,011618573442043676.
Le facteur cIG=45/128 est vérifié séparément ; il est distinct de la
masse2 de la couche inférieure.

Pour q=97, les degrés bas inférieurs valent20ou21, les hauts6ou7.
Chaque mode A a123incidences basses et61hautes en couche1 ; S a122et62.
En couche2 les degrés complémentaires valent76/77 et91/92. La construction
par slots fournit184triples de couche1 et1378de couche2, avec chaque
degré vérifié. Un incrément de45 donne90et630triples, ajoutant10degrés
inférieurs à chaque bas et3à chaque haut. Il réalise donc le même profil
pour tous les q=97+45j, j≥0, sans prétendre approcher B* par cette graine.

La période suffisante IG est2700. Les60classes modulo2700 comprises dans
7mod45 ont toutes les mêmes fractions et le même profil PB, donc la même
limite. Le passage à leur union finie est justifié. FD s'applique bien :
T3,k1,h14>0, rfH=4/3 non entier.

Enfin tout couplage global optimal rationnel, même singulier, donnerait
pour son profil CP rationnel une solution rationnelle de L_Bp=delta dans U,
donc une énergie rationnelle. Il n'en existe aucun pour cette classe.
Cette conclusion concerne le problème limite, jamais un optimum à q fini.

## Changements rédactionnels et limites de la revue

Deux raccords ont été ajoutés directement à `proofs/degree_six_integer_gap.md`
à la demande root : période2700 vers45, puis corollaire excluant les
couplages optimaux rationnels. Aucun calcul ou paramètre root n'a été modifié.
La relecture du texte final est favorable.

Six mutations scientifiques ciblées sont rejetées : fréquence, masse,
normalisation du levage, charge, classe CP et polynôme de l'énergie.
L'incident de variable locale est conservé dans `errors.md`.

La présente revue confirme la mathématique locale et le raccord aux
preuves IG/CP/PB/FD du dépôt. Elle ne remplace pas l'audit primaire de
nouveauté ; les lectures externes et leurs limites sont consignées
séparément par root dans `literature/round52.md`.
