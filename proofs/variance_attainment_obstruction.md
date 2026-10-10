# Une obstruction globale au raccourci scalaire, et sa constante exacte

10 octobre2026. Preuve analytique et certificat rationnel séparé, sans
formalisation compilée. Le programme d’énergie inverse est un outil connu
(attribution dans `../literature/round19.md`) ; aucune nouveauté établie.

## VO.1 — Énoncé et contrat

Conserver le contrat IG : UN encodeur et UN transducteur servent TOUTES
les préparations et politiques adaptatives ; seul l’encodeur lit le label.
Action avant observation i+u modulo n, cinq états persistants, temps
externe, aucune graine persistante extérieure. T=3,n=5q+2. M_q est le
minimum entier de la norme multilinéaire l3 et λ_q sa relaxation GH.
Le succès optimisé est s_q=M_q^(−3) et l’erreur TV vaut1−s_q.

**Théorème VO.** Sur toute la classe q≡4 modulo9,

    q³(M_q−λ_q) → C=11502/978125 > 324/27875.             (VO.1)

La valeur à droite est la borne AC au profil de norme minimale.
Ce profil est unique à symétries près. Ses deux sommes de cellule
adjacentes à zéro sont accessibles dans chaque couche et leur variance
minimale est réalisable sous toutes les contraintes de degrés. Pourtant
AUCUN B réalisant cette variance ne satisfait l’équation propre requise
pour atteindre AC. Le déficit scalaire exact vaut

    C−C_AC=29646/218121875 >0.                            (VO.2)

C’est une obstruction pour tout le polytope, pas seulement l’échec
d’un témoin. Elle ne dit pas que les minimiseurs d’énergie ont une variance
supérieure : notre réalisateur optimal a précisément la variance minimale.
Les déficits relatif et absolu de succès aux échelles q⁴ et q⁷ ont
coefficient3C. Les valeurs générales à q fini ne sont pas calculées.

## VO.2 — Tous les profils de norme minimale

Les états0,1,2 sont bas et3,4 hauts. k=1,h=1,l=3,c=9/25,
a(q)=4q−2,b(q)=q+4. Dans chaque mode,

    d*_L=2(4q−2)/9, d*_H=(4q−2)/6.

Pour q≡4 modulo9, leurs fractions valent1/9 et1/3. Écrire δ_L=z−1/9
et δ_H=w−1/3. Chaque mode a somme entière z0+z1+z2+w3+w4=1 ;
les totaux globaux valent Σz=1 et Σw=2. Alors, sur les15coordonnées,

    N=||δ||²=20/9+Σ_j j(j−1) ≥20/9.                    (VO.3)

L’égalité force tous les entiers à0 ou1 : un mode A a un seul bas
arrondi au plafond, et les deux autres modes B ont chacun un haut
arrondi au plafond. Les permutations de modes et d’états bas/hauts
ramènent tout minimum au profil

    A : (−1/9,−1/9,8/9,−1/3,−1/3),
    B : (−1/9,−1/9,−1/9,−1/3,2/3), deux fois.           (VO.4)

Un profil non minimal a N≥38/9, car j(j−1) est pair et non négatif.
Les degrés de B∈P sont (8/9,8/9,8/9,2/3,2/3) en couche1 et leurs
compléments à1 en couche2 ; les masses des couches valent4 et1.

Les fractions de somme sont5/9 et7/9, d’où

    D=4·(5/9)(4/9)+(7/9)(2/9)=94/81,
    C_AC=c²N²/[10(3N−D)]=324/27875.                    (VO.5)

La fonction AC est croissante pour N≥20/9. Au profil suivant elle vaut
29241/1456250, strictement supérieure à C de VO.1.

## VO.3 — Pourquoi aucun B de variance minimale n’est propre

Noter v le bas marqué du mode A, δ_v=8/9. Si v appartient à une cellule
centrale, ses sommes possibles sont

    couche1 : 4/9 ou13/9 ; couche2 : 2/9,11/9 ou20/9.

Atteindre D impose les sommes {−5/9,4/9} en couche1 et {−7/9,2/9}
en couche2. Donc les cellules contenant v ont forcément somme4/9
puis2/9. Les degrés de v étant8/9 et1/9,

    R_v=Σ_(e contenant v)B_e Σ_(u dans e)δ_u=34/81.

L’équation L_Bδ=(3−D/N)δ demanderait au contraire

    R_v=(D/N)δ_v=188/405,

alors que34/81=170/405. L’écart2/45 ne dépend d’aucun choix de B.
La condition propre est impossible sur toute cette face de variance.

## VO.4 — Réalisateur rationnel et inverse exact

Catégories d’états : A0={0,1}, A1={2}, A2={3,4} dans le mode A ;
B0={0,1,2}, B1={3}, B2={4} dans chacun des deux modes B.
Une orbite est décrite par la couche j, la catégorie A et la paire
NON ordonnée des catégories B. Distribuer uniformément dans ses cellules
chacune des masses suivantes ; toutes les autres masses sont nulles.

| j | A | Paire B | Masse |
|---|---|---|---|
| 2 | 2 | 0,2 | 2/3 |
| 1 | 2 | 0,0 | 4/3 |
| 2 | 1 | 1,1 | 1/9 |
| 1 | 1 | 0,1 | 8/9 |
| 2 | 0 | 1,1 | 2/9 |
| 1 | 0 | 0,2 | 4/3 |
| 1 | 0 | 0,1 | 4/9 |

Il y a63cellules positives. Les degrés par couche sont ceux de P et
la variance vaut94/81, comme vérifié en additionnant les contributions.
Poser h=H/626, où

    H_A=(−8,−8,226,−105,−105),
    H_B=(−35,−35,−35,−66,171), deux fois.

Chaque mode de h a somme nulle. Le calcul d’incidence exact donne

    L_(B*) h=δ,  δ·h=284/313.                           (VO.6)

Ainsi δ appartient à l’image, même sans hypothèse de connexité, et
Φ(B*,δ)=c²(δ·h)/10=11502/978125.

## VO.5 — Certificat dual sur TOUT le polytope

Les potentiels p_(j,v) ci-dessous sont divisés par626². Dans chaque
catégorie, un même potentiel s’applique à tous les sommets.

| Couche | A0 | A1 | A2 | B0 | B1 | B2 |
|---|---|---|---|---|---|---|
| 1 | 5054 | 154346 | 9800 | 0 | 0 | 70152 |
| 2 | 6728 | 170528 | 38666 | 0 | 0 | 84846 |

Pour chaque cellule centrale e de couche j, on a

    Σ_(v<w dans e)(h_v−h_w)² ≤ Σ_(v dans e) p_(j,v).    (VO.7)

Vérification complète par catégories : les13types possibles et leurs
écarts, multipliés par626², sont les suivants. Le nombre de hauts est
entièrement déterminé par ces catégories ; cette liste couvre donc les
90cellules centrales, y compris celles absentes de B*.

| j | A | Paire B | Écart dual |
|---|---|---|---|
| 2 | 2 | 0,2 | 0 |
| 2 | 2 | 0,1 | 31284 |
| 1 | 2 | 0,0 | 0 |
| 2 | 1 | 2,2 | 334170 |
| 2 | 1 | 1,2 | 110916 |
| 2 | 1 | 1,1 | 0 |
| 1 | 1 | 0,2 | 110916 |
| 1 | 1 | 0,1 | 0 |
| 2 | 0 | 2,2 | 112338 |
| 2 | 0 | 1,2 | 0 |
| 2 | 0 | 1,1 | 0 |
| 1 | 0 | 0,2 | 0 |
| 1 | 0 | 0,1 | 0 |

En multipliant VO.7 par tout B_e≥0 et en utilisant ses degrés imposés,

    Q_B(h) ≤ Σ_(j,v) p_(j,v) d_v^(j)(B)=284/313=δ·h.

IG.5 évalué en x=−(Tc/m)h donne donc pour TOUT B∈P,

    Φ(B,δ) ≥ c²/(2m) [2δ·h−Q_B(h)] ≥ C.                (VO.8)

L’égalité est réalisée par B* d’après VO.6. Les inégalités ponctuelles
finies justifient le résultat pour tous les poids réels, sans grille.
Cette forme de certificat relève de la c-optimalité connue ; le tableau
et son application à ce profil sont les objets spécifiques du labo.

## VO.6 — Réalisation entière et optima globaux

Graine q0=4 : en couche1, prendre quatre colonnes hautes au seul mode A,
puis cinq à chacun des modes B. Prescrire les degrés

    A : (3,3,4,2,2) ; B : (3,3,3,2,3).

En couche2, prendre trois paires AB1, trois AB2 et deux B1B2, avec degrés

    A : (1,1,0,3,3) ; B : (1,1,1,3,2).

Affecter les étiquettes bas et hauts indépendamment dans chaque mode
réalise ces degrés. Leurs sommes donnent les marges(4,4,4,5,5) et le
profil VO.4. La graine est explicitement archivée avec ses22labels.

Incrément H9 : couche1, douze singletons hauts pour chacun des3modes,
avec degrés(8,8,8,6,6) par mode ; couche2, chaque paire haute répétée
trois fois, avec degrés(1,1,1,3,3). Alors H9 a masse45 et marges9,
et ajoute exactement les degrés relaxés correspondant à q→q+9.
Les graines relevées q=4+9s ont toujours le même profil, notamment au-delà
du seuil30 de la définition D_s d’IG. La période uniforme d’IG est108,
mais H9 permet de traiter directement toute la classe modulo9.

Fixer ε>0 rationnel et B_ε=(1−ε)B*+εB0, où B0 vaut2/27 en couche1
et1/36 en couche2. Choisir D multiple de9 tel que DB_ε soit entier.
Pour q−4=uD+9t, 0≤9t<D, la famille A4+uDB_ε+tH9 est entière,
conserve le profil et converge après normalisation vers B_ε. IG fournit
la récupération à ε fixé ; faire ensuite ε↓0 donne limsup≤C.

Pour la liminf globale, ES/EL imposent éventuellement les couches,
les marges et une liste finie de profils à TOUS les minimiseurs. Ceux
de norme minimale sont couverts par VO.8 et les symétries. Tous les
autres ont la borne strictement supérieure indiquée après VO.5.
IG donne liminf≥C. Cela démontre VO.1 sans seuil explicite ES minimal.
Le même écart strict impose éventuellement le profil minimal à tous
les optima ; aucune classification des calendriers finis n’en découle.

## VO.7 — Vérification et portée

Le générateur `experiments/round19/build_obstruction.py` et le vérificateur
`certificates/variance_obstruction.py` sont distincts. Ce dernier recalcule
les15équations inverses, les90inégalités ponctuelles, les degrés, la
variance, la graine, H9 et864calendriers issus de trois régularisations.
Les expériences exploratoires, notamment les obstructions de Farkas,
sont conservées ; elles n’entrent pas comme prémisses dans VO.1.
