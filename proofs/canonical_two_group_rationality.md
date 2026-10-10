# Profil canonique à trois tours : deux obstructions exactes et une classe factorisée

Boucle29, base202e357. Construction et preuve Sol6.1Max ; aucune formalisation
compilée, nouveauté historique non établie. Les preuves PB, RT, UD et CP sont
utilisées sous leur contrat déjà fixé. Les deux calculs exploratoires ci-dessous
ont seulement choisi des contraintes actives ; les résultats reposent sur un
certificat rationnel et un checker indépendant.

## 1. Contrat et résultats

Conserver IG : UN encodeur et transducteur pour toutes préparations et politiques
adaptatives, action avant observation, m états persistants avant et après émission,
label accessible seulement initialement, temps externe et aucune graine extérieure.
Fixer m,T,r et une classe CP de q, puis q tend vers l'infini. Les marges sont
imposées séparément dans chaque couche. Une masse limite n'est pas un noyau
opérationnel ; CP et IG justifient ensuite la récupération entière.

PB réduit le minimum GLOBAL au profil canonique. Ici T=3, k=1, h=3r−m>0,
l=m−r. Poser fH={dH*}, fL={dL*}, K=r fH+l fL entier. Quand r fH n'est
pas entier, les modes ont deux groupes : A de taille2 et S de taille1. Un
mode du groupe g a j_g hauts marqués et K−j_g bas marqués, avec
|j_A−j_S|=1. Les charges sont1−f sur les marqués et−f sur les autres.

Trois résultats sont établis :

1. Le vrai minimum global m14,T3,r5,q93mod135 a énergie55473/20123.
   Son potentiel optimal est unique et ses contrastes marqué/non marqué
   diffèrent entre A et S. Une réduction à deux contrastes communs est donc fausse.
2. Sur les marges CANONIQUES m9,T3,r4,q6mod10, un transport de couche1 a une
   arête optimale exposée par la quadrique irréductible xy+zu=0. Toutes les
   projections de cellules y sont distinctes. Le lemme EP d'unicité et son
   fan linéaire ne s'étendent donc pas aux deux groupes, même dans le cône
   où tous les marqués ont un potentiel supérieur aux non marqués.
3. Lorsque chaque couche est restreinte aux cellules ayant au plus un marqué,
   ou au plus un non marqué, toute énergie finie du profil invariant est
   rationnelle et possède un couplage rationnel. Si un optimum global appartient
   à cette restriction, sa valeur globale est donc rationnelle.

Aucun de ces résultats ne prouve la rationalité générale à T=3 ni une valeur
GLOBALE irrationnelle. Le résultat2 concerne un transport interne ; son potentiel
n'est pas annoncé comme le potentiel énergétique optimal.

## 2. Cinq coordonnées pour les variations de moments

Ordonner les catégories de chaque groupe par(L0,L1,H0,H1), avec1=marqué.
Les potentiels invariants ont huit coordonnées. Les deux constantes par groupe
et le contraste commun entre types sont radicaux de toute variation Q_D :
les marges par couche annulent les termes linéaires et constants ajoutés aux
sommes de cellules. On peut donc représenter ces variations par

    A : (0,x,y,y+z),       S : (0,u,0,w).                 (CT.1)

Ici x,z,u,w sont les quatre contrastes internes et

    y=(h_A,H0−h_A,L0)−(h_S,H0−h_S,L0).

Ces cinq coordonnées décrivent le quotient rationnel des potentiels invariants.
Cela correspond à dim(U^G)=6 puis à la suppression du vecteur propre commun
z_type=(−r en bas,l en haut), orthogonal aux profils CP. Il ne s'agit pas de
remplacer les jauges de l'énergie par des valeurs arbitraires : CT.1 sert aux
DIFFÉRENCES de coûts de transports. Les potentiels énergétiques du certificat
satisfont leurs jauges originales.

La transposition d'un marqué et d'un non marqué du même mode/type conserve
max_B h'L_Bh. Puisque leur différence de charge vaut1, le dual
2delta·h−max_B h'L_Bh augmente de2(h_nonmarqué−h_marqué) si cette différence
est positive. Un optimum peut donc être cherché avec x,z,u,w≥0. C'est le
lemme MC proposé dans la revue Claude de cette boucle, exprimé dans la
normalisation énergétique utilisée ici. Il n'impose pas x=u ni z=w.

## 3. Un vrai minimum global réfute les contrastes communs

Prendre m14,T3,r5,q≡93mod135. Alors l9,k1,h1 et

    dH*=(13q−5)/15,          dL*=2(13q−5)/27,
    fH=4/15, fL=5/27,       K=3.

Le groupe A contient deux modes de populations(7,2,4,1), et S un mode de
populations(8,1,3,2). Les comptes hauts sont(1,1,2), les comptes bas(2,2,1).
Les degrés au q93 sont respectivement89/90 en bas et80/81 en haut ; ils
sont dans[0,93] et[0,94]. q93≥2mT et la période des pentes est135. CP assure
la réalisation à tous q=93+135n, n≥0 ; aucune graine tenseur nouvelle n'est
supposée dans le checker.

Le potentiel optimal, dans l'ordre des huit catégories, vaut

    h_A=(-2890,12773,-4268,11756)/40246,
    h_S=(-2928,12792,-4306,11775)/40246.                  (CT.2)

Le certificat fournit un couplage à13orbites positives et un dual sur les
28orbites possibles. Il vérifie exactement les marges par couche, L_Bh=delta,
les28inégalités de coût et la complémentarité. Par dualité faible,

    E_global=delta·h=55473/20123,
    c_IG=135/392,
    C_global=1010995425/86581058816.                       (CT.3)

Le passage du profil fixé au minimum global est PB, et non une recherche
bornée sur d'autres profils.

Un arbre couvrant des42sommets étiquetés utilise uniquement des cellules de
masse positive. La forme L_B est une somme positive de formes
Σ_(s<t)(h_s−h_t)² sur ces cellules. Son noyau est donc la seule constante
globale ; elle est définie positive sur U. Tout potentiel dual global optimal
satisfait L_Bh=delta pour ce couplage optimal, donc CT.2 est unique sur U.
Cela justifie l'obstruction à l'EXISTENCE d'un autre potentiel à contrastes
communs ; la positivité de B0 seule n'aurait pas établi cette unicité.

Les contrastes exacts sont

    bas :   15663/40246 dans A, 15720/40246 dans S,
    hauts : 16024/40246 dans A, 16081/40246 dans S.

Chacun diffère de57/40246. Ce résultat ne dit pas que le couplage optimal est
unique. L'énergie est rationnelle ; elle ne fournit pas d'irrationalité.

Le théorème NX rédigé séparément dans sparse_marking_rationality.md ne couvre
pas ce cas : alpha_A=2/9,rho_A=1/5,alpha_S=1/9,rho_S=2/5 donnent34/45 pour
sa première condition et46/45 pour la seconde. Notre témoin est toutefois
sur les deux faces à au plus un marqué traitées au §5.

## 4. Une arête exposée sur une vraie quadrique

Prendre maintenant m9,T3,r4,q≡6mod10. Alors l5,k1,h3,fH=2/3,fL=4/15,K4.
Le groupe A possède deux modes de populations(4,1,1,3) ; S un mode de
populations(3,2,2,2). Dans la couche1, toutes les14orbites sont présentes.
Une orbite est un couple de comptes(A;S), de sommes2 et1. Les sept suivantes
portent les poids strictement positifs indiqués :

| i | Compte A | Compte S | poids | D_i |
|---|---|---|---:|---:|
| 0 | (2,0,0,0) | (0,0,1,0) | 1/5 | −1 |
| 1 | (1,1,0,0) | (0,0,1,0) | 4/5 | 1 |
| 2 | (2,0,0,0) | (0,0,0,1) | 1 | 0 |
| 3 | (0,1,1,0) | (1,0,0,0) | 4/5 | −1 |
| 4 | (1,0,0,1) | (1,0,0,0) | 8/5 | 1 |
| 5 | (1,0,1,0) | (0,1,0,0) | 1/5 | 1 |
| 6 | (1,0,0,1) | (0,1,0,0) | 7/5 | −1 |

Ces poids satisfont les huit marges de catégories de couche1 :

    b=(32/5,8/5,1,3 ; 12/5,8/5,1,1).

La matrice de ces sept colonnes a rang6. D est sa direction de noyau et
le segment maximal de poids est beta+tD, −1/5≤t≤1/5. Pour CT.1,

    Q_D=Σ_i D_i(c_i·h)²=−2(xy+zu).                      (CT.4)

Choisir x4,y−1/2,z1,u2,w3. Les14sommes de cellules sont toutes distinctes.
Un dual affine est égal au carré sur les sept colonnes du tableau et
strictement inférieur sur toutes les autres ; les sept écarts stricts sont
4,4,12,20,24,32,80. Le checker recalcule ce dual, chaque écart et les marges.
Le segment est donc EXACTEMENT une face optimale exposée du transport.

Pour placer ce potentiel dans U et orthogonalement au contraste commun,
soustraire sa moyenne dans chaque mode, puis sa projection sur z_type.
Toutes les sommes de cellules de cette couche sont alors décalées de−34/15.
Les différences Q_D, les14projections distinctes et les écarts duals sont
inchangés. Le certificat contrôle explicitement ce potentiel projeté et son
dual ajusté. Les quatre contrastes internes restent4,1,2,3, donc positifs.

La matrice symétrique de CT.4 a rang4 ; son mineur sur(x,y,z,u) a déterminant1.
Un produit de deux formes linéaires aurait rang au plus2. CT.4 est donc
irréductible même sur R. Les écarts stricts persistent sur un voisinage de
ce point dans xy+zu=0. Les autres sommets du polytope restent séparés des
deux extrémités du segment ; de part et d'autre, l'extrémité qui minimise
change selon le signe de CT.4. Il s'agit ainsi d'une transition courbe sur
un ouvert relatif de cette quadrique, pas d'une égalité accidentelle isolée.
Un nombre fini d'hyperplans ne peut couvrir cet ouvert d'une quadrique
irréductible. La réduction EP à un fan linéaire de projections échoue ici.

Pour délimiter cette obstruction, le MÊME profil canonique a par ailleurs un
minimum global rationnel certifié : h=(10/27)delta,

    E_global=56/27,          C_global=2800/177147.        (CT.5)

Son couplage certifié a12orbites positives et un graphe connexe sur27sommets.
La quadrique de transport n'est donc pas, à elle seule, un mécanisme démontré
d'irrationalité de la constante globale.

## 5. Théorème conditionnel pour les faces extrêmes de marquage

**Proposition CT-ext.** Pour T3,k1, un profil rationnel invariant sous un groupe
de modes2+1 et à deux catégories par type est fixé. Dans chaque couche,
restreindre les cellules soit à0/1marqué, soit à2/3marqués. Si ce polytope
restreint est non vide et son énergie finie, son minimum est rationnel, avec
potentiel et couplage rationnels pour le problème restreint.

Preuve. Avec les quatre catégories présentes, chaque couche restreinte a
sept colonnes et rang6. Son noyau de marges a dimension1. Les formes de sa
direction, à un signe près, sont les suivantes, où Y=y−x+z+u−w :

| couche | 0/1marqué | 2/3marqués |
|---|---|---|
| 1 | 2xy | 2xY |
| 2 | 2yz | 2zY |

Par exemple, dans la couche1 à0/1marqué, la seule liberté échange une
marque basse de A entre le bloc haut-en-S et le bloc haut-en-A ; le rectangle
de quatre sommes0,x,y,y+x donne la factorisation2xy. La couche2 échange
les types. Complémenter toutes les marques donne Y et les deux autres
factorisations. Les quatre identités, les rangs et les noyaux sont recalculés
indépendamment dans le certificat. Les catégories absentes ne font que
supprimer des colonnes et restreindre ces formes rationnelles.

Chaque polytope de couche est donc un segment ou un point. Les arêtes de
leur produit varient dans une seule couche et leur Q_D est un produit de
deux formes linéaires rationnelles. Le critère RT s'applique à toute face
exposée de ce polytope, y compris les sous-faces aux bords.

Pour préciser atteinte et réalisateurs, choisir un point rationnel de
l'intérieur relatif du polytope restreint. Le noyau de son Laplacien PSD
est le noyau commun de tous les couplages restreints, donc un espace rationnel.
La finitude impose delta orthogonal à ce noyau. Sur son complément rationnel,
le point choisi est défini positif ; minimax et coercivité donnent un
potentiel dual optimal. L'argument RT intersecte les facteurs actifs en un
espace rationnel W où le dual coïncide localement avec UNE quadratique
rationnelle. Son espace affine de points critiques est rationnel et contient
l'optimum. Ses points rationnels sont denses : en choisir un assez proche
conserve ce voisinage et donne un vrai potentiel optimal rationnel, et pas
seulement la même valeur critique en dehors de la région active.

Fixer ce potentiel. Les marges et L_Bh=delta sont un système linéaire rationnel
réalisable avec B≥0 ; il admet une solution rationnelle. L'identité radiale
donne E=delta·h, donc cette solution est un couplage rationnel optimal. ∎

Si UN optimum global canonique est porté sur cette restriction, la proposition
établit sa rationalité globale. En particulier, elle s'applique à une face
arithmétique optimale quand les totaux moyens2fL+fH et fL+2fH sont tous deux
≤1, ou tous deux≥2. L'existence d'un optimum global dans cette face n'est
PAS supposée automatique. Le témoin CT.3 en fournit une vérification exacte
dans sa classe. Les faces centrales1/2marqué et les sorties de face restent
hors de cette proposition générale.

## 6. Certificats, essais et limites

Le constructeur build.py utilise seulement Fraction et des éliminations/LP
rationnels préexistants. Le checker check.py n'importe ni constructeur, ni
solveur, ni autre checker. Il reconstruit les56orbites des deux cas, leurs
2430cellules étiquetées, les marges séparées, l'équation inverse, toutes les
inégalités duales, les normalisations IG et deux arbres couvrants. Il vérifie
également les14colonnes de l'arête, son noyau, son rang4, sa projection dans U,
et les quatre noyaux extrêmes. Dix-huit mutations sont rejetées.

Les deux explorations FW,160itérations chacune, sont conservées avec leurs
bornes rationnelles finales et leurs hypothèses. Elles ne sont pas des preuves.
Un échec intermédiaire de projection est également conservé : une entrée
entière du solveur ancien provoquait une division flottante ; le checker a
rejeté les égalités projetées. Le constructeur final impose Fraction en entrée
et interdit tout float dans le certificat. La reproduction confirme aussi le
rejet de cette archive défectueuse ; aucun échec n'est transformé en théorème.

```bash
python3 -B experiments/round29_canonical/reproduce.py
```

La reproduction séquentielle régénère le certificat et le rapport aux octets
identiques, vérifie le manifeste et exécute le checker indépendant. Plafond
460secondes par commande ; les calculs nouveaux durent moins d'une seconde,
hors les deux explorations d'environ3,7secondes. Deux classes seulement ont
été étudiées, sans scan supplémentaire. Le problème de rationalité GLOBALE
à T3 reste ouvert au terme de ce lot ; les deux réductions tentantes réfutées
ci-dessus sont précisément celles des contrastes communs et du fan EP linéaire.
