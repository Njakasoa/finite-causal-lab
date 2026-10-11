# Sous-gradient PB : restauration exacte des jauges physiques

Statut : algèbre contrôlée exactement sur60 contextes signés. Aucune nouvelle
exclusion ne dépend de cette note. La consultation Claude correspondante
reste en attente d’autorisation spécifique ; aucun avis n’est présumé reçu.

Les cinq coordonnées CT29 servent aux différences de coûts entre transports.
Pour calculer le sous-gradient énergétique CO31, il faut les potentiels
physiques centrés. Écrire S0=p+q, L0=3qS0,

    Ad=qα+pη+pρa, Sd=qαS b+pρS t,
    T0=S0(2η+2ρa+ρS t)−2Ad−Sd.

Les potentiels physiques normalisés multipliés par L0 sont

    HA=(−3qAd+pT0, L0−3qAd+pT0,
        L0η−3qAd−qT0, L0(η+a)−3qAd−qT0),
    HS=(−3qSd+pT0, L0b−3qSd+pT0,
        −3qSd−qT0, L0t−3qSd−qT0).

Le programme vérifie les deux moyennes nulles par mode, l’orthogonalité au
contraste commun de types, les quatorze égalités duales après décalage et
l’invariance de la partie linéaire du sous-gradient. Il vérifie ensuite la
correction polynomiale de la partie quadratique proposée dans le prompt.
Les identités ont été développées exactement, sans grille ni solveur flottant.

Pour dA=Ad/S0, dS=Sd/S0, m0=l+r et
τ=(2η+2ρa+ρS t−2dA−dS)/(3l), cette correction est

    Rphys−Rraw = 2(dA−dS)(1−a−2t+2b)
        +(4τm0²/3)[−(1−b)/l+(t−a)/r].

Le témoin rationnel48−, (l,r,a0,b0,s)=(4,3,1,2,−1), a=7/8,b=15/16,
X=2/5, donne Rphys−Rraw=−23893/258048. Ce témoin n’est ni stationnaire
ni un optimum ; il montre seulement que le recentrage n’est pas une
opération négligeable dans cette formule de sous-gradient.

Le premier script a échoué avant tout calcul par erreur de chemin d’import.
La version et l’échec sont conservés ; le contrôleur final importe seulement
la représentation rationnelle Poly62. La version initiale du prompt, qui
ignorait ce recentrage, n’a jamais été transmise.

L’inégalité historique PB s(D_S−D_A)≥0 contient les duals. Son application
aux cartes restantes demande encore une contrelecture et une exploitation
de signes ; le présent contrôle ne prouve pas l’alignement H0∪H1.
