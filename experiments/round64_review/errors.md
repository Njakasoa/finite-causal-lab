# Échecs et garde-fous conservés

## Gradient196− réellement négatif sur la relaxation

Root a trouvé, et check.py a recalculé indépendamment, le point rationnel

    (α,ρ,p,q,a)=(37/294,544/735,37/294,167/735,1), s=−1,
    G=−5460230000452/3815004784775625.

Ce point satisfait toutes les inégalités projetées des masses et populations
du modèle. La borne a>8/13 ne le supprime pas. Par continuité, la négativité
ne peut pas être corrigée par le seul choix d'une base Bernstein plus fine
sur ce domaine fermé. Le point a=1 est une frontière du hard strict et les
inverses l=1/p,r=1/q ne sont pas entiers : aucun contre-exemple IG global
n'en est déduit. Il suffit néanmoins à réfuter la positivité de G sur toute
la relaxation considérée. Les contraintes de masse obtenues à partir de la
stationnarité complète peuvent encore exclure les zéros admissibles.

La recherche flottante root de quelques racines CP avec masses négatives
n'est pas importée comme preuve, ni comme exclusion uniforme de196−.

Le raccord65 ne contredit pas ce contre-exemple continu : ici a0=α/p=1,
mais r−b0=(1−ρ)/q=191/167 n'est pas entier. La partition entière65 retire
ce profil et ajoute l'inégalité de stationnarité Nθ≥0 ; elle ne prétend pas
rendre G positif sur toute la relaxation64.

## Sur-supports et égalités non transférables

Une équation de circuit est utilisée uniquement si toutes ses colonnes sont
tendues pour un même dual. Une masse nulle ne signifie pas automatiquement
une colonne non tendue ; inversement, un circuit du sur-support SC51 n'est
pas une équation valide d'un sous-support arbitraire. Les comptages216/58/10
ne sont ni des nombres de profils réalisables ni une classification d'optima.

Le champ contexts_after_t1_second_pair_filter de inventory.json ne filtre
que les contextes t=1 imposant une seconde paire dure. Il ne prétend pas
certifier toute la réalisabilité de l'ordre faible SC51.

## Incidents de lecture sans effet scientifique

Deux chemins supposés lors de recherches locales étaient absents :
experiments/round62_pure_cube/moments.py et
experiments/round51_circuits/notes.md. Les commandes ont échoué sans écriture.
Le module réellement utilisé est universal_polynomial.py ; le raccord CK51
provient du certificat JSON, de build.py et de sa preuve historique.
