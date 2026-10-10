# Relecture indépendante : relaxation générale à marges entières

10 octobre 2026, boucle treize. Note du sous-agent construction, fondée sur
la dérivation mathématique communiquée par root et le sous-agent littérature.
Le texte principal `general_horizon_integer_margins.md` est rédigé par root.
Cette note vérifie les arguments et les bords ; elle n'est ni un audit de
priorité ni une formalisation compilée.

## 1. Paramètres et cas qui exigent un traitement séparé

Le théorème non dégénéré doit supposer T>=2, q>=1, m>=2 et
n=mq+r, avec 0<r<m. Poser l=m-r et

    k=floor(Tr(q+1)/n), b=Tr(q+1)-nk, a=n-b.

On a 0<=k<=T-1, a>0 et 0<=b<n. Contrairement au cas binaire, k peut
valoir0. Cela n'invalide aucun argument, mais interdit de supposer la
nullité de la fonction scalaire aux deux extrémités.

Le cas T=1 a valeur ceil(n/m)=q+1. Ses minimiseurs ne sont pas tous
équilibrés : m=3,n=4 admet (0,2,2) de norme2. Les conclusions d'équilibre
et de régularité ci-dessous portent donc sur T>=2. Le cas q=0 contient
des marges nulles et n'admet pas le vecteur strictement positif à deux
niveaux utilisé dans la preuve. Si r=0, les deux niveaux se confondent.
Ces régimes doivent être énoncés séparément.

## 2. Contraction, symétries et valeur scalaire

Toute suite entière non négative de m marges de somme n peut être amenée
aux valeurs q et q+1 par des transformations bistochastiques. Voici une
preuve élémentaire d'existence : tant que deux degrés h et d diffèrent
d'au moins2, leur appliquer le mélange de paramètre 1/(h-d), qui les
remplace par h-1 et d+1. La somme des carrés diminue d'au moins2, donc
le processus termine. Sa matrice totale est bistochastique. Les cellules
du tenseur deviennent réelles ; seules ses marges restent entières.

La contraction l^T est correcte dans chacun des modes. Sur les marges
ainsi équilibrées, le tenseur candidat place les masses a et b uniformément
sur les cellules ayant respectivement k et k+1 indices dans leur groupe
de r états de degré q+1. Pour atteindre le vecteur commun à deux niveaux,
on moyenne dans les variables p=x^T : d'abord les permutations internes
aux groupes de l et r états, indépendamment dans chaque mode, puis les
permutations des modes. La concavité de la somme des moyennes géométriques
justifie ces deux moyennes.

Si z=v/u, la norme du candidat vaut

    lambda=max_(z>0) (a z^k+b z^(k+1))/(l+r z^T).

Le polynôme dérivé, après un facteur positif, est

    P(z)=lak+lb(k+1)z-ra(T-k)z^T-rb(T-k-1)z^(T+1).

Il a une variation de signe, même si k=0, b=0 ou k+1=T. Le cas
k=0,b=0 est impossible car Tr(q+1)>0. On a P(1)=Trl>0 et un terme
dominant négatif, donc une unique racine positive z>1, donnant le
maximum global. Si k=0, la fonction croît dès son bord gauche ; si
k+1=T, elle décroît vers sa limite droite. Aucun maximum au bord n'est
oublié. En particulier lambda>n/m>q.

La minoration universelle par la sécante de j -> z^j est valide : le
nombre moyen d'indices high vaut Tr(q+1)/n. Elle force les deux couches
adjacentes dans tout cas d'égalité.

## 3. Réparation essentielle des cas d'égalité

L'égalité dans la contraction ne force PAS une matrice bistochastique à
être l'identité lorsque m>2. Elle force chaque colonne à ne recevoir
que des lignes de même niveau, u ou v. Sa préimage du vecteur de Perron
possède donc l composantes u et r composantes v : les sommes des colonnes
et des lignes montrent que les nombres de composantes sont exactement
l et r. De même, les sommes des degrés des groupes sources sont lq
et r(q+1). Une permutation des états de chaque mode permet d'orienter
ces groupes.

Le vecteur obtenu est positif, commun à deux niveaux, et maximise le
tenseur original en cas d'égalité. La sécante donne son support sur les
couches k,k+1. Pour un état low, noter d_k,d_(k+1) ses incidences dans
ces deux couches et d leur somme. La stationnarité donne

    lambda=z^k(d_k+z d_(k+1)) >= d.

Pour un état high, elle donne

    lambda z^(T-k)=d_k+z d_(k+1) <= z d,
    donc d>=lambda z^(T-k-1)>q.

Il reste à vérifier lambda<q+1. Au vecteur positif du candidat, AM-GM
sur les T facteurs de chaque cellule donne

    lambda<=l q u^T+r(q+1)v^T=q+1-l u^T<q+1,
    avec l u^T+r v^T=1.

Les degrés étant entiers, chaque low a degré<=q et chaque high degré>=q+1.
Les sommes conservées dans chaque groupe forcent alors tous les low à
q et tous les high à q+1. Cette réparation est complète ; elle ne suppose
ni irrationalité de z ni unicité du maximiseur.

La stationnarité, combinée au degré total fixé et à z!=1, rend ensuite
les degrés dans chaque couche constants à l'intérieur de chaque groupe,
et identiques dans tous les modes. Ils valent

    couche k : high=ka/(Tr), low=(T-k)a/(Tl),
    couche k+1 : high=(k+1)b/(Tr), low=(T-k-1)b/(Tl).

Réciproquement, ces quatre régularités impliquent les équations de
stationnarité au vecteur positif. La concavité dans p=x^T les rend
suffisantes pour le maximum global, sans hypothèse de connexité.

## 4. Critère entier et construction : aucune obstruction supplémentaire

Les conditions nécessaires sont

    Tr | ka,       Tl | (T-k)a.

Les conditions correspondantes de la seconde couche sont équivalentes,
car les sommes des deux numérateurs sont Tr(q+1) et Tlq.

Pour leur suffisance, traiter chaque couche indépendamment. Une couche
de N labels, chacun avec h positions high, vérifie T|hN. Les fenêtres
cycliques de h coordonnées, démarrant à jh moduloT pour j=0,...,N-1,
répartissent exactement hN/T positions high dans chaque mode. La
condition Tr|hN assure que ce nombre est divisible par r ; dans chaque
mode, distribuer les occurrences high cycliquement entre les r états.
De même, Tl|(T-h)N autorise la distribution des occurrences low entre
les l états. Les affectations de chaque mode sont indépendantes : elles
définissent ensemble une cellule pour chaque label, sans imposer de
contrainte supplémentaire. Les multiplicités de cellules sont permises.
Le cas h=0 utilise uniquement des états low et le cas h=T uniquement
des états high. Le cas N=0 est vide.

La construction entière est donc complète et réalise exactement les
quatre sous-degrés prescrits. L'ensemble entier étant fini, l'échec d'une
condition impose un écart strict entre son minimum et la relaxation.

## 5. Conclusion de relecture

La dérivation générale communiquée est correcte sous les hypothèses non
dégénérées énoncées. Les points matériels à préserver à l'intégration
sont k=0, les moyennes internes aux groupes, l'égalité de contraction
sans imposer P=I, la preuve q<lambda<q+1 et les exceptions T=1,q=0,r=0.
Le cas m=2 est entièrement développé, avec ses conséquences arithmétiques
et ses exemples de non-unicité, dans `binary_horizon_relaxation.md`.
