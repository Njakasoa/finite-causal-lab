# Faisceaux rationnels et quadriques : outils auxiliaires77

Ces arguments concernent des objets mathématiques génériques. Ils ne prouvent
ni la faisabilité d'un support IG ni la rationalité d'un optimum causal.
Ils distinguent preuve analytique et vérification exacte d'exemples. Aucune
formalisation compilée ou priorité historique nouvelle n'est annoncée.

## 1. Faisceau positif sur un intervalle non dégénéré

Soient A,D symétriques rationnelles, a<b rationnels, M(t)=A+tD positive
semi-définie sur [a,b], et c rationnel. Pour a<t<b,

    ker M(t) = ker M(a) ∩ ker M(b) = ker A ∩ ker D = K.

En effet, une combinaison strictement positive des deux formes positives ne
peut s'annuler que si chacune s'annule ; pour une matrice positive, la nullité
de la forme implique celle du vecteur image. K est un sous-espace rationnel.
Choisir une base rationnelle W de K orthogonal. Le quotient
H(t)=WᵀM(t)W est défini positif dans l'intérieur. D annihile K ; son rang k
est donc celui de E=WᵀDW. Le système M(t)v=c est soluble dans l'intérieur
si et seulement si c est orthogonal à K. Dans ce cas les solutions sont
W H(t)⁻¹ Wᵀc + K ; leur énergie cᵀv est commune.

Poser d=Wᵀc, u=H(t)⁻¹d et f=dᵀH(t)⁻¹d. Différenciation :

    f' = −uᵀEu ; f'' = 2(Eu)ᵀH(t)⁻¹(Eu) ≥ 0.

Si Eu(t0)=0 en un point, H(t)u(t0)=d pour tout t : u et f sont constants.
Sinon f''>0 partout et il existe au plus un point critique intérieur,
nécessairement simple comme zéro du numérateur de f'. La branche plate a
une solution rationnelle constante, obtenue en prenant t0 rationnel.

Une base rationnelle séparant ker E donne
H congruente à [[B11+tE1,B12],[B21,B22]], où E1 est inversible de taille k
et B22 est définie positive, constante. Schur donne

    f = C + hᵀ(B+tE1)⁻¹h,
    p = det(B+tE1), deg p=k,
    n = hᵀadj(B+tE1)h, deg n≤k−1.

Le numérateur n'p−np' a degré ≤2k−2. Pour k≥2, un point critique isolé
est donc algébrique de degré ≤2k−2. k=0 donne une branche constante ;
k=1 donne soit une branche constante, soit aucune racine critique.
Cette borne n'affirme aucune optimalité pour k≥3.

## 2. Extrémités : énergie et vecteur sont distincts

Après quotient par K, séparer image et noyau additionnel de M(a). Pour
s=t−a>0 une congruence rationnelle donne

    H(a+s) = [[R+sE, sF],[sFᵀ, sG]], R>0, G>0.

Le signe de G vient de la positivité intérieure : si une direction du noyau
en a avait forme D nulle, elle appartiendrait aussi à K. Pour d=(b,e),
l'élimination donne, avec L=E−FG⁻¹Fᵀ et h=b−FG⁻¹e,

    u_R = (R+sL)⁻¹h,
    u_K = G⁻¹(e/s−Fᵀu_R),
    f = eᵀG⁻¹e/s + hᵀ(R+sL)⁻¹h.

La limite est finie si et seulement si e=0, c'est-à-dire si c est orthogonal
au noyau complet de M(a). Sa valeur est alors cᵀM(a)†c. Le vecteur limite
est une solution en a qui satisfait en plus Dv orthogonal à ker M(a) ; il
peut différer du vecteur de norme minimale. Si e≠0, l'énergie diverge vers
+∞ avec un pôle simple. À droite remplacer D par −D : sa restriction au
noyau additionnel est négative définie. Les blocs vides sont admis.

Exemple exact : M(t)=[[1,t],[t,t]], t∈[0,1], c=(1,0).
M(t)⁻¹c=(1,−1)/(1−t), limite (1,−1), mais M(0)†c=(1,0).
Les deux énergies valent1 à la limite. Pour c=(0,1), f=1/[t(1−t)] diverge.
Si l'intervalle est réduit à un point, ces conclusions ne suivent plus :
M(t)=[[1,t],[t,0]] est positive uniquement en0, tandis que pour c=(1,0)
l'énergie sur t≠0 vaut0 et la valeur en0 vaut1. Cet exemple est conservé
comme garde-fou ; aucune inversion n'est faite en un point singulier.

## 3. Une quadrique rationnelle et un polyèdre mixte

Soit q(x)=xᵀHx+2gᵀx+h rationnelle, H symétrique quelconque, et P défini
par un nombre fini d'égalités et d'inégalités affines rationnelles, strictes
ou larges. Si P contient un zéro réel x*, il contient un zéro dont toutes
les coordonnées appartiennent au même corps réel de degré au plus2.
La positivité de H n'est pas nécessaire.

Preuve. Ajouter aux égalités celles des inégalités larges actives en x*.
Le sous-espace affine F obtenu est rationnel et contient x*. Une boule
relative autour de x* dans F satisfait toutes les autres inégalités avec
marge stricte. Un paramétrage rationnel F=b+Bu identifie la restriction de
q à une quadrique rationnelle qF(u), avec un zéro u*.

Si w=gradient qF(u*) est non nul, les deux points u*±εw sont dans la boule
pour ε>0 suffisamment petit et qF(u*±εw)=±ε||w||²+O(ε²). Les deux signes
se trouvent donc sur deux ouverts non vides de la boule. Choisir un point
rationnel dans chacun. Leur segment reste dans la boule et le polynôme
univarié obtenu par restriction à ce segment a des coefficients rationnels,
degré au plus2 et des signes opposés aux extrémités. Il possède une racine
réelle entre elles. Toutes les coordonnées finales sont affines rationnelles
en cette seule racine, donc dans un même corps réel de degré au plus2.

Si le gradient restreint est nul en u*, écrire qF=uᵀJu+2kᵀu+d.
Le système Ju=−k est rationnel et soluble. Ses solutions rationnelles sont
denses dans son espace affine réel. Sur cet espace qF est constante : une
différence z est dans ker J et kᵀz=−uᵀJz=0. Sa constante vaut qF(u*)=0.
Une solution rationnelle suffisamment proche de u* respecte donc les mêmes
marges. La dimension zéro et la restriction identiquement nulle sont incluses.

Certificat fini possible, sans borne annoncée de complexité : énumérer des
paramétrages de faces rationnelles et des lignes rationnelles, résoudre les
polynômes de degré≤2 puis vérifier exactement les contraintes dans le corps
obtenu ; parallèlement énumérer les solutions rationnelles des systèmes
critiques affines. La preuve assure qu'une branche réussit si un zéro réel
existe. Ce procédé est une recherche semi-décidante de témoins, pas ici un
algorithme complet de décision d'infaisabilité. La rationalité seule échoue
déjà pour q=x²−2 et P={x>0}. Une quadrique indéfinie x²−y²−2 avec y=0 et
x>0 donne le même besoin de degré2. Plusieurs quadriques simultanées ne
sont pas couvertes.

## 4. Sources et portée

Lecture ciblée de Boyd–Vandenberghe, *Convex Optimization* (2004,
impression corrigée2009), exemple3.4 p76, annexeA.5.4 p649 et A.5.5 pp650–651 :
fonction fractionnelle matricielle, pseudo-inverse et compléments de Schur.
PDF auteur accessible :
https://www-leland.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf .
Ces passages donnent le contexte classique ; on ne leur attribue pas les
bornes de degré, la proposition sur les corps quadratiques ou le raccord IG.

Chung, *Spectral Graph Theory*, chapitre1 révisé2006, §§1.2 et1.4,
lemme1.7(iv), donne le lien classique entre composantes, noyau du laplacien
et énergie à poids positifs. PDF auteur :
https://fanchung.ucsd.edu/research/cb/ch1old.pdf . Il ne prouve pas les
contraintes arithmétiques CP du laboratoire. Aucun audit global d'antériorité
de ces propositions auxiliaires n'a été effectué.
