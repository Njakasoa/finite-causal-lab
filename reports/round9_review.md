# Revue de la neuvième boucle — stabilité entière globale

10 octobre 2026. Cette boucle ajoute une preuve analytique générale au
jalon reproductible précédent. Elle ne change aucun programme ni certificat.

## Théorème obtenu

Pour le minimum M(n,m) des normes de matrices entières non négatives m×m
de somme n=mq+r, avec m>=2 et 0<r<m, poser

`Q(m)=64m(4m)^(2m)`.

Si q>=Q(m), **tous les minimiseurs ont leurs marges équilibrées**, et leur
bloc correspondant aux deux groupes de plus faible masse est nul. Le seuil
est explicite et très grossier ; il n'est pas présenté comme nécessaire.

À m,r fixés, poser g=min(r,m−r), l=max(r,m−r) et D=q+d, avec d=1 si
r<m−r, d=0 sinon. La borne spectrale relâchée lambda est connue. Le résultat
donne la dichotomie suivante :

- l divise gD : M=lambda exactement, cas d'égalité connu ;
- chaque autre classe modulo l/gcd(g,l) : M−lambda=Theta(q^(-3)).

La perte relative de succès est donc Theta(q^(-4)), et son écart absolu
Theta(q^(-6)), dans chaque classe obstructive. La preuve donne des constantes
inférieures explicites, sans prétendre qu'elles sont optimales ni que
q³(M−lambda) converge dans chaque classe. La construction explicite C
satisfait également, pour q>=Q(m) dans les classes obstructives,
`1<=(||C||−lambda)/(M−lambda)<=(2q+2)/(q−2m)`, donc un facteur
asymptotique au plus deux pour l’écart entier lui-même.

Le contrat reste celui de la source à symbole répété pendant deux tours,
avec un encodeur commun, m états persistants, mêmes noyaux pour toutes les
préparations et politiques modulaires, et sans graine extérieure offerte.
Le résultat ne concerne pas ici des processus physiques arbitraires.

## Point de preuve décisif

La construction de la huitième boucle donne déjà M−lambda=O(q^(-3)), sans
hypothèse sur les marges des concurrents. Elle borne les offsets des degrés,
donc le nombre d'étapes et les dénominateurs des lissages bistochastiques.

Un vecteur à deux niveaux distingue ensuite trois causes de perte : une
masse dans le bloc interdit, une contraction stricte, ou un degré entier
erroné. Leurs coûts sont trop grands pour un minimiseur à écart O(q^(-3)).
Cela impose l'équilibre des marges. La variance minimale de sous-degrés
entiers fournit alors la minoration d'ordre q^(-3). Le raisonnement ne
confond pas un minimiseur entier avec un minimiseur de la relaxation.

Texte complet : `proofs/eventual_integer_balance.md`, sections 1–7.
Rédaction initiale par counterexamples, relectures par root et literature.
Le seuil explicite ajouté par root a été relu séparément par les deux autres.
Les constantes, les dénominateurs, le quotient et l'absence d'annulation
du résidu ont été contrôlés. Aucune erreur restante identifiée lors de ces
relectures internes ; aucune expertise externe ou compilation formelle.

## Antériorité et vérification logicielle

`literature/round9_stability_notes.md` conserve la lecture précise des
théorèmes 1.4–1.5 et 5.1 de Ben-Shimon–Eisner–Hoory 2026. Ils couvrent
la relaxation, ses égalités et son asymptotique. Le complément entier avec
seuil explicite ne figure pas dans les passages audités. Les recherches
complémentaires sont bornées. McKee 2018 est identifié, mais son texte
complet reste non vérifié après un refus HTTP 403.

La nouveauté est donc **candidate dans le périmètre audité**, sans priorité
ou importance scientifique certifiée. L'objectif de percée majeure reste
actif. L'absence d'antécédent identifié ne suffit pas à le déclarer atteint.

Aucun code modifié dans cette boucle. La validation pertinente reste
`python3 -B reproduce.py` au commit 1575b87 : 126 tests PASS en 9,472 s,
reproduction complète en 18,189 s, journal `reports/round8_validation.log`.
Elle vérifie les instances finies et leurs archives, pas ce nouveau théorème
universel. Le registre des preuves et ses chemins sont contrôlés séparément :
48 identifiants uniques ordonnés et 147 références locales existantes.
Les ancres de section et descriptifs ajoutés après certains chemins
sont traités séparément des noms de fichiers. `git diff --check` passe.

Le patch précédent `reports/seventh-milestone.patch`, de 57332a2 à 1575b87,
a été appliqué à une extraction propre : les 175 fichiers suivis sont
identiques octet par octet. Taille 185486 octets, SHA256
`49a037d27ab30c0fbddd78748e024722f42534485076fefd4c974aace9e0eb57`.
Le présent complément est isolé dans `reports/eighth-milestone.patch`,
basé sur 1575b87. Aucun effet externe.

## Frontière restante

La question précise suivante est la constante asymptotique et la structure
des minimiseurs pour m>=4 dans les classes obstructives. La preuve actuelle
ne dit pas que tous les minimiseurs sont une perturbation bornée de la même
matrice à blocs constants. Les spectres transverses possibles doivent donc
être traités, avant toute formule générale de second ordre.
