# AR52 — réalisation arithmétique d'un profil canonique T3

Preuve analytique élémentaire, contrôles exacts séparés. Aucune nouveauté
historique revendiquée. La question porte sur la réalisation CP/PB des
populations, pas sur l'optimalité énergétique d'un couplage proposé.

Conserver le contratIG/CP : un encodeur/transducteur commun, action avant
observation, m états persistants, label initial seulement, horloge externe,
aucune graine persistante gratuite. FixerT=3,k=1,l=m−r,c=2l−r>0,h=2r−l>0.
Le profil A2/S1 a populations

    A=(l−a,a,r−b,b), S=(l−a+s,a−s,r−b−s,b+s), s=±1,

toutes positives. Ses fréquences requises sont

    fL=(3a−s)/(3l), fH=(3b+s)/(3r).

Dans IG/CP, avecQ désignant le quotient entier de n=mQ+r, poser
A0(Q)=cQ−r. Les fréquences sont précisément les parties fractionnaires
{2A0/(3l)} et {A0/(3r)}. Les nombres3a−s et3b+s sont strictement compris
entre0 et leurs modules respectifs, par positivité des populations.

## Critère exact

Le profil est réalisé par une classe de quotientsQ si et seulement si

    2cQ ≡ 2r+3a−s  (mod3l),
     cQ ≡  r+3b+s  (mod3r).                    (AR52.1)

La nécessité est la définition des parties fractionnaires. Réciproquement,
ces deux congruences donnent exactement les deux fréquences. Elles imposent
l fL+r fH=a+b entier et3r fH=3b+s. Si s=+1, les nombres de marques hautes
par mode sont b,b,b+1 ; si s=−1, ils sont b,b,b−1. Le profil canoniquePB
est donc A2/S1 avec les populations prescrites. L'ordre des deux groupes
dans une implémentation peut être inversé lorsque s=−1.

Résoudre une congruence dQ≡e(modN) : g=gcd(d,N) doit diviser e. Si oui,
elle équivaut àQ≡(e/g)(d/g)^{-1}(modN/g). Le module1 est permis.
Obtenir ainsiQ≡q1(modM1),Q≡q2(modM2). Le système est soluble exactement
lorsque gcd(M1,M2) diviseq2−q1 ; c'est le théorème chinois généralisé.
Une classe unique moduloP=lcm(M1,M2) en résulte. Elle contient des
quotients positifs arbitrairement grands : les petites valeurs deQ ne sont
pas utilisées pour affirmer la limiteIG.

On peut aussi écrireA0=3b+s+3rn. La première congruence implique

    2rn ≡ a−2b−s (modl).

En particulier gcd(2r,l) doit divisera−2b−s. C'est seulement un filtre
nécessaire : la congruenceA0=cQ−r doit encore être imposée. L'algorithme
utilise les deux congruences complètes(AR52.1), pas ce filtre seul.

## Diagnostic écarté et contrôle

Le profil(l,r,a,b,s)=(4,7,2,1,+1) exige2A0≡5(mod12), impossible par
parité. Il est donc exclu de TOUTE classeCP, même si une stationnarité et
un dual numériques paraissent compatibles avec ces populations abstraites.
Aucune irrationalité IG ne peut être conclue à partir de ce candidat.

À l'inverse(5,8,3,1,+1), diagnostic rejeté pour un autre motif au round51,
donneQ≡6(mod60). Le contrôle retrouve cette réalisation exacte.

Le contrôleur indépendant énumère toutes les périodes pour1376profils
positifs,l,r de3à9, soit79392résidus :542profils réalisés,834nonréalisés.
Ce contrôle fini vérifie l'implémentation ; la preuve universelle est le
raisonnement de congruences ci-dessus. Aucune impossibilité énergétique
ne découle du filtre pour les profils effectivement réalisables.
