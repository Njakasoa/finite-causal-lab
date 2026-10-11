# SO57 — optimum scalaire exact à quatre tours et exclusion quantitative EF56

Tour57, base6e108536. Construction root, certificat rationnel étiqueté et
contre-revue indépendante. Application des méthodes IG/CP/PB/UD existantes,
pas de nouveauté historique ou de percée majeure revendiquée.
Pas de formalisation compilée ni d'optimum exact à q fini.

## 1. Contrat et classe arithmétique

Conserver le contrat du labo : UN encodeur et transducteur pour toutes
préparations et politiques adaptatives, action avant observation, label
initial seulement, m états persistants, temps externe, aucune graine
persistante gratuite. m=9,T=4,r=5 sont fixés avant q→infini dans la classe
q≡6 modulo40. Les masses ci-dessous sont des couplages limites IG.

On a l=4,k=2,h_arith=2,a(q)=7q−5, d*_L=a(q)/8,d*_H=a(q)/10.
Donc fL=5/8,fH=7/10,K=6,J=14. Le profil canonique comporte deux modes A
et deux B, avec populations par mode

    n_A=(1,3,2,3), n_B=(2,2,1,4),
    delta=(-5/8,3/8,−7/10,3/10) dans chaque groupe.

La graine q=6 donne les degrés bas4ou5, hauts3ou4, dans les marges
permises6et7 ; la somme par mode vaut37=a(6), le total haut74=2a(6).
Les accroissements de q par40 ajoutent35aux degrés bas et28aux hauts.
CP donne la réalisation de la classe, puis PB identifie l'optimum du
profil canonique à l'optimum global sur les profils admissibles.

Écrire K_i=2n_i. Les marges de couche2 sont K_i(7/8) en bas et K_i(7/10)
en haut ; celles de couche3 sont leurs compléments à K_i. Les masses
respectives sont7et2. Aucun relâchement de ces marges séparées n'est utilisé.

## 2. Potentiel, énergie et certificat primal

Poser alpha=2120/7949 et p=alpha delta. En coordonnées invariantes,

    p=(−1325,795,−1484,636;−1325,795,−1484,636)/7949.

Il est centré dans chaque mode. Le certificat rationnel de
experiments/round57_exact/certificate.json donne les16orbites positives
suivantes, avec masses exprimées en unités de1/1060 :

| Couche | Comptes A ; comptes B | Numérateur de masse |
|---|---|---:|
|2|0,0,0,2 ; 2,0,0,0|27|
|2|0,1,0,1 ; 0,1,1,0|463|
|2|0,1,0,1 ; 1,0,0,1|2132|
|2|0,1,1,0 ; 0,1,0,1|1419|
|2|0,1,1,0 ; 1,0,0,1|1524|
|2|1,0,0,1 ; 0,1,0,1|782|
|2|1,0,0,1 ; 0,1,1,0|1021|
|2|1,0,1,0 ; 0,1,0,1|25|
|2|1,1,0,0 ; 0,0,0,2|27|
|3|0,0,1,1 ; 0,1,0,1|530|
|3|0,0,1,1 ; 1,0,0,1|530|
|3|0,1,0,1 ; 0,0,1,1|591|
|3|0,1,1,0 ; 0,0,0,2|159|
|3|0,1,1,0 ; 0,0,1,1|45|
|3|1,0,0,1 ; 0,0,0,2|257|
|3|1,0,1,0 ; 0,0,0,2|8|

Le relèvement uniforme répartit chaque masse entre toutes ses cellules
étiquetées. Le vérificateur reconstruit ce relèvement par énumération
indépendante des9^4cellules, dont4400dans les deux couches autorisées.
Il contrôle72marges séparées et36équations complètes

    4p_v − sum_(e contient v) B_e sum_(u dans e) p_u = delta_v.

La masse totale à chaque sommet est1. Ainsi L_B p=delta et

    E=delta·p=16854/7949.

Le graphe des2036cellules positives est connexe sur36sommets. Le Laplacien
est donc défini positif sur U (potentiels centrés dans chaque mode).
Cette propriété n'est pas présupposée pour les autres couplages.

## 3. Dual complet et optimalité globale

Pour une cellule de couche j, noter M son nombre de catégories marquées,
mu_j=(4−j)fL+j fH. Alors sum p=alpha(M−mu_j), avec
mu_2=53/20 et mu_3=109/40. Choisir

    lambda_(j,i)=alpha²[(5−2mu_j) mark(i)+(mu_j²−6)/4].

Pour TOUTE cellule de cette couche,

    (c·p)²−c·lambda_j = alpha²(M−2)(M−3) ≥0.       (SO57.1)

M étant entier, l'égalité vaut exactement pour M∈{2,3}. Chaque orbite du
tableau est serrée. Le contrôle exact couvre les58orbites et leurs4400
cellules étiquetées, sans restriction préalable aux seuls supports favorables.

Pour tout autre couplage C, même non invariant ou singulier, de mêmes
marges séparées, la formule variationnelle étendue donne

    E_C(delta) ≥ 2delta·p−Q_C(p)
               = E + sum_e C_e[(c_e·p)²−c_e·lambda_j] ≥ E.

Le témoin primal atteint E ; c'est donc le minimum global du profil et,
par PB, le minimum global IG. L'argument couvre aussi E_C=+infini.

Pour l'unicité du potentiel, le dual global est dominé par la quadratique
2delta·x−Q_B(x) du témoin B. Celle-ci est strictement concave sur U et a
son unique maximum en p. Tout autre potentiel dual optimal devrait aussi
maximiser cette quadratique ; il est donc égal à p. Le couplage n'est pas
annoncé unique. Tous les optima doivent être supportés sur M∈{2,3} et
satisfaire L_C p=delta ; réciproquement ces deux conditions suffisent.

Dans IG, c=40/153 et C_lim=c²E/(2m). Par conséquent

    lim_(q→infini,q≡6 mod40) q³(M_q−lambda_q)
        =4494400/558234423.                         (SO57.2)

Le scalaire alpha peut se retrouver par la borne de variance :
||delta||²=159/20, variance minimale totale1593/800, donc
Q(delta)=23847/800 et alpha=||delta||²/Q(delta)=2120/7949.
Cette identité ne remplace pas le certificat de stationnarité qui prouve
l'atteinte effective de cette borne.

## 4. Toute la face EF56 reste à distance de cet optimum

Conserver les sept colonnes, beta et direction d d'EF56. Toutes les masses
de couche2 sur cette face et avec les marges ci-dessus sont beta+s d,
−7/40≤s≤7/40. Leurs nombres de marques sont

    (2,2,4,3,3,1,1).

Les slacks(SO57.1) sont nuls sauf aux indices2,5,6, où ils valent2alpha².
Par conséquent, pour N'IMPORTE QUELLE complétion admissible de couche3,
y compris non invariante,

    E_C ≥ E + 2alpha²(77/40+s)
        ≥ E + (7/2)alpha²
        = E + 15730400/63186601.                   (SO57.3)

L'inégalité vaut aussi aux deux extrémités du segment. L'écart correspondant
pour le coefficient IG est12584320000/13312216285281. Les marges étiquetées
fixées impliquent les marges d'orbites, et le potentiel est invariant :
aucune hypothèse supplémentaire d'invariance de la complétion n'est requise.

Ainsi EF56 reste un certificat valide d'exposition quadratique et de
réalisation CP, mais sa face entière est exclue de l'optimalité énergétique
pour CE profil. Cela ne classe pas tous les profils ni tous les circuits
exposés de rang5. Aucun degré supérieur à six n'est obtenu ici.

## 5. Vérification et erreurs numériques

La découverte jointe utilise un algorithme flottant de directions conditionnelles
sur les DEUX couches. Son écart calculé peut être légèrement négatif à cause
des tolérances du LP ; aucun signe numérique n'est utilisé comme preuve.
La reconstruction rationnelle utilise les supports comme indices seulement,
puis impose marges et stationnarité exactement et réduit le support.

Le vérificateur étiqueté n'importe ni constructeur, ni simplex, ni solveur
numérique. Cinq mutations sémantiques sont rejetées : masse, potentiel,
dual, résidu et valeur. Le résultat reste une preuve analytique accompagnée
d'un certificat fini exact, pas une preuve formelle compilée.
