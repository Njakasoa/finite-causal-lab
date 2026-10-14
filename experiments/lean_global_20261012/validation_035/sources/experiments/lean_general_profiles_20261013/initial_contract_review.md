# Revue initiale du contrat — FCL-073 et FCL-075

Date : 13 octobre 2026. Cette note fixe les quantificateurs et les frontières de portée pour les contre-revues. Elle ne constitue ni une nouvelle preuve analytique, ni une formalisation compilée de FCL-073/FCL-075, ni un audit d’antériorité.

## Référence gelée et appel Claude

Le `baseline.json` pointe sur G033 avec l’empreinte `91c5dea84840bcb18efb7fe1863b9085ba01b64f454bcc1c2b6c8ac69c10d96b`, qui correspond au fichier `validation_033/verification.json`. Les 638 empreintes de sources du certificat concordent avec `previous_inputs=638`. G033 reprend 345 modules et en recompile 19, soit 364 au total; il audite 2348 déclarations, dont 167 nouvelles. Les 16 empreintes d’artefacts du baseline correspondent aux fichiers présents. Le registre `registry_before.json` est identique octet pour octet à `reports/claims.json` (262 affirmations et 35 vérifications formelles). G033 confirme la conservation des manuscrits 0.2–0.8. Le statut `goal_created=false` dans le baseline décrit le refus historique de création; `goal_activation.json` consigne le goal actif et ne doit pas être remplacé par ce constat antérieur.

La consultation conservée sous `experiments/claude_general_ig_20261013_128k/` est en cours : `run.json` indique le PID 138688 et le délai 2700 s. `command.json` spécifie Claude Opus 5.5, effort High, plafond 128000 jetons et outils désactivés. Les six documents du manifeste passent tous leurs contrôles d’octets et de SHA-256; ils totalisent 82704 octets. Le prompt transmis fait 86425 octets et son empreinte correspond à `run.json`. Le processus était vivant à la vérification. Aucun second appel n’a été lancé.

## FCL-073 — quantificateurs et quatre conclusions séparées

Fixer d’abord des entiers `m,T≥2` et `1≤r<m`, puis faire tendre `q` vers l’infini avec `n=mq+r`. Les seuils et constantes peuvent dépendre de `(m,T,r)`; aucune uniformité en ces paramètres ni en horizon croissant n’est revendiquée. Le domaine entier est celui de tous les tenseurs naturels non négatifs `A` de format `[m]^T` et de masse `n`; `M_q` est leur minimum de la vraie norme multilinéaire `ν(A)`. `λ_q` désigne le minimum relaxé GH correspondant avec marges naturelles. Les résultats « tous minimiseurs » quantifient sur chaque minimiseur du domaine entier complet, et ne partent pas d’une hypothèse de balance, de support, de symétrie ou de connexité.

Après le seuil structurel de FCL-072, chaque minimiseur a, dans chaque mode, `m−r` marges `q` et `r` marges `q+1`. Les choix haut/bas sont indépendants entre modes. Avec `k=⌊Tr/m⌋`, le support est dans les couches `k,k+1`, de masses `a,b`. Pour chaque sommet `v`, la déviation centrée de la couche basse est

`δ_v = d_v^(k)(A) − d_v^*(q)`,

où `d_v^*(q)=(T−k)a/(T(m−r))` pour un sommet bas et `ka/(Tr)` pour un sommet haut. Sous les marges et le support exacts, la déviation de la couche haute est `−δ_v`. Le résultat de portée annoncé est : il existe une borne `D(m,T,r)` telle que chaque minimiseur, après ces choix d’orientation, vérifie `|δ_v|≤D`; les `δ_v` vivent dans un réseau à dénominateur fixe. Il en résulte un ensemble fini de **tables de profils centrés**, indépendant de `q`. Cela ne borne pas le nombre de tenseurs réalisant un profil, ne classe pas leurs normes à l’intérieur d’un profil et ne dit pas que chaque table abstraite de la boîte finie est réalisable.

Quatre énoncés doivent rester distincts.

1. **Profils.** La borne de chaque déviation doit provenir d’un argument valable pour tous les minimiseurs, une fois le seuil structurel établi. La finitude arithmétique conditionnelle à une borne `D` ne fournit pas à elle seule ce `D`.
2. **Expansion scalaire.** Pour `p=r/m`, `β=Tr/m−⌊Tr/m⌋`, `g=Tp(1−p)` et `V=T²p(1−p)−β(1−β)>0`, l’énoncé analytique est `M_q=q+p+g²/(2Vq)+O(q⁻²)` à paramètres fixés. C’est un développement asymptotique, pas une formule exacte à `q` fini ni une constante uniforme en `(m,T,r)`.
3. **Déficits de succès.** En posant `s_q=M_q^(−T)`, le contrôle `0≤M_q−λ_q≤Cq⁻³` et `λ_q∼q` donne `0≤λ_q^(−T)−s_q=O(q^(−(T+4)))` et `0≤1−s_q/λ_q^(−T)=O(q⁻⁴)`. Ces ordres sont des majorants; ils ne déterminent pas le coefficient principal général. Les probabilités réelles optimales sont permises; les choix rationnels peuvent les approcher, sans assertion d’atteinte rationnelle.
4. **Pont opérationnel.** Une préparation est un label `i` dans une loi arbitraire; un même encodeur voit `i` une seule fois à l’initialisation et choisit un état parmi `m`. Un même transducteur `Q` sert toutes les lois et toutes les politiques modulaires adaptatives; l’interface utilise `i+u mod n`, l’action précède l’observation, et l’objectif porte sur le transcript complet. Les `m` états comptent toute information persistante avant/après émission, y compris la mémoire privée qui influencerait les tours futurs; le temps est externe et aucune graine persistante gratuite ne reste hors de ces états. Le succès est le minimax robuste sur les préparations et politiques autorisées. Le passage à `ν(A)^(−T)` est celui de la forme normale/FCL-031 sous ce contrat, pas une conclusion pour tout encodage rationnel choisi arbitrairement.

## FCL-075 — limite par classe, énergie étendue et récupération

Fixer encore `m,T,r` avant `q`. Les couches `E_k,E_(k+1)` et les degrés limites `u_v,1−u_v` définissent un polytope rationnel compact

`P={B≥0 : supp(B)⊆E_k∪E_(k+1), d_v^(k)(B)=u_v, d_v^(k+1)(B)=1−u_v pour tout v}`.

Les degrés sont imposés couche par couche; les seules marges totales ne suffisent pas. Si `l=m−r`, `h=Tr−km` et `M_j=|E_j|`, le point `B₀` symétrique met `m−h` sur chaque cellule de `E_k` de façon uniforme, et `h` sur chaque cellule de `E_(k+1)` de façon uniforme. Une période suffisante explicite est

`P₀=lcm(M_k/gcd(M_k,m−h), M_(k+1)/gcd(M_(k+1),h))`,

de sorte que `H=P₀B₀` est entier et que les degrés `P₀u_v` sont entiers. Cette période n’est pas annoncée minimale. Poser aussi `L=lcm(T(m−r),Tr)`, `c=g/V>0` et `R=2mT(C+1)/c²`, où `C` est le majorant de FCL-071/072. Alors `D_s` est défini par `δ∈(1/L)ℤ^(mT)`, `||δ||²≤R`, et l’existence d’un `q₀≥2mT`, `q₀≡s (mod P₀)`, avec un tenseur entier central `A₀` de marges `q₀/q₀+1` et de profil `δ`. La condition de graine est une faisabilité entière après effacement des dénominateurs, pas un critère spectral.

Pour chaque résidu `s mod P₀`, `D_s` est la liste finie des profils centrés dans le réseau fixe, dans la boule explicite donnée par le majorant `C/q³`, qui ont un témoin entier `A₀` à un indice `q₀≡s`. La quantification porte donc sur tous les profils **retenus et réalisables par une graine**; elle ne prétend pas recenser toute déviation entière possible, ni fournir un algorithme rapide d’énumération. Chaque `δ∈D_s` admet une récupération à tous les indices assez grands de sa classe par `A_q=A₀+tH+jDB` pour des dénominateurs convenables.

Sur `U={x : Σ_i x_(t,i)=0 pour tout mode t}`, le Laplacien est défini par `xᵀL_Bx=Σ_e B_e Σ_(v<w∈e)(x_v−x_w)²`. La définition première de l’énergie est le supremum

`Φ(B,δ)=sup_(x∈U){−c δ·x/T − m xᵀL_Bx/(2T²)}`.

Elle vaut `+∞` si `δ` ne s’annule pas sur le noyau de `L_B|U` (équivalemment, si `δ` n’appartient pas à son image); sinon elle vaut `c² δᵀ(L_B|U)^†δ/(2m)`. Il faut conserver la définition par supremum dans les cas singuliers; une formule avec inverse ordinaire ou une hypothèse de connexité initiale changerait le domaine.

L’énoncé intégral est, pour chaque `s`, le long de tous les `q→∞` de cette classe,

`q³(M_q−λ_q) → C_s = min_(δ∈D_s) min_(B∈P) Φ(B,δ)`.

La preuve doit couvrir à la fois la borne inférieure extraite de suites de vrais minimiseurs et la borne supérieure par récupération sur toute la classe. Pour la borne inférieure, toute limite `B`, même déconnectée, reste admissible; si `Φ=+∞`, le liminf correspondant est infini. On ne peut en déduire l’égalité locale pour chaque famille de tenseurs à limite déconnectée, même lorsque `Φ` est fini. Pour la borne supérieure, la régularisation `B_ε=(1−ε)B+εB₀` puis une approximation rationnelle intérieure permettent la récupération; l’ordre est de fixer `ε`, faire tendre `q` dans la classe, puis prendre l’infimum en `ε`, sans échange de limites. `C_s=0` dans les classes où le critère entier GH est réalisable et `C_s>0` dans les classes obstructives. La limite sans restriction de classe, la minimalité de `P₀` et l’unicité des optimiseurs ne sont pas revendiquées. Le succès donne les deux limites de déficit dans les classes obstructives, avec valeur `T C_s`.

## Portée Lean des modules examinés et risques de fausse clôture

Les sources relues dans cette contre-revue sont identifiées par leurs empreintes SHA-256 :

| Module | SHA-256 | Portée effectivement visible dans les énoncés |
|---|---|---|
| `GeneralTensorCenteredProfileLattice.lean` | `9a9f31f23d52df23063f04a43800d709948f0adfd95f3a9a9731928c26abefca` | Numérateur entier exact et échelle fixe `T*r*(m−r)` des écarts de couche; identité couche haute = opposée sous support deux couches et marges exactes; somme nulle sous cardinal haut `r` et masse GH basse. |
| `GeneralTensorFiniteLayerProfiles.lean` | `d2c0c51ff9e75bd46c2d330f27da245798fd2f32fe9d03eebf190b11cd39a082` | Finitude d’un ensemble de tables de profils pour un `D` fourni; appartenance d’une table réelle issue d’un tenseur seulement sous l’hypothèse explicite `hbound`. Ce n’est pas un résultat sur le nombre de tenseurs. |
| `GeneralTensorScalarParameters.lean` | `741b1895f0e215705d5bf57b6cb4c83bbd2d396830c6b3791bbb4014c4aeafb5` | `V>0`, formule entière de `V`, identité de `g` et paramètres `c=g/V`; valeurs D6 `V=2`, `g=45/64`, `c=45/128`, `g²/(2V)=2025/16384`. Le module dit explicitement que ces identifications ne prouvent pas les limites asymptotiques. |

Ces sources sont postérieures à G033 et ne figurent pas dans ses 638 empreintes. Elles devront être présentes dans le prochain certificat avant d’être annoncées comme un jalon compilé. Elles ne démontrent pas, à elles seules, la dérivation de `D(m,T,r)` à partir du gradient/taylor, son application à tous les minimiseurs, l’expansion de `M_q`, les déficits opérationnels, ni les deux bornes de FCL-075. La correspondance de paramètres D6 n’est pas la limite IG sur `q≡7 mod 45`; cette dernière ne doit pas être étendue à tous `m,T,r` par simple substitution des paramètres.

Pour la clôture de portée, les points décisifs à contrôler dans les prochains wrappers sont donc : (i) `high` est dérivé des vrais minimiseurs avec exactement `r` indices par mode; (ii) support, marges et masse GH de couche requis par les lemmes sont effectivement établis; (iii) le `D` est uniforme en `q` et en tous les minimiseurs pour paramètres fixés; (iv) les tables finies ne sont pas confondues avec les tenseurs qui les réalisent; (v) pour IG, les profils de `D_s` ont des graines dans chaque classe, la singularité `+∞` reste traitée, et la récupération justifie la borne supérieure sur tous les indices de la classe. Les propositions nouvelles restent soumises à revue de source primaire et à formalisation Lean compilée indépendante; l’antériorité demeure non établie.
