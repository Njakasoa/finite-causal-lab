# Outils publics78 — audit limité et preuves reconstruites

Deux consultations Claude Opus5.5High terminées, chacune avec délai3600s,
sans outils ni documents du laboratoire. Les réponses brutes sont des
suggestions ; seuls les arguments reconstruits ci-dessous sont retenus.
Aucune formalisation compilée, famille IG nouvelle ou priorité annoncée.

## Géométrie : six degrés et strates rationnelles

Écrire v=(v11,v12,v21,v22), q(v)=v11v22−v12v21=vᵀDv,
D14=D41=1/2,D23=D32=−1/2. Alors D²=I/4 et detD=1/16.
Pour M rationnelle définie positive, b rationnel non nul, un point lisse
stationnaire de F(v)=vᵀMv−2bᵀv sur q=0 satisfait
P(λ)v=b, P=M−λD. Si detP≠0, sa contrainte est

    s(λ)=bᵀadj(P)Dadj(P)b=0.

L'adjugée est de degré3, de terme dominant−λ³D/4. Donc degs≤6,
avec coefficient λ⁶ égal à q(b)/64. Après retrait de TOUS les facteurs
supportés sur detP, chaque multiplicateur non singulier a degré≤6 et
v∈Q(λ). L'énergie F=−bᵀv appartient au même corps mais peut avoir un
degré inférieur. La non-annulation de s pour b≠0 se voit en diagonalisant
réellement le couple(M,D) : une somme de termes μiβi²/(1−λμi)²
possède un pôle dès qu'un poids βi² est non nul. Les deux signes de μ
n'annulent pas un pôle à un même point. Cette preuve n'est pas un
algorithme de traitement des multiplicateurs singuliers.

Si la restriction rationnelle de q à une strate rationnelle se factorise
en formes linéaires rationnelles, son lieu est une union finie de
sous-espaces rationnels. Intersecter avec des inégalités affines rationnelles
larges ou strictes donne des polyèdres rationnels convexes, éventuellement
ouverts. Tout minimum atteint de F sur chaque morceau est rationnel :
sur la face active du minimum, le gradient tangent est nul, et le système
linéaire rationnel de minimisation possède une solution unique car M est
PD. Chaque minimum de l'union est donc rationnel. Une restriction de rang2
NON scindée n'a pas cette propriété.

Exemple : sur L={v11=v22=a,v12=2c,v21=c}, q=a²−2c².
Pour M=I,b=e11, les deux minimiseurs ont a=2/9,
c=±sqrt2/9. Leurs coordonnées sont irrationnelles et leur valeur F=−2/9
est rationnelle. L'exemple sépare degré de valeur et degré de coordonnées.

Corrections de la réponse geometry :
- Le signe q(M⁻¹b) situe une racine intérieure SI elle existe. Il ne
  garantit pas son existence : M=I,b=diag(1,−1) donne q(c)=−1 mais aucun
  zéro intérieur, et un optimum au multiplicateur singulier λ=2.
- Une famille au multiplicateur singulier est une famille stationnaire ;
  la qualifier de minimiseurs demande la condition appropriée, par exemple
  P(λ)PSD pour le problème sans inégalités.
- Tester un représentant d'une famille singulière ne tranche pas sa
  rencontre avec un polyèdre. Aucun algorithme complet n'est importé.
- Le compte Frobenius2 est générique ; ses dégénérescences restent séparées.
- Une suppression mécanique d'un seul pgcd avec detP peut laisser des
  facteurs parasites : le retrait doit être saturé.

## Arithmétique : persistance locale, pas famille entière automatique

Soit f(z,X) rationnel polynomial en X, régulier au paramètre rationnel z0,
et p un premier tel que dénominateurs et coefficient dominant soient des
unités p-adiques à z0, avec réduction irréductible de degré d. Sur les
paramètres p-intégraux z≡z0modp, les mêmes coefficients réduits imposent
le même degré et l'irréductibilité sur Q, par Gauss sur Z_(p).

Supposer une racine réelle simple, seule dans un intervalle rationnel fermé
dont les bornes ne sont pas racines, et des inégalités strictes de fonctions
rationnelles sans pôle. Le théorème des fonctions implicites et la compacité
hors d'un petit voisinage de la racine conservent cette unique branche et
ces signes dans un voisinage réel de z0. Les paramètres rationnels de la
classe modp y sont infinis : z0+p/(1+np) tend vers z0. La densité réelle de
la classe suit en prenant un dénominateur grand premier à p et un numérateur
multiple de p approchant le réel voulu. Les égalités et marges nulles ne
sont pas ouvertes ; elles nécessitent une sous-famille où elles sont
identiques. Une famille entière prescrite n'est pas fournie par cet argument.

Pour E=N(z,X)/D(z,X), avec Res_X(f,D)≠0, former dans Q(z)[X]/(f)
la matrice des coordonnées de1,E,…,E^(d−1). Son déterminant Δ est non nul
exactement lorsque E a degré d dans chaque fibre irréductible. Δ(z0)≠0
persiste dans un voisinage réel, mais pas forcément sur toute la même classe
modp si Δ(z0) n'est pas une unité. Ainsi f=X²−2,p=5,E=(5−z)X
perd le degré à z=5≡0mod5. Un contrôle modulo une puissance supérieure,
un premier auxiliaire ou le voisinage réel doit être ajouté.

Degré constant ne signifie pas valeurs distinctes : pour
f=X²−2(1+z)², branche α=sqrt2(1+z), E=X/(1+z)=sqrt2 est constant.
Si une dérivée implicite de E est non nulle au germe, la monotonie locale
donne au contraire une infinité de valeurs sur une droite rationnelle.
Même alors leurs corps peuvent tous être Q(sqrt2).

Exemple de limite entière : f=X²−(2−z²),p=5,z0=0 reste irréductible
pour z≡0mod5, mais parmi z∈5Z seul0 possède une racine réelle.
Aucune infinité de nouveaux profils IG/CP n'est déduite de ces outils.
Les extensions Galois, Fermat et familles globales non nécessaires dans la
réponse brute ne sont pas importées.

## Textes primaires proches

Lecture ciblée de Draisma–Horobet–Ottaviani–Sturmfels–Thomas,
https://arxiv.org/pdf/1309.0049, v3 du27novembre2014, exemples2.3–2.4,
6.12 et7.2 : le compte Frobenius2 et le degré euclidien6 après changement
général de coordonnées sont déjà documentés. Ce compte complexe générique
ne certifie pas le degré d'une valeur réelle choisie.

Lecture ciblée de Ottaviani–Spaenlehauer–Sturmfels,
https://members.loria.fr/PJSpaenlehauer/data/papers/OttSpaStu14.pdf,
SIAM J.Matrix Anal.Appl.35(4),2014,1521–1542, tableau1 et équations critiques :
les métriques diagonales génériques donnent également6 pour2×2 rang1,
contre2 en Frobenius. Aucune de ces lectures ne fournit à elle seule le
raccord causal IG/CP/PB. Périmètre conservé dans public_source_audit.json.
