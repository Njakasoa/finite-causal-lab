# Revue contradictoire de la constante exacte FX et de QC

10 octobre 2026. Revue interne en français ; arithmétique rationnelle exacte.

**Conclusion : aucune erreur mathématique identifiée dans les versions
empreintées ci-dessous.** Les formules du candidat, l'inverse, les quatre
écarts du dual et les deux séparations strictes sont confirmés indépendamment
par comparaison de coefficients. L'exclusion des profils non minimaux et la
récupération entière sur toute la classe respectent leurs quantificateurs.
La borne universelle de degré du vérificateur est valide pour les identités
qu'il contrôle. L'appendice QC.5, y compris sa correction du cas d'égalité,
est cohérent. Cette revue n'est ni une formalisation compilée ni un audit
d'antériorité ; aucune nouveauté historique n'en est déduite.

## 1. Périmètre et reproductibilité

La portée opérationnelle de FX reste : un entier pair `r>=4` fixé, `T=3`,
`m=2r+1`, puis `q` tendant vers l'infini sur **toute** la classe
`q=q0 modulo P0`, où `q0=1+3r/2` et
`P0=3r(r+1)/gcd(r+2,6)`. Le polynôme `P(r)` n'est pas cette période.
Le contrat encodeur/transducteur, l'ordre action avant observation et les
mémoires sont ceux explicitement rappelés dans FX.1 et IG. Aucune
uniformité en `r`, valeur exacte à `q` fini ou classification de tous les
tenseurs optimaux n'est inférée.

Commandes exécutées avec Python standard, sans paquet supplémentaire :

```text
python3 -B certificates/forced_family_exact.py experiments/round20/symbolic_family_candidate.json
python3 -B experiments/round20_family/review_coefficients.py
python3 -B experiments/round20/audit_claude.py
```

Les trois contrôles passent. La deuxième commande est une CLI en lecture
seule ; `--full` imprime le détail des identités et des coefficients positifs.
Elle n'importe ni le constructeur, ni son module d'algèbre rationnelle, ni
le vérificateur principal. Elle reconstruit les formules publiées avec les
dénominateurs explicites `3r(r+1)J` et `6P`, puis compare tous les coefficients.
Le détail machine et les empreintes sont dans `exact_review.json`.

| Contrôle indépendant des coefficients | Nombre |
|---|---:|
| Masses des treize orbites | 13 |
| Coordonnées de `h`, multiplicités et profil | 18 |
| Degrés par couche et catégorie | 12 |
| Action de l'inverse par catégorie | 6 |
| Deux centrages et identité critique | 3 |
| Énergie fermée, norme et deux identités de variance | 4 |
| Potentiels du dual | 12 |
| Formule de `d` et treize écarts du dual | 14 |
| Énergie, constante et deux bornes scalaires archivées | 4 |
| **Total** | **86** |

Le degré maximal réellement rencontré dans ces comparaisons après produit
croisé est 17. Seize polynômes de signe reconstruits indépendamment ont des
coefficients non négatifs après `r=4+s` et un terme constant strictement
positif. Il s'agit de preuves algébriques de signes sur tout `r>=4`, sans
extrapolation depuis un échantillon.

## 2. Candidat, inverse et dual global

Les treize triplets de catégories couvrent toutes les cellules centrales.
L'orbite est décrite par la catégorie A et la paire non ordonnée B,C ; les
masses sont des masses totales d'orbites. Les neuf masses annoncées positives
le sont sur `r>=4`, et les quatre autres sont nulles. Les douze identités
de degrés contrôlent séparément les couches 1 et 2. L'uniformité à l'intérieur
des catégories et la symétrie B,C transforment les degrés agrégés en degrés
de chaque sommet : la faisabilité du candidat n'est pas une simple propriété
de sa projection à six coordonnées.

Le même argument de symétrie s'applique à l'action de `L` : les six identités
agrégées sont `K_i delta_i`, d'où `Lh=delta` à chaque sommet. Les deux
centrages placent `h` dans l'espace tangent pertinent. La condition d'image
est donc prouvée même si `L` a un noyau ; aucune inversion illégitime d'une
matrice singulière n'intervient. On obtient bien
`delta·h=A(r)/(6P(r))`.

La reconstruction directe des potentiels confirme les neuf écarts nuls et
les quatre autres écarts : `2d(2g+d)`, `2dg`, `2dg`, `2d²`, dans l'ordre du
tableau FX.4. Les signes `d>0` et `g>0` sont établis sur tout `r>=4`.
Les potentiels sont libres en signe, comme l'autorise le dual des contraintes
de degrés ; seuls les écarts cellule par cellule doivent être non négatifs.

Pour un concurrent quelconque, les degrés fixés donnent
`Q_B(h)<=sum d_v^(j) p_j,v=Q_B*(h)=E`. Cet argument utilise toutes les
cellules centrales et ne suppose ni symétrie du concurrent ni variance
minimale. Le test variationnel `x=h` fournit donc un minorant global sur
le polytope entier. Il est saturé par le candidat : l'optimalité énergétique
est globale pour le profil minimal, et non restreinte à une face.

## 3. Exclusion des autres profils

FC.3 donne l'unicité du profil minimal à symétries près et `N'>=N+2` pour
les autres profils entiers centraux. Les fractions des degrés, les masses
de couches et le plancher entier `D` restent ceux de la classe fixée ; on
ne change pas silencieusement ces données en changeant de profil.

La dérivée de `x²/(3x-D)` est
`x(3x-2D)/(3x-D)²`. Avec `G=3r(r+1)`, le numérateur de `3N-2D`, ramené au
dénominateur `G²`, vaut

```text
27r^4+91r^3+72r^2-12r-16.
```

Après `r=1+s`, ses coefficients sont `(162,513,507,199,27)` : la monotonie
requise est donc stricte pour `r>=4`, puis pour toutes les normes `N'>=N`.

Poser `Nn=9r²+4r-4`, `Dn=27r^4+13r³-36r²-12r+8`,
`E0n=3Nn G-Dn`, `N1n=Nn+2G`, `E1n=3N1n G-Dn`.
Les deux séparations de FX.3 se réduisent aux signes stricts de

```text
A E0n - 6P Nn²,
6P N1n² - A E1n.
```

Ces deux signes et les dénominateurs sont confirmés par leurs coefficients
après `r=4+s`. Le profil suivant coûte donc strictement plus que le candidat.
L'équilibre central et le caractère fini des profils des optima sont les
résultats antérieurs ES/EL et IG invoqués ici. L'écart strict permet de
raisonner par sous-suite et exclut tout profil non minimal pour `q` assez
grand ; il n'est pas nécessaire de connaître un seuil explicite.

## 4. Récupération entière sur toute la classe

La récupération distingue correctement les marges réelles, le profil entier
et les graines. Voici la recette explicite sous-jacente à FX.5. Fixer
d'abord `epsilon>0` rationnel et le mélange strictement positif
`B_epsilon=(1-epsilon)B*+epsilon B0`. Choisir un entier `D0` multiple de
`P0` tel que `D0 B_epsilon` soit entier. Écrire, pour tout `q` assez grand
dans la classe,

```text
q-q0 = u D0 + t P0,       0 <= t < D0/P0.
A_q = A_0 + t H_P0 + u D0 B_epsilon.
```

Les objets `A_0` et `H_P0` sont la graine et l'incrément entiers de FC.6.
Leurs marges donnent exactement `q` et les degrés du profil voulu ; ils
sont non négatifs. La partie `D0 B_epsilon` est également entière et non
négative. Il existe donc une réalisation entière dans chaque sous-classe,
et `A_q/q` tend vers `B_epsilon`.

L'ordre est `r` fixé, puis `epsilon` fixé, puis `q` infini, puis
`epsilon` tendant vers zéro. Le nombre de sous-classes modulo `D0` est fini.
La minoration IG, l'exclusion précédente et les récupérations sur ces
sous-classes donnent la limite sur toute la classe `q0 modulo P0`.
Aucun échange d'ordre des limites ni identité entre tenseur rationnel et
calendrier entier n'est requis. Le cas `r=2` reste exclu de la formule
intérieure ; les signes ne le permettent effectivement pas.

## 5. Justification du degré 352 et des 353 évaluations

Le vérificateur inclut dans son dénominateur commun toutes les fractions
archivées, leurs certificats de signe et les fractions élémentaires utilisées
pour `N,D,c`, `r`, `r+1`, `2r+1`, `1/(3r)`, `1/(3(r+1))`. Le produit des
dénominateurs moniques distincts définit un `Q` de degré `G=86`. Le degré
maximal des numérateurs remontés au dénominateur `Q` est `H=87`. En
particulier `H>=G`, propriété nécessaire à la majoration annoncée.

Pour un produit de `k<=4` fractions, son numérateur après multiplication
par `Q^4` a degré au plus `kH+(4-k)G<=4H`. Un facteur polynomial explicite
de degré au plus 4 conduit donc à `4H+4=352`.

L'inspection des expressions du vérificateur respecte ce comptage :
contraintes de degrés et action de l'inverse au plus deux facteurs
rationnels ; complémentarité au plus trois ; énergie et norme au plus
trois ; constantes et comparaisons scalaires au plus quatre. Les
`Omega_j` ont le dénominateur élémentaire `3r(r+1)` déjà inclus. L'identité
fermée de l'énergie est celle qui emploie un facteur polynomial explicite
de degré 4. Aucun calcul d'inverse rationnel non archivé n'est caché dans
ces identités.

La boucle `range(4,degree_bound+5)` vérifie les 353 entiers distincts
`4,...,356`. Les dénominateurs sont strictement positifs en ces points,
comme sur tout `r>=4`. Le théorème des racines établit alors les identités
universelles après élimination des dénominateurs. Ce raisonnement serait
invalide sans le comptage préalable ; celui-ci est ici contrôlé.
La positivité n'est pas déduite de ces évaluations : elle est contrôlée
séparément par coefficients translatés. Le second programme ajoute une
vérification directe des coefficients, sans utiliser ce théorème de degré.

## 6. Revue de QC, y compris l'appendice réciproque

L'identité de défaut QC.1 admet les matrices singulières sous la condition
d'image et traite séparément l'énergie infinie. La minimisation scalaire
de QC.2 donne les deux branches indiquées, y compris `a<=0`. Le critère
d'incidence QC.3 est global : l'intégralité et la non-négativité de
`S_e-beta_j` sont exigées sur toutes les cellules incidentes, et non
seulement sur un support minimal. Le facteur `1/2` vient de
`u<=u(u+1)/2` pour `u` entier non négatif. Les dégénérescences de `beta` et
`kappa` ne sont pas absorbées dans une division.

Pour QC.5, le test `x=alpha(delta-r/Lambda)` donne bien le dénominateur
`E0=Lambda N-V-rho/Lambda`. L'inégalité spectrale donne
`E0>=N ell²/Lambda`, et son annulation force l'énergie infinie. Lorsque
`rho>0`, une égalité `r·Lr=Lambda rho` impliquerait `Lr=Lambda r`, puis
`rho=delta·Lr=Lambda delta·r=0`. Le cas d'égalité impossible de la réponse
Claude brute est donc effectivement corrigé. La convexité de
`Psi=z+rho/T` et la formule réciproque QC.9 sont compatibles avec les
cas singuliers et avec un dénominateur nul.

La paramétrisation VO à cinq variables couvre les masses agrégées de tout
tenseur, y compris non symétrique. Ses variables sont des masses d'orbites
réelles et sont non négatives ; les autres masses sont imposées par les
degrés. Cauchy–Schwarz par catégorie donne `rho>=Q`. Le gradient positif
de `z+Q/3` en zéro suffit alors sur tout l'orthant non négatif contenant
le domaine faisable. Le recalcul de `audit_claude.py` confirme

```text
mu=127/3645,
gradient=(82/45,22/81,988/405,848/405,2464/405),
Phi>=5832/498575,
écart à la borne scalaire=41148/555911125.
```

Le titre de l'ancien paragraphe de portée est bien « Remarque sur la
portée » ; QC.5 désigne maintenant uniquement l'appendice réciproque.

## 7. Empreintes finales des preuves

```text
FX  f2ed51c12e23ecb24707ea9b69bca7f659dabe300dba72ac795a3da3b2f9a808
QC  c6d758496af412bdebb8bb5c3046fc62d7acea2490fa58bf935457584c4248e1
FC  f8e521e2e392bc479514595e66c9e56df3dbc94b07e9a342ad47d5ca9a07b837
```

Les empreintes du constructeur, du certificat, des deux vérificateurs et
du recalcul QC figurent dans le JSON associé. Aucun de ces fichiers sources
n'a été modifié pendant cette revue.
