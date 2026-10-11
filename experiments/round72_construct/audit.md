# Audit72 — conventions, certificats et limites

## Contrat

Conserver IG/CP/PB, T=3, un encodeur/transducteur commun à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seul, m états persistants, horloge externe et aucune graine
persistante gratuite. Fixer m,T,r et la classe CP avant la limite IG.
Les couplages limites ne sont pas présentés comme noyaux optimaux à taille
finie. Huit populations entières sont strictement positives ; `c=2l−r>0`,
`h=2r−l>0`. Le hard1000 est strict, avec une seule paire dure utilisable.
Les sept colonnes douces sont tendues pour un même dual. Le contenu effectif
du support est une obligation distincte, traitée par MX72/DL65.

Noter `alpha=a0/l`, `rho=b0/r`, `p=1/l`, `q=1/r`, `s∈{−1,1}`,
`alpha_s=alpha−s*p`, `rho_s=rho+s*q`. Le q ci-dessus est distinct de la
taille IG. Les potentiels sont `A=(0,X,y,y+z)`, `S=(0,u,0,w)` ;
`a=z/X`, `b=u/X`, `t=w/X`, `0<a,b<1`, `t>0`. Le symbole énergétique
scalaire A du code est distinct de la liste des potentiels.

## Reconstruction catégorielle

La fibre douce `(J,K)` et la paire `(epsilon,L)` imposent

```
y/X+epsilon*a+L*b=J+K*t, y/X=eh+lh*t−a*b,
K=1−lh, t=(2lh−1)*(J−eh+a*b−epsilon*a−L*b).
```

Seul±1 est inversé. Poser `V=(1,eh+lh*t−a*b,a,b,t)` ; aucune relation
`u=z`, `a=b`, H0 ou H1 n'est imposée. Le modèle local résout les marges6×7
par RREF rationnelle et contrôle chaque équation de marges et de noyau.
Il construit `Mhat=9*p*q*(p+q)*Mphysical`, `charge=3*p*q*bphysical`, puis

```
A=V·Mhat·V, B=V·charge,
Ga=2*B_a*A−B*A_a, Gb=2*B_b*A−B*A_b.
```

Les variations des deux masses libres sont orthogonales à V,Va,Vb.
Le contrôleur reconstruit séparément A par sommes scalaires des cellules,
avec les masses douces affines de SC51 et les masses dures fermées. Cette
seconde expansion n'utilise aucune entrée de M. Il reconstruit B avec
`f=alpha−s*p/3`, `g=rho+s*q/3`, puis dérive directement les monômes.

`full_model()` dans exact_roots.py réancre les noyaux locaux à cube011 dur
et à la ligne douce `(epsilon+1,L)`. Avec

```
nh=(eh+a*b,−1,−b,−a,lh), ns=(−J,1,epsilon,L,−K),
H=3*(p+q)*(2q−p), Js=3*(p+q)*(2p−q), d=2lh−1,
r=M0*V, Res=A*charge−B*r,
Nh=d*(Res_w+K*Res_y), Ns=−d*(Res_w+lh*Res_y),
```

il vérifie les variations `dh=H*nh`, `ds=−a*Js*ns` et

```
2*(Res−Nh*nh+Ns*ns)=(−a*Ga−b*Gb,0,Ga,Gb,0).
```

Les numérateurs durs sont `H*B*base+k*Nh`, les doux
`a*Js*B*base+k*Ns`. La stationnarité d'échelle impose
`X=3*(p+q)*B/A`. MX72 démontre B>0 au physique ; H,Js,a sont positifs.
Les cinq boîtes physiques vérifient aussi B>0 par intervalle. Le signe des
numérateurs y est donc nécessaire. Cette interprétation n'est pas utilisée
sur les quatre boîtes a>1, rejetées directement par le domaine.

## Ordre uniforme de t

Chaque t est bilinéaire. Les coins sont `(0,0),(0,1),(1,0),(1,1)`.
Le programme vérifie la multiplication retour

```
t=t00*(1−a)*(1−b)+t01*(1−a)*b+t10*a*(1−b)+t11*a*b
```

et celle de `order*(t−1)`. Chaque liste a quatre coefficients non négatifs
et au moins un strict ; toutes les fonctions de base sont positives dans
le carré ouvert. Les contextes t>1 des cartes113,161,162,163,172,173 sont
ainsi retirés uniformément, sans grille. La sur-couverture reste disponible.

## Neuf contractions rationnelles

Les décimales Newton choisissent seulement un centre rationnel c. Sur
`D=c+[−r,r]^2`, `r=1/10000000`, poser `F=(Ga,Gb)`, `Y=DF(c)^−1`.
Le déterminant central est rationnel et non nul. Le programme borne les
sommes de ligne de `I−Y*DF(D)` par des rationnels beta_i<1 et vérifie

```
abs((Y*F(c))_i)+r*beta_i<r.
```

Ainsi `T(x)=x−Y*F(x)` est contractante pour la norme infinie et envoie la
boîte fermée D strictement dans elle-même. Banach donne un unique point
fixe ; Y inversible impose F=0. Toute autre racine dans D serait aussi un
point fixe. La preuve est analytique avec vérification rationnelle exacte,
sans formalisation compilée. Les contraintes sont bornées sur toute D par
centre plus dérivées intervalles ; une borne supérieure négative rejette
donc la boîte et sa racine.

| Numéros | Carte | Domaine angulaire | Rejet principal |
|---|---|---|---|
|0|48−|a>1|hors domaine|
|1,2|50−|0<a,b<1|masses négatives|
|3|50+|0<a,b<1|masses négatives ; exposition aussi violée|
|4|51+|0<a,b<1|masses négatives ; exposition aussi violée|
|5,6|144−|a>1|hors domaine|
|7|144+|a>1|hors domaine|
|8|145+|0<a,b<1|masses négatives et w≤1/2 violé|

Les jacobiennes et leurs déterminants intervalles restent diagnostiques.
Aucun test de Hessienne ni de dual global ne prouve ici une optimalité :
chaque racine échoue déjà à une condition nécessaire.

## Portée des pilotes et contre-exemples

Les151 profils du pilote initial comptent des cas profil/carte/contexte,
pas151 classes distinctes. Ses80 modèles incluent huit contextes horsplans
retirés ensuite par l'ordre de t. Le pilote masses conserve54 cas physiques
des27 cartes horsplans non encore fermées par le premier lotCO9 ; son
périmètre n'est pas réécrit aprèsCO12.

Sur le profilCP `(4,3,1,2,−1)`, `(a,b)=(1/8,1/4)` donne
`Ga=118631/110592>0`, `Gb=719837/884736>0` ; `(7/8,15/16)` donne
`Ga=−1956425/21233664<0`, `Gb=−4160185/10616832<0`. Les deux points ont
des masses réalisant les marges, exposition douce faible et X,w<1/2, mais
leurs masses reconstruites par stationnarité complète sont négatives.
Ils réfutent les signes naïfs sur cette relaxation, sans être stationnaires.

Aucun facteur parmi p,q,p+q,2p−q,2q−p,a,b,1−a,1−b,a−b ne divise Ga ou Gb
dans les80 cas essayés. Les essais de division sont exacts, avec multiplication
retour en cas de réussite. Cette liste finie ne couvre pas tous les facteurs.
Les séparateurs constants survivant aux échantillons ne sont pas des preuves.

Les981 tentatives Newton restent bornées à109 cas profilCP. La non-convergence
ne prouve aucune absence. La certification des neuf racines ne prouve pas
l'exhaustivité de la recherche. Aucune exclusion uniforme des26 cartes
horsplans restant aprèsCO12 n'est obtenue ici. H0∪H1,158 supports sans circuit,
populations absentes et raccord global restent ouverts ; borne32 et degré
maximal certifié6 inchangés. Aucun audit primaire nouveau, Claude ou envoi.

Contrelecture CO72/MX72 : avis favorable sur les signes, normalisations,
positivité B, ordres, diagonales et raccord du support. Les versions finales
stables précisent que le transport stationnaire considéré lui-même doit
être supporté dans les sept cellules ; l'existence d'un autre transport
optimal avec ce support ne suffirait pas. Empreintes finales :

- CO72 : `d33c37eec40b93918c6cf0c082278d6e304b83b82b1be00a206be151633c46a2`.
- MX72 : `aebf8dc1d1c57119b678a5de203da38b1d1b2c33f067d85b4cb8e59de5cdfaff`.

La racine a donné son avis scientifique favorable et autorisé le GEL72.
Le rejeu terminal vers /tmp a terminé PASS en51,676s : résultat identique
à l'archive hors elapsed_seconds, aucun des30 fichiers archivés modifié.
Le manifeste distingue les identités et ordres uniformes des recherches
bornées et ne contient aucune exclusion énergétique uniforme nouvelle.
