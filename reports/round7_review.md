# Revue : optimum entier à trois états, toutes les préparations

10 octobre 2026. Sixième jalon local, septième boucle de recherche.
L'objectif de percée majeure reste actif. Cette boucle apporte une
classification analytique complète dans une dimension supplémentaire ;
sa priorité scientifique et une portée générale restent non établies.

## Résultat principal et contrat

À deux émissions, un encodeur commun E(s|i) transmet une préparation i
dans trois états. Les noyaux joints, dépendants du temps, sont ensuite
communs à toutes les préparations. Aucune graine extérieure ne persiste.
L'erreur TV minimax, y compris toutes les politiques modulaires adaptatives,
vaut `1−M(n,3)^(-2)`, où M(n,3) minimise la norme opérateur des matrices
entières non négatives 3×3 de somme n. Cette réduction était déjà prouvée.

La nouvelle preuve détermine **M(n,3) pour tout n positif**. Écrire n=3q+r.
Les cas n<=3 ont M=1 ; r=0 donne M=q. Pour r=1,q impair,
`M=(q−1+sqrt(9q²+14q+9))/4`. Pour r=2,q pair positif,
`M=(q+2+sqrt(9q²+4q+4))/4`.

Les deux autres familles sont cubiques. Avec q=2h,r=1, M est la plus
grande racine de `z³−z²−(3h²+2)z−(2h³−h²−4h−1)`. Avec q=2h+1,r=2,
M est la plus grande racine de `z³−z²−(3h²+4h+2)z−(2h³+3h²−1)`.
La preuve générale traite h>=1 ; n=5 est le petit cas déjà couvert par
le chemin, M=2cos(pi/7), compatible avec la seconde formule à h=0.

Le point déterminant est l'obstacle d'intégralité. Une borne par les
carrés des sommes de lignes et colonnes exclut d'abord toutes les marges
non équilibrées. Le quotient réel à deux classes traite deux parités.
Dans les deux autres, une case singleton non nulle coûte strictement
trop. Pour les matrices restantes, la symétrisation s'écrit
`C+(x+y)D/2+dL`, avec x,y,d entiers non négatifs. Le vecteur de Perron
de C donne des formes quadratiques strictement positives sur D et L.
Le principe de Rayleigh impose x=y=d=0. Ces deux familles ont donc une
unique orbite de minimiseurs sous permutations des lignes et colonnes.

La preuve est dans `proofs/integer_matrix_extrema.md`. Elle s'applique
aussi aux matrices non symétriques et à celles ayant des blocs vides ;
ces classes ne sont pas éliminées par une hypothèse de recherche.

## Deux restrictions réfutées et une famille à dimension variable

À n=7,m=3, M² est la plus grande racine de `z³−11z²+33z−16`, environ
5,71871. Imposer des coefficients 0/1 donne au mieux `3+2sqrt(2)`, environ
5,82843. Les intersections multiples des deux partitions sont donc utiles.
La restriction différente `A=qP+R`, P permutation et somme R=r, est aussi
réfutée par un témoin explicite. Aucun de ces résultats ne réfute une
conjecture générale sur l'équilibre des marges.

Pour tout m>=3 et n=m²−1,
`M=(m−1+sqrt(m²+2m−3))/2`. Tous les minimiseurs sont, à permutations près,
`[[0,1ᵀ],[1,C]]`, où C est entière non négative de taille m−1 et a toutes
ses marges égales à m−1. La preuve `near_square_integer_extrema.md`
adapte explicitement une preuve publiée pour les graphes simples ; elle
vérifie l'extension aux multiplicités et tous les cas d'égalité.

## Antériorité et relectures

L'audit `literature/round7.md` a lu les passages précisément identifiés de
Cioabă–Gupta–Marques2024, Gupta2025, Kostić et al.2024 et Cheng–Weng2025.
Les quotients spectraux, leurs versions sans connexité et les comparaisons
par vecteurs propres sont des outils connus. Le cas simple n=m²−1 a un
antécédent direct, dont notre preuve est une adaptation.

La recherche ciblée n'a pas trouvé d'énoncé couvrant M(n,3) à toutes les
sommes entières. Elle est bornée ; Schwarz1964 n'a pas été obtenu en texte
intégral. Cette absence de couverture trouvée ne constitue aucune preuve
de nouveauté. Aucun article n'a été soumis et aucune expertise externe
n'a été sollicitée.

Les deux familles cubiques ont été recalculées et relues par le rédacteur,
root et l'agent de vérification ; voir `experiments/round7/REVIEW.md`.
La famille n=m²−1 a été relue par root et un autre agent, y compris
l'égalité de Rayleigh sans hypothèse de connexité. Ces relectures restent
internes. Il n'existe pas de formalisation compilée de ces théorèmes.

## Certificats exacts et validation

`python3 -B reproduce.py` : **PASS, 113 tests en 8,602 s**, temps total
**16,758 s**, journal `reports/round7_validation.log`.

Les six valeurs n=7,…,12 sont certifiées sur **288 925 matrices**, auxquelles
s'ajoutent les **36 matrices binaires** de somme 7. Les 19 types minimaux
et leurs multiplicités sont vérifiés. Le générateur énumère récursivement ;
le vérificateur indépendant utilise les séparateurs étoiles-et-barres.
Il recalcule les sept mineurs principaux de chaque matrice rationnelle
seuil moins Gram. L'absence de matrices omises ne repose sur aucun filtre
numérique ou hypothèse de marges équilibrées. Les polynômes et encadrements
de racines utilisent une arithmétique entière ou rationnelle exacte.

Trois simulateurs rationnels donnent **23 lois conditionnelles complètes**.
Leurs succès minimaux valent `1000000000/5718709703` pour n7 et
`732050807/5464101614` pour les deux formes n8. Ces approximants ne sont
pas présentés comme une atteinte rationnelle des optima irrationnels.
Le contrôle des politiques adaptatives reste assuré par le théorème de
transfert déjà vérifié dans la boucle précédente.

Les découvertes n13/n14 restent distinctes des certificats finis. Leurs
valeurs sont maintenant couvertes par le théorème analytique général ;
la liste numérique des types n14 n'a pas de certificat exhaustif dédié.

La reproduction régénère les archives temporaires et compare leurs octets.
Les dépendances sont hachées ; les vérificateurs ne chargent ni les
générateurs ni src. Douze nouveaux tests ciblent la couverture, les types
omis, les faux polynômes et les ressources opérationnelles. Un audit
séparé consigne le rejet de treize altérations.

Empreintes SHA256 :

- `certificate.json` : e192b6ad441c036a303c0a827f25a92a81461ffd61e1dd123dbb92cb4df089d8
- `operational_certificate.json` : 03ab54f5f1d88609e6c07daf2cb234ec01332ea8ebbcceb5d52e7bb18a634488

Le noyau src et les anciens certificats sont conservés. Seule la provenance
du lanceur racine est actualisée dans l'ancien manifeste d'entropie.
La frontière suivante porte sur m>=4 hors familles résolues, et sur T>=3
avec davantage de labels. Un nombre croissant d'exemples ne remplace pas
une compréhension de cette frontière.
