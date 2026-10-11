# CC38 — l’ordre entre modes est faux même à l’intérieur central

Statut : preuve par deux certificats rationnels complets, vérifiés par un
programme indépendant. Nouveauté historique et portée majeure externe non
établies ; aucune formalisation compilée.

Conserver IG/CP/PB : un encodeur et un transducteur communs pour toutes les
préparations et politiques adaptatives, action avant observation, m états
persistants, label initial seulement, horloge externe, aucune graine
persistante extérieure gratuite. Ces certificats concernent l’énergie limite
IG dans une classe q fixée, pas un noyau optimal à q fini.

## 1. Contre-exemple strictement central

Prendre m19,T3,r9,q≡91mod135. Alors l10,c11,h8 et le profil PB est

    A=(9,1,2,7), S=(8,2,3,6), s=−1,
    f=2/15, g=20/27,
    μ1=2f+g=136/135, μ2=f+2g=218/135.

Les huit catégories sont présentes et LES DEUX moyennes appartiennent à
l’intervalle OUVERT(1,2). Poser D=81848099501. Le potentiel optimal, centré
par mode et orthogonal au vecteur de type commun, est

    p_A=(−3798861426,24444780984,−22638356882,7860240802)/D,
    p_S=(−3658452300,24378781050,−22497947756,8000649928)/D.

Ses contrastes vérifient

    y=0,
    x=28243642410/D, u=28037233350/D,
    z=w=30498597684/D,
    x−u=206409060/D>0, z>x>u>0.                       (CC38.1)

L’énergie et la constante globale valent

    E=255694394864/81848099501,
    C_IG=2330015173198200/202663997326326599.

La graine q226, de période135, satisfait les bornes entières CP, les sommes
modales et la somme haute globale. PB donne donc la portée globale parmi
tous les profils admissibles de cette classe.

## 2. Pourquoi il s’agit d’un véritable optimum et d’une réfutation

Le certificat strict_central_counterexample.json contient14 orbites de
poids rationnels strictement positifs, les deux duals complets et un arbre
sur57 sommets étiquetés. Le vérificateur, sans import de constructeur ni
solveur du dépôt, reconstruit les28 orbites autorisées. Il contrôle les
marges de chaque catégorie dans chaque couche, les huit équations L_Bp=δ,
les28 inégalités de transport et les égalités sur le support positif.
Le produit δ·p et la valeur du dual coïncident avec E.

Les inégalités duales donnent un point-selle du problème complet, et non
seulement du transport restreint aux cellules centrales. Le support est
bien central, toutes ses cellules portant une ou deux marques. L’arbre
certifié relie les57 sommets ; le Laplacien est défini positif sur U.
Pour tout autre optimum dual, la propriété de selle avec ce même couplage
impose qu’il maximise la même quadratique strictement concave. Le potentiel
sur U est donc unique. On ne peut pas rétablir l’ordre en choisissant un
autre potentiel optimal.

Ainsi l’énoncé « au centre, x≤u et z≤w » est faux, même au centre strict.
L’égalité plus forte x=u,z=w est également fausse. En revanche le type
dominant dans ce témoin est le type haut, et z=w. La condition suffisante
CM sur le contraste dominant n’est donc PAS réfutée ; elle explique ici
la rationalité. Aucune irrationalité globale n’est démontrée.

## 3. Premier témoin, sur la frontière centrale

Le diagnostic avait d’abord trouvé m15,T3,r7,q≡21mod28 :

    A=(7,1,2,5), S=(6,2,3,4), f=1/6,g=2/3,
    μ1=1,μ2=3/2, y=0,
    x=399/1147,u=397/1147,z=w=415/1147,
    E=9790/3441, C_IG=767536/58066875.

La graine q105 satisfait CP. Le certificat central_counterexample.json
vérifie28 inégalités,13 orbites positives,15 orbites tendues et un arbre
sur45 sommets. Ce témoin seul n’aurait pas réfuté l’ordre au centre strict ;
la classe du§1 apporte cette distinction essentielle.

## 4. Découverte, échecs et portée

Le premier diagnostic borné comportait un filtre utilisant s/3 en flottant ;
un faux signal m12r5 venait d’une catégorie exactement vide. Il est conservé,
avec correction F(s,3). Aucun certificat final n’utilise ce filtre flottant.
La recherche corrigée a rencontré le témoin de frontière après203 classes.
Un diagnostic séparé de250 classes strictes n’a pas trouvé d’échec ; cela
n’était pas une preuve. La recherche ciblée près des frontières a rencontré
le témoin strict après56 classes. Les succès de ces diagnostics ne sont pas
utilisés comme prémisses d’un théorème universel.

Un calcul numérique de découverte par cible a suggéré y=0,z=w. Toutes les
valeurs ci-dessus ont ensuite été reconstruites par systèmes rationnels,
puis vérifiées indépendamment. Les essais sur d’autres égalités, les sorties
numériques et les échecs sont conservés dans experiments/round38/.
Chaque certificat rejette16 altérations (paramètres, groupes, potentiel,
contrastes, masses, couche, dual, énergie, coefficient, graine, période, arbre).
Les constructions utilisent Python standard et Fraction.

Ce résultat invalide une voie de preuve centrale restée ouverte après COX,
qui était extérieur. Il ne résout ni l’ordre conditionnel du type dominant,
ni l’exclusion universelle des faces dures, ni la rationalité générale.
