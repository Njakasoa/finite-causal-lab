# Contre-revue indépendante EF56

Tour56, base `6258af2`. **Avis favorable** à la preuve analytique
`proofs/exposed_rank_five_circuit.md` et à son certificat fini exact.
La stationnarité énergétique globale et le degré d'une constante IG
restent explicitement hors de ce résultat.

## Reconstruction autonome

`strict_check.py` importe seulement la bibliothèque standard. Il ne lit
ni n'importe le contrôleur root. Les trois entrées sont les colonnes et
la direction du nouveau candidat, les vecteurs entiers x0,v, et le profil
CP rationnel ; les nombres flottants de découverte ne servent pas de preuve.

Les34orbites sont reconstruites directement. Les sept colonnes ont rang6,
chaque suppression d'une colonne reste de rang6 et la relation
d=(2,−1,1,−1,−1,−1,1) est exacte. Le mineur de colonnes vaut−2.
Le moment D=Σd_i c_i c_iᵀ annule les trois jauges indépendantes ; son
mineur principal(0,1,2,4,6)=−2 impose donc rang5 exactement.

La substitution x=x0+t v dans xᵀDx donne exactement
2(303t²−168t+5). Le polynôme quadratique est irréductible sur Q.
Les signes rationnels aux bornes15779/500000 et31559/1000000, avec
dérivée négative, isolent sa petite racine. L'arithmétique est réalisée
dans Q[t]/(303t²−168t+5), sous forme de paires rationnelles.

Le minorant λ est RECONSTRUIT par élimination linéaire exacte à partir
des six premières égalités, avec λ_BL1=λ_BH1=0. Le septième coût réduit
est nul exactement. Les27autres slacks sont des fonctions affines de t
dont les intervalles rationnels sont strictement positifs ; le minimum
des bornes est14041367/18937500. Les coefficients de λ et cette borne
concordent avec le certificat root après calcul indépendant.

## Marges CP et projection physique

Pour m9,T4,r5,q≡6mod40, le profil canonique a populations
(1,3,2,3;2,2,1,4). Les sept poids
(7/4,63/40,63/40,7/8,7/8,7/40,7/40) sont positifs et réalisent les huit
marges de couche2. La face de transport optimale à ce potentiel est
le segment β+s d, avec −7/40≤s≤7/40 ; toutes ses sept masses sont
positives pour −7/40<s<7/40. Les coûts primal et dual sont exactement
égaux à198821/6060+(43974/101)t.

Le contrôleur reconstruit aussi la projection dans W avec les populations
physiques K_i=2n_i. Les moyennes pondérées sont soustraites groupe par
groupe, puis la composante selon z=(-5,−5,4,4;−5,−5,4,4).
Sa norme pondérée au carré vaut720. Pour la constante retirée
s=c·(x−x_W), la transformation
λ_W=λ−2s x+(s²/4)1 conserve chacun des34slacks, ce qui est contrôlé
par égalité dans Q(t). Les deux jauges et le produit pondéré avec z sont
nuls ; le contraste AH0−AH1=13+3t assure x_W≠0.

Le relèvement uniforme UD et une complétion indépendante de couche3
conservent les marges physiques. Cela prouve un optimum du LP de variance
DE COUCHE2 À POTENTIEL FIXÉ, avec un circuit de rang5 dans sa face.

## Portée vérifiée

L'obstruction CR55 ne s'applique pas à ce nouveau support. L'exposition
stricte est au sens du MINORANT CS et porte exactement sur ces sept
orbites. Le mot «face» vise la face inférieure des points relevés par
le coût ; il ne classe pas les autres supports ni les optima énergétiques.

Les deux couches ne sont pas annoncées simultanément minimales au même
potentiel et l'équation L_B x=delta n'est pas établie pour ce témoin.
Une valeur quadratique du transport choisi ne donne pas le degré de
l'énergie globale. Aucun optimum IG nouveau, dépassement du degré6,
formalisation compilée ou priorité historique n'est affirmé.

Les sections1–6 d'EF56 ont été relues, y compris le sens dual, l'échec
de CR55, la projection et le raccord CP. La diminution rationnelle de
l'énergie du couplage CR55 particulier est contre-vérifiée séparément
par `check.py`. Aucune lacune mathématique non résolue identifiée dans
la portée annoncée.
