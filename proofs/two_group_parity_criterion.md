# Deux groupes de modes : critère exact de parité

Boucle26, 10 octobre2026. Preuve analytique PG, dérivation root relue par
Sol6.1Max. Aucun solveur flottant ni test borné n'est une prémisse. Les
outils polyédriques sont classiques ; aucune nouveauté historique établie.

## 1. Contrat et question globale

Contrat IG inchangé : un encodeur et un transducteur pour toutes préparations
et politiques adaptatives, label seulement à l'initialisation, action avant
observation i+u mod n, m états persistants, horloge externe, aucune graine
persistante extérieure. Fixer m,T,r avec h=Tr−m floor(Tr/m)>0, puis q tend
vers l'infini dans une classe CP. Marges séparées de chaque couche imposées.

Poser l=m−r, k=floor(Tr/m), f={d*_L}={d*_H}∈(0,1), et supposer Tf entier.
Le centrage par mode impose aussi mf entier. SE donne la borne de norme
Lambda=c_IG² f(1−f)/2. Ici c_IG est le coefficient noté c dans IG.
Nous caractérisons l'égalité pour le profil d'arrondi dont les nombres de
hauts marqués sont les deux entiers voisins de rf. Cela fournit une
condition SUFFISANTE pour l'égalité globale ; un échec à ce profil seul ne
réfuterait pas l'égalité globale sur tous les profils.

Si eta={rf}=0, la construction produit SE s'applique. Supposer désormais
0<eta<1 et poser

    a=floor(rf), b=floor(lf)=mf−a−1,
    C=T eta, L=Tf, A={modes avec a+1 hauts marqués}.

C et L sont des entiers entre1etT−1. Le groupe A a C modes, l'autre T−C.
Les bas marqués sont b dans A, b+1 dans l'autre groupe. Tous ces nombres
sont admissibles ; les charges valent1−f sur les marqués et−f ailleurs.
La norme minimale N0=Tm f(1−f) est atteinte et CP assure la faisabilité
entière éventuelle, avec les mêmes précautions de bornes que dans UR.

## 2. Critère fermé

Pour j=k et j=k+1, poser

    S_j = T/2 [1−(1−2eta)(1−2j/T)(1−2f)]
                    +2eta(1−eta)[j/r+(T−j)/l].          (PG.1)

Alors il existe B∈P à sommes de charges nulles sur son support pour ce
profil SI ET SEULEMENT SI, dans CHAQUE couche active,

    S_j ≥ (C+j+L) mod2,
    T−S_j ≥ (T−C−j−L) mod2.                            (PG.2)

Les résidus mod2 sont0ou1. Ainsi, quand PG.2 est vérifié, C_s=Lambda,
avec un témoin rationnel et une récupération entière par CP/IG. PG.1–2
sont quelques opérations rationnelles, sans optimisation de noyaux.

Pour tout f non nul ici, k ne peut être0 (d*_H=0) ni T−1 (d*_L=q).
Donc 1≤j≤T−1 et T≥3. Le premier membre S_j est en fait au moins1 :
la partie produit de PG.1 est la masse impaire de trois Bernoulli
indépendantes de paramètres C/T,j/T,L/T. Elle vaut
T/2[1−(1−2C/T)(1−2j/T)(1−2L/T)] et est au moins
T/2[1−(1−2/T)^3]=3−6/T+4/T²≥1. Le terme ajouté est positif.
Le second test reste explicite dans ce critère. La preuve analytique
générale de `equal_fraction_obstruction.md` montre ensuite qu’il passe
pour les paramètres IG considérés ; aucun filtre fini n’est une prémisse.

## 3. Enveloppe entière d'une table binaire à trois indices

**Lemme cube.** Fixer des entiers T≥1 et C,j,L∈[0,T]. Pour les huit
variables x_(g,h,u)≥0, avec g,h,u∈{0,1}, imposer

    Σx=T, Σg x=C, Σh x=j, Σu x=L.                     (PG.3)

L'enveloppe convexe des solutions ENTIÈRES est exactement le polytope
PG.3 auquel on ajoute

    Σ_(g+h+u impair)x ≥ (C+j+L) mod2,
    Σ_(g+h+u pair)x ≥ (T−C−j−L) mod2.                 (PG.4)

La nécessité vient de la parité des sommes entières. Pour la suffisance,
les colonnes de la matrice4×8 sont (1,g,h,u). Ses bases ont déterminant
absolu1, sauf les deux tétraèdres de parité de déterminant absolu2.
Preuve de cette classification : des flips de coordonnées envoient un
sommet choisi à000 sans changer le déterminant absolu. Un vecteur unité
réduit le calcul à un mineur2×2 de déterminant au plus1. Sans vecteur
unité, les trois autres sommets sont choisis parmi110,101,011,111 ; seul
le triple110,101,011 donne déterminant absolu2. Cela est aussi contrôlé
exactement sur les70bases, sans dépendance envers les marges.

Un sommet non entier doit donc être porté par un tétraèdre de parité.
Ses quatre coordonnées sont toutes demi-entières, donc strictement
positives ; il est non dégénéré. Tous les autres sommets sont entiers.
Chaque arête issue de ce sommet ajoute une seule variable w de parité
opposée. Les quatre anciennes coordonnées varient par ±w/2 ; le premier
zéro arrive à w=2 min{x_i: pente négative}, entier impair au moins1.
La coupe w≥1 rencontre donc l'arête avant son extrémité et transforme
toutes les coordonnées en entiers. Les intersections créées sont entières.

Ces coupes enlèvent seulement les sommets fractionnaires : un sommet
entier satisfait PG.4 par nécessité. Elles sont parallèles, puisque les
deux sommes se complètent à T. Pour T≥3, chaque nouveau sommet de la
première coupe satisfait l'autre. Pour T=2, les deux coupes peuvent
coïncider ; pour T=1, les tables entières sont simplement les sommets
choisis par leurs marges. Il ne reste aucun sommet fractionnaire.
Cela prouve le lemme pour toutes les marges entières, y compris dégénérées.

## 4. Application exacte aux deux couches

Dans UNE cellule de couche j et de somme de charges nulle, compter les
modes selon groupe g (g=1 dans A), type h (h=1 haut), marquage u (u=1 marqué).
On obtient une table ENTIÈRE PG.3 : la cellule a C modes dans A, j hauts et
L marqués. Réciproquement, une telle table peut être répartie uniformément
entre modes de chaque groupe puis entre sommets des catégories choisies.
Une catégorie vide impose une entrée nulle ; si son compte MOYEN est nul,
toute décomposition non négative force aussi son compte nul dans chaque
table utilisée. Aucune sélection dans une catégorie vide n'est nécessaire.

Les marges de couche imposent entièrement le vecteur moyen x. Avec
G_1=C,G_0=T−C, les nombres de hauts marqués sont a+g et ceux de bas
marqués mf−a−g. Les huit comptes moyens sont

    x_(g,1,1)=G_g (j/T)(a+g)/r,
    x_(g,1,0)=G_g (j/T)(r−a−g)/r,
    x_(g,0,1)=G_g ((T−j)/T)(mf−a−g)/l,
    x_(g,0,0)=G_g ((T−j)/T)(l−mf+a+g)/l.             (PG.5)

Ils satisfont PG.3 et sont non négatifs. Leur somme impaire est exactement
S_j de PG.1. Le lemme cube donne donc PG.2 comme condition nécessaire et
suffisante d'une loi de cellules dans cette couche. Multiplier cette loi
par sa masse m−h ou h construit B et ses marges requises. Réciproquement,
moyenner n'importe quel B admissible fournit ces comptes et impose PG.2.

Toutes les données sont rationnelles. Le polytope PG.3 a dimension au plus4,
et son enveloppe entière possède seulement les sommets entiers originels
et au plus huit sommets de troncature. Une décomposition convexe rationnelle
utilisant au plus5sommets existe par réduction affine. Les70bases et huit
troncatures fournissent donc un constructeur de taille bornée, même quand
m et T augmentent. Ce comptage concerne les tables comprimées, pas le nombre
de cellules étiquetées, ni la taille d'une graine entière à q fixé.

## 5. Forme utile et portée

La masse paire s'écrit aussi

    T−S_j = j [a(1−eta)+(r−a−1)eta]/r
          +(T−j)[b eta+(l−b−1)(1−eta)]/l.             (PG.6)

Les numérateurs sont non négatifs. À f,eta,j fixés, cette expression
augmente séparément avec r et l sous les congruences correspondantes.
La preuve du critère PG est distincte de celle de ses inégalités. Le
théorème général EF de `equal_fraction_obstruction.md` traite tous les
dénominateurs, dont f=1/2 et T=3 séparément. Les1264classes arithmétiques
et les20564contrôles plus larges sont des découvertes finies, pas une
preuve générale.

Un contrôle classique du lemme : T=2,C=j=L=1, masse1/2 sur000,011,101,110.
Les marges réelles passent, mais la masse impaire vaut0 alors que PG.4 exige1.
Les seules moyennes ne suffisent donc pas à construire un couplage de deux
cardinalités fixes. Ce contre-exemple est préservé dans le certificat cube.
