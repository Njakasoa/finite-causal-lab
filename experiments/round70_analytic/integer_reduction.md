# Réduction entière des marges114− lorsque a0=1

Statut : preuve analytique élémentaire ; contrôle exact autonome séparé.
Contre-revue root favorable. Aucun énoncé énergétique n'est établi ici.

## Contrat

Conserver IG/CP/PB, T=3, action avant observation, un encodeur/transducteur
commun, label initial seulement, m états persistants, horloge externe et
aucune graine persistante gratuite. Fixer m,r et la classe de quotients
avant la limite. Le couplage limite n'est pas un noyau optimal à taille finie.

On fixe hard1000 strict, huit populations entières positives, la carte114,
hard10 et t>1. Les sept colonnes douces sont tendues lorsqu'on raccorde
ce support à une face énergétique ; la présente réduction n'utilise que
leurs marges. Elle admet masses nulles et matrices singulières. Elle ne
s'applique pas par inclusion à un autre sous-support exposant.

Écrire A=a0, B=b0, α=A/l, ρ=B/r, p=1/l, q=1/r et s=−1.
Les populations sont

    (l−A,A,r−B,B ; l−A−1,A+1,r−B+1,B−1).

Dans la branche A=1, poser k=r−B. Les conditions de populations et la
centralité donnent exactement

    l≥3, k≥1, r≥k+2, l/2<r<2l,
    α=p, ρ=1−kq, αS=2p, ρS=1−(k+1)q.

## Intervalles complets des deux masses

Normaliser θ comme la masse du cube dur011 et φ comme la masse de la
ligne douce20. Dans l'ordre cubes100,010,001,011 puis lignes10,20,01,
les sept masses dures sont

    2kq−4p+θ, 2−2kq−θ, 4p−θ, θ,
    (4k+2)q−8p+θ, 8p−(3k+1)q−θ, 1−(k+1)q.

Les trois cubes doux100,101,110 ont masses

    2(k+1)q−2p, 2−2(k+1)q, 2p.

Les quatre lignes douces01,10,11,20 ont masses

    −1+4kq+φ, 1−2p−φ, 1+2p−4kq−φ, φ.

Les populations et la centralité rendent les trois cubes doux strictement
positifs. Les quatorze masses sont non négatives pour au moins un couple
(θ,φ) si et seulement si les deux intervalles fermés suivants sont non vides :

    max(0,4p−2kq,8p−(4k+2)q)
      ≤ θ ≤ min(2−2kq,4p,8p−(3k+1)q),
    max(0,1−4kq)
      ≤ φ ≤ min(1−2p,1+2p−4kq).

Sous les conditions ci-dessus, ces intervalles sont non vides exactement
lorsque

    8r ≥ (3k+1)l,                         (I70.1)
    2r ≤ (2k+1)l,                        (I70.2)
    (l+2)r ≥ 4kl.                        (I70.3)

Pour θ, comparer chaque borne basse à chaque borne haute. Les comparaisons
non automatiques sont (I70.1), (I70.2), 4r≥(k+1)l et
4r−(k+1)l≤lr. La troisième découle de (I70.1), car k≥1.
La quatrième équivaut à8p−(2k+2)q≤2 ; elle découle de
q≥p/2, k≥1 et p≤1/3, puisque8p−(2k+2)q≤6p≤2.
Ce dernier raisonnement vaut aussi sur la relaxation continue fermée.
Pour φ, seule (I70.3) demeure : l'autre comparaison éventuelle
r≤2kl découle de r<2l et k≥1. Toutes les autres comparaisons sont
des conséquences directes des populations ou de k≥1.

## Disjonction finie sans balayage

En combinant (I70.1) avec r<2l, on obtient 3k+1<16. Donc

    k∈{1,2,3,4}.                         (I70.4)

La seconde inégalité impose r≤3l/2 seulement pour k=1. Pour k≥2,
elle est redondante avec r<2l ; elle ne donne pas r≤3l/2.
La troisième impose aussi l>2k−2. En particulier l≥5 pour k=3
et l≥7 pour k=4.

Un domaine fermé de profils utilisable pour un certificat polynomial,
en gardant ensuite les strictes populations physiques, est

    α=p, ρ=1−kq, 0≤p≤1/3, 0≤q≤1/(k+2),
    2q−p≥0, 2p−q≥0,
    8p−(3k+1)q≥0, (2k+1)q−2p≥0,
    1+2p−4kq≥0.                         (I70.5)

Pour couvrir tous les profils114−, la disjonction entière est donc
A≥2, ou A=1 avec l'un de ces quatre k. On peut conserver toutes les
inégalités de populations et les marges historiques dans chaque domaine ;
(I70.5) est déjà la projection marginale complète dans la branche A=1.
Les frontières p=q=0 appartiennent à la fermeture, jamais à un profil
physique. Aucun argument ne supprime les frontières θ=0 ou φ=0.

## Filtres CP nécessaires, non utilisés pour la disjonction

Le critère AR52 complet est

    2cQ ≡ 2r+3A−s (mod3l),
     cQ ≡  r+3B+s (mod3r), c=2l−r.

Poser g=gcd(l,r). Pour A=1,s=−1, il impose

    g | 4, g | 3k+1,
    gcd(l/gcd(2,l),r) | k+1.

Si r est pair, la seconde congruence impose k impair. Ainsi k=2 ou4
exige r impair et g=1. Ces conditions sont seulement nécessaires ;
ne jamais remplacer AR52 complet par ces filtres.

Pour le dernier filtre, poser A0=cQ−r. La première congruence donne
A0=2+3(l/gcd(2,l))j. La seconde donne alors
(l/gcd(2,l))j≡−(k+1) (modr), d'où la divisibilité annoncée.

Les quatre k ne sont pas exclus par CP et marges : les profils
(l,r,A,B,s;Q) suivants les réalisent, avec quatorze masses positives :

| k | Profil et quotient |
|---|---|
| 1 | (5,6,1,5,−1;32) |
| 2 | (3,5,1,3,−1;43) |
| 3 | (7,10,1,7,−1;45) |
| 4 | (7,13,1,9,−1;78) |

Le contrôleur prend les milieux des deux intervalles et vérifie les
marges, les quatorze signes stricts et les deux congruences. Ces témoins
n'affirment ni exposition complète, ni CO, ni stationnarité, ni optimum.
