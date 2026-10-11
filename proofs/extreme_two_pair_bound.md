# Borne du support extrême à deux paires — EG40

## Cadre et portée

Conserver exactement l'interface canonique IG, action avant observation,
les préparations, politiques adaptatives et mémoires définies dans
RESEARCH_QUESTION et TP39. Aucun aléa persistant gratuit, aucun changement
des quantificateurs. Le résultat ci-dessous porte sur une selle globale
dans la branche T3,k1 à huit populations entières positives,
`c=2l−r>0`, `h=2r−l>0`, motif dur1000/P10,
`X=x=w>max(z,u)>0`. Poser λ=z/X,ν=u/X.

Le couplage doux est contenu dans le support haut du prixπ=2λ :
cube110,101,011,111 et lignes20,21. Les poids, normalisés par t2=h/3,
sont respectivement

    2(1−ρS), 2(1−α), 4(1−ρ), 2α+2ρS+4ρ−6 ;
    1−αS, αS.

Ces poids sont fixés par les marges, autorisent les zéros, et ne dépendent
ni de l'ordre entre λ et ν, ni de leur collision. Un couplage contenu
dans ce support possède les mêmes poids avec les cellules absentes à zéro.
Il n'est pas nécessaire que son vrai prix dual soit précisément2λ.

## EG40.1 — Borne nécessaire λ<1/4

Utiliser les normalisations TP39 et CL40 :
`p=1/l,q=1/r,Mhat=9pq(p+q)M,bhat=3pq b`,
`K=PλᵀMhatPλ,d=Pλᵀbhat,D=detK,(NX,NU)=adj(K)d`.
Les variations θ,η des masses dures disparaissent identiquement de K.
Le modèle polynomial est donc fixé par les seuls paramètres du profil.

Les deux domaines fermés s± nécessaires sont les deux simplexes de
`experiments/round40/extreme_domains.json`, événementtwoA. Le contrôle
`check_domains.py` reconstruit les contraintes de populations, marges
dures et masses douces, énumère tous les sommets et vérifie la couverture
par chaînes orientées, sans importer le constructeur du polytope.
Il ne prétend pas que tout point de cette relaxation soit réalisable IG.

Sur chacun de ces simplexes et λ∈[1/4,1], le polynôme `G=NU−NX`
est strictement positif dès que p,q>0. Certificat : substitution
`λ=1/4+3Z/4`, degré7 dans le simplexe, degré3 en Z ; tous les1320
coefficients de chaque carte sont non négatifs. À chaque sommet avec
p+q>0, les quatre coefficients purs en Z sont strictement positifs.
Tout point avec p+q>0 a un coefficient barycentrique positif sur au moins
un tel sommet. Le terme pur correspondant donne G>0, y compris Z=0,1.
Les fichiers `gap_certificate_s-1.json` et `gap_certificate_s1.json`
contiennent les coefficients exacts. `check_extreme_gap.py` reconstruit
le modèle par différences de paires et contrôle chaque coefficient par
la formule combinatoire directe, distincte de la conversion productrice.

À une vraie selle, K est semi-définie positive et la stationnarité
projetée impose

    K (X,U)ᵀ = 3(p+q)d,         X>U>0.

Si D>0, `G=D(U−X)/(3(p+q))<0`, contradiction. Si D=0,
multiplier cette équation par adj(K) donne NX=NU=0, encore contradiction.
Ainsi une telle selle doit vérifier **λ<1/4**, sans hypothèse
d'inversibilité omise.

## EG40.2 — Exclusion de l'ordre ν≤λ

ST et la borne X≤1/2 donnent

    ν ≥ (l+r)(1−λ)/(3l).

Si ν≤λ, il suit `λ≥(l+r)/(4l+r)>1/3`, puisque r>l/2.
Cela contredit EG40.1. Le support extrême est donc exclu lorsque
`ν≤λ`, collision comprise. L'ordre restant `λ<ν` demeure ouvert,
avec la restriction nécessaire λ<1/4. Il n'est pas déclaré rationnel.

La complémentation TP39 transporte cette conclusion au support
complémentaire du motif1110 avec les paramètres complémentés. Les
nouveaux supports qui deviennent actifs à un autre événement ne sont
couverts que si leurs cellules supplémentaires ont une masse nulle.

Statut : preuve analytique utilisant un certificat rationnel exhaustif ;
aucune formalisation compilée ni nouveauté historique revendiquée.
