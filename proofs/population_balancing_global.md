# Équilibrage global des profils par convexité des populations

Boucle28. Lemme MB proposé par ClaudeOpus5.5High ; extension globale PB
par root, contre-vérifiée par Sol6.1Max. Preuve analytique, pas de compilation
formelle. Nouveauté historique et portée majeure à auditer séparément.

## 1. Contrat et théorème

Garder IG et CP, sans changer les mémoires ni quantificateurs : UN encodeur
et transducteur communs à toutes préparations et politiques adaptatives,
label seulement initial, action avant observation, m états persistants,
horloge externe et aucune graine extérieure. Fixer m,T≥2,0<r<m et q dans
une classe CP, puis q tend vers l'infini. Poser l=m−r,k=floor(Tr/m),
h=Tr−km, a=(m−h)q+r(k+1−T), fL={dL*},fH={dH*}. Les marges de CHAQUE
couche k,k+1 sont fixées. Les degrés d* et leurs fractions sont ceux d'IG.

Écarter seulement T2,r=m/2 quand la positivité de B0 est utilisée ; son
coefficient global vaut déjà zéro. Le cas de fractions nulles est direct.
Définir K=l fL+r fH entier et J=Tr fH entier. Écrire J=T b+e avec
0≤e<T. Le profil canonique delta_bal possède :

- e modes avec b+1 hauts marqués, T−e modes avec b hauts marqués ;
- dans un mode avec j hauts marqués, K−j bas marqués ;
- charge1−f_type sur les marqués et −f_type sur les autres.

Ces nombres sont valides : b ou b+1 appartiennent à[0,r], et les nombres
bas sont floor(l fL) ou ceil(l fL), donc appartiennent à[0,l]. Les catégories
vides et un groupe de modes vide sont simplement omis.

**Théorème PB.** Le profil delta_bal est CP admissible éventuellement et

    min_(delta CP) min_(B∈P) E_B(delta)
       = min_(B∈P) E_B(delta_bal).                         (PB.1)

Ainsi UN profil globalement optimal a norme
N0=T[l fL(1−fL)+r fH(1−fH)], et ses comptes hauts sont aussi égaux que
possible entre les modes. La constante IG est c²/(2m) fois le membre de
droite. Il n'y a plus de minimisation discrète sur une liste de profils.

Le théorème ne dit pas que tous les autres profils sont strictement moins
bons, que le couplage optimal a variance minimale, ni que sa valeur est
rationnelle quand rfH n'est pas entier. Il ne classe pas les optima à q fini.

## 2. Populations et énergie : extension convexe exacte

Fixer une liste FINIE de catégories tau=(côté,charge delta_tau) contenant
les charges du profil étudié. Les charges d'un même côté ont la forme
entier−f_type. Une population n_(t,tau) compte les sommets correspondants
dans le mode t. Pour l'extension, permettre des populations rationnelles
non négatives, en gardant r hauts, l bas et une somme de charges nulle par
mode, ainsi que le total haut centré nul sur tous les modes.

Un tenseur de catégories beta porte sur les T-uplets de catégories dont
le nombre de côtés hauts vaut k ou k+1. Dans la couche j, imposer

    Σ_(e:e_t=tau,e∈E_j) beta_e = n_(t,tau) u_(type(tau),j).  (PB.2)

Les u sont ceux d'IG, indépendants de la charge et invariants par dilation
(m,r)→(sm,sr). Pour les potentiels x_(t,tau), définir

    Psi(beta,n,x)
     = Σ_(t,tau) n_(t,tau)(2 delta_tau x_(t,tau)−T x_(t,tau)²)
       + Σ_e beta_e (Σ_t x_(t,e_t))²,
    G(beta,n)=sup_x Psi(beta,n,x),
    Fhat(n)=inf_(beta satisfaisant PB.2) G(beta,n).          (PB.3)

On peut utiliser TOUS les potentiels, sans contrainte explicite U. Pour
une population entière, le profil est dans U, L préserve U et U orthogonal,
et sa forme est positive semi-définie ; les autres composantes ne peuvent
améliorer le dual. Les potentiels de catégories absentes ne contribuent pas.

Pour n entière, Fhat(n) est EXACTEMENT F_m(delta). D'un couplage étiqueté,
restreindre les potentiels aux catégories puis agréger donne le sens≤.
Réciproquement, désagréger beta en mettant

    B_e=beta_(cat(e))/Π_t n_(t,cat(e_t))

sur chaque cellule étiquetée de catégories non vides. Les marges de chaque
couche sont celles d'IG. Ce couplage est invariant sous les permutations
internes de catégories. Par concavité du dual, moyenner le potentiel sur
ce groupe ne diminue pas sa valeur ; son maximum est exactement PB.3.
Ceci donne le sens≥, y compris les valeurs étendues.

Pour chaque x fixé, Psi est AFFINE en(beta,n). Donc G est conjointement
convexe. Le domaine PB.2 est convexe et linéaire en(beta,n) ; l'infimum
partiel Fhat est convexe en n. Il est aussi positivement homogène de degré1.
Il est invariant sous les permutations des MODES. Par conséquent, si D
est bistochastique rationnelle,

    Fhat(D n)≤Fhat(n).                                    (PB.4)

On peut utiliser Birkhoff, ou composer des mélanges explicites entre deux
lignes. Il s'agit de convexité des POPULATIONS à charges fixées, distincte
de la convexité en delta ; elle ne prétend pas placer un autre profil
binaire dans l'orbitope d'un profil étiqueté donné.

## 3. Rendre les sommes hautes aussi égales que possible

Pour un profil CP arbitraire, choisir un q assez grand réalisant ses degrés.
Noter H_t la somme ENTIÈRE des degrés hauts de couche inférieure dans le
mode t. On a ΣH_t=ka et somme basse du mode=a−H_t. Une population n
satisfait H_t=Σ_(tau haut) n_(t,tau)(dH*+delta_tau).

Si H_s−H_t≥2, mélanger les deux lignes de populations par theta=1/(H_s−H_t) :

    n'_s=(1−theta)n_s+theta n_t,
    n'_t=theta n_s+(1−theta)n_t.                            (PB.5)

Les sommes hautes deviennent H_s−1 et H_t+1, toujours entières. PB.4
assure Fhat(n')≤Fhat(n). La somme ΣH_t² diminue strictement. Répéter un
nombre FINI de fois donne une matrice D rationnelle bistochastique telle
que les sommes hautes H'_t de nbar=Dn sont floor(ka/T) ou ceil(ka/T).
Les populations nbar peuvent être fractionnaires ; on ne les déclare pas
réalisables dans le système d'origine.

## 4. Dilation, équilibrage des blocs et retour exact

Choisir s entier qui efface tous les dénominateurs de nbar. Dans le système
(sm,sr), les populations s nbar sont entières. Les degrés relaxés et les
pentes u sont inchangés (RP §2). Les valeurs de charges sont encore des
entiers moins d*, et les anciennes bornes de degrés sont préservées, car
aucune nouvelle valeur n'a été introduite. Les conditions CP sont donc
satisfaites ; la faisabilité de PB.2 résulte aussi directement du mélange.
L'homogénéité et l'agrégation donnent

    F_sm(delta_(s nbar))=s Fhat(nbar)≤s F_m(delta).          (PB.6)

Dans CHAQUE bloc de ce clone, BR équilibre les degrés sans augmenter F.
La moyenne haute du mode t vaut H'_t/r ; la basse vaut (a−H'_t)/l.
Puisque H'_t et a−H'_t sont ENTIERS, les nombres de degrés supérieurs et
inférieurs résultants sont s fois des entiers : par exemple le nombre
haut supérieur vaut s[H'_t−r floor(H'_t/r)]. Le profil équilibré du clone
est donc exactement, à permutations internes près, la répétition J_s eta
d'un profil eta du système d'origine. RP.4, valable pour TOUT profil et
pas seulement un profil identique, implique

    s F_m(eta)=F_sm(J_s eta)≤s F_m(delta).                  (PB.7)

Ce retour est justifié par les sommes H'_t entières ; il ne requiert PAS
rfH entier. L'état auxiliaire dilaté n'est pas une ressource cachée : il
sert à comparer les valeurs mathématiques avant de revenir exactement
aux m états du problème d'origine.

## 5. Identification de eta au profil canonique minimal

Écrire H'_t=r floor(dH*)+j_t. Comme H'_t vaut floor(r dH*) ou ceil(r dH*),
on a j_t∈{floor(rfH),ceil(rfH)}⊂[0,r]. L'équilibrage des r degrés hauts
utilise donc seulement floor(dH*) et ceil(dH*), avec j_t marqués.

Puis a=l floor(dL*)+r floor(dH*)+K, donc les nombres bas marqués valent
K−j_t∈{floor(lfL),ceil(lfL)}⊂[0,l]. Les degrés bas sont également les
voisins de dL*. Enfin Σj_t=Tr fH ; il y a exactement e modes supérieurs.
Ainsi eta=delta_bal à permutations près, et sa norme vaut N0.

CP garantit sa réalisation éventuelle, y compris les bornes persistantes :
choisir q réalisant le profil source. Le mélange et la dilation conservent
ses valeurs de degrés dans l'intervalle entier [0,q+sigma] de chaque type ;
BR reste dans cet intervalle, et le quotient ne change aucune valeur.
Les bornes CP.4 restent donc satisfaites, sans supposer que u=1 force des
charges nulles. La même conclusion vaut pour tous les q assez grands de
la classe, puisque les bornes non persistantes finissent par être satisfaites. PB.7 compare TOUS les concurrents, pas seulement
les profils d'une recherche bornée. Pour la liste D_s d'IG, le profil
canonique a norme au plus celle d'un concurrent de D_s et est CP réalisable ;
il y appartient donc aussi. IG fournit alors PB.1 et la constante annoncée.

## 6. Conséquences et limites

- RP devient le cas rfH entier, où les deux groupes se confondent. EP donne
  alors un optimum GLOBAL rationnel pour tout horizon.
- En général, un seul profil canonique, avec au plus DEUX groupes de modes
  et QUATRE catégories par groupe, suffit. Sa valeur peut rester inconnue.
- Les contre-exemples de variance, d'orbitope et de profils irrationnels
  restent vrais ; aucun n'affirmait une valeur globale exigeant N>N0.
- Une stricte séparation de tous les profils non canoniques est une autre
  question. PB donne une existence, et ne la transforme pas en unicité.

La proposition Claude disait ne pas décider N0 parce qu'elle conservait
la norme en mélangeant les populations. Les étapes4–5 ajoutent BR après
dilation puis un retour exact ; elles sont la différence décisive avec
cette proposition. La rédaction finale a été contre-relue séparément.
