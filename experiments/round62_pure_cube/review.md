# Revue62 — verdict et portées

**Avis favorable** à l'obstruction uniforme79 de card79_obstruction.md,
au contrôle fini root et à l'élimination analytique douce. Les cartes78,
218,219 et la couverture H0∪H1 restent ouvertes. La borne générale32
n'est pas modifiée ; aucune grille ou découverte flottante ne sert de
preuve uniforme, et aucune nouveauté historique n'est annoncée.

La preuve79 conserve toutes les masses nulles. La somme du slack dur
et de trois fois le slack de phase vaut2sq−α. Elle exclut s−1. Pour s+1,
l'intégralité et les huit populations positives donnent a0≥2,d=r−b0≥2,
ar≥l(d−1),4ar≤l(3d−1),ar≤2l. Les trois familles retenues sont exhaustives,
y compris d=3. Aucune réalisation CP supplémentaire n'est nécessaire.

Les moments Ahat,Bhat sont reconstruits par comptes catégoriels et RREF
dans check.py, sans import de programme root ou historique. Huit identités
symboliques couvrent les quatre cartes et les deux signes ; les16variations
de masses θ/φ s'annulent identiquement sur leur surface. Les produits de
Mv=b5 avec V etVξ imposent Ga=0 sans inversion, même singulier.

Les256coefficients Bernstein79 sont non négatifs,248strictement positifs.
Pour chaque indice de profil, l'ancre ξ0η0 est strictement positive ; elle
donne une minoration m(1−ξ)(1−η)³>0 sur les contrastes stricts. L'échelle
size⁴ est positive. Les frontières de profil ne sont donc pas perdues.
Le reconstructeur root round62_uniform/check.py retrouve indépendamment
le polynôme par interpolation exacte avec bornes de degré prouvées AVANT
interpolation. Ses864évaluations déterminent une identité polynomiale ;
elles ne constituent pas une grille empirique de signes. Les deux calculs
concordent coefficient par coefficient.

Le contrôle fini root check_finite.py est favorable sur son périmètre de
120profils CP et480cartes. Les450rejets de marges sont retrouvés par une
résolution catégorielle indépendante ; les30cartes restantes ont D>0 sur
(0,1), puis sont exclues par35intervalles ouverts et5points rationnels.
Le rejeu indépendant reconstruit les polynômes depuis Ahat/Bhat et vérifie
les signes sur les intervalles archivés. Aucune racine flottante n'est
utilisée, aucun cas singulier du lot n'est perdu, et aucune extrapolation
aux paramètres entiers non archivés n'est faite pour78,218,219.

L'élimination douce root est exacte : chaque φ est borné inférieurement
par les pentes positives, supérieurement par les négatives, avec les
contraintes constantes à part. La comparaison de chaque borne inférieure
à chaque supérieure donne les28facettes affines, y compris les bornes de
population, conservées dans soft_facets.json. Le premier domaine78 était incomplet ;
l'erreur reste archivée et la comparaison corrigée concorde sur480cartes.
L'argument analytique d'élimination, et non cette concordance finie,
justifie les facettes pour tous paramètres.

La stationnarité du modèle projeté est nécessaire au problème global
IG/PB. Son impossibilité exclut donc79 sans avoir à prouver suffisance de
la projection. Le théorème porte sur un support et des égalités explicites,
pas sur tous les optima T3 ni sur tous les potentiels exposants. Les erreurs,
contre-exemples et étapes non concluantes sont conservés dans errors.md.
