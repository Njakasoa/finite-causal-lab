# Revue croisée de P1148

**Avis favorable dans le contrat écrit.** Relecture analytique de
`proofs/central_p11_obstruction.md`, `count_model.py`,
`independent_critical.py`, `check.py` et des audits géométriques appelés.
Le checker scientifique déjà achevé par root n'est pas relancé ici.
Cette revue distingue son rapport exact de la justification analytique.

## Identité sans division

La normalisationMv=b devientMhat v=3T bhat. Les deux directions de
masses libres sont annulées parPνᵀ(·)Pν. Le système projeté est donc
K(X,Z)=3T d et l'adjugée donne3T(NX,NZ)=D(X,Z), même siD=0.
En conséquencevnum=Dv/(3T) est valable dans tous les cas, puisqueT>0.

Multiplier la stationnarité complète parD/(3T) donne bien
R+θMt vnum+ηMe vnum=0. Les rangéesy,u imposent
Ry=θτNX etRu=θτNZ. La combinaisonNZ Ry−NX Ru s'annule sans
inversion ni signe deD ouNX. PourD=0, l'adjugée forceNX=NZ=0,
puisR=0 : le même critique est nul. Aucune hypothèse PD, aucune division
par une masse, aucune unicité de racine et aucune borne ST ne sont cachées.

`independent_critical.py` dériveCν parN′D−ND′ puis le compare à
2(NZ Ry−NX Ru), en arithmétiqueFraction. La dérivation agit sur l'indice5,
qui estν dans le modèle à six variables ; l'indice4 deλ est contrôlé nul
avant conversion à cinq variables. Les identités d'adjugée et des résidus
projetés sont également vérifiées.

Un contrôle exact supplémentaire de revue dérive les deux matrices libres
à partir des comptes des vraies cellules dures, au lieu de les supposer.
Après retrait deτ, les variations sont

    Mt[x,y]=Mt[y,x]=−1,
    Mt[z,u]=Mt[u,z]=−1,
    Mt[x,w]=Mt[w,x]=+1,
    Me[x,x]=−2, Me[x,w]=Me[w,x]=+1,

et tous les autres coefficients sont nuls. Elles coïncident avec les
matrices de`independent_critical.py`. Les coefficients deθ sur les
cellules dures100,010,001,011,01,11 sont(+1,−1,−1,+1,+1,−1) ; ceux
deη sur10,20,01,11 sont(−1,+1,+1,−1). Ce contrôle a retournéPASS.

## Deux ordres, marges et collision

Le supportp11 haut est identique pourA<B etA>B :
110,101,011 et20,11,21. Un contrôle supplémentaire avec le catalogue
et l'élimination affine exacts confirme le rang6 et les six masses écrites
dans la preuve, pour chacun des deux ordres. Le premier test personnel
avait interverti les deux premières masses dans son attendu et a retourné
AssertionError ; l'attendu est corrigé enm110=2−2ρS etm101=2−2α,
conformes à la preuve et au solveur. Aucun fichier source scientifique
n'est modifié à cette occasion. Le contrôle corrigé retournePASS.

La projection conserve0<ν<1 dans les deux ordres, et le certificat est
indépendant deλ. Il ne requiert donc niλ<ν niλ>ν. La collisionλ=ν
ne pose aucun problème à l'identité ni aux masses tant que le vrai support
reste contenu dans les six colonnes indiquées. Les deux seuils coalescents
sontp10 etp01 ;p11 demeure distinct pour0<λ=ν<1. Aucune collision
active avec des colonnes supplémentaires n'est incorporée par cet argument.
L'énoncé formule correctement cette restriction.

Les contraintes nécessaires sont reconstruites depuis les tables affines
gérées indépendamment, pourA<B etA>B. L'audit vérifie que les contraintes
stockées proviennent des contraintes originelles, que tous les sommets
satisfont ces dernières et que la chaîne de simplexes couvre le polytope
borné sans trou ni recouvrement multiple intérieur. Les mêmes dix cartes
suffisent donc pour les deux ordres. La relaxation n'est pas déclarée
suffisante pour une réalisation IG.

## Signe strict et comptage

Le contrôle indépendant emploie directementν∈(0,1). La fonction
`change_interval` présente dans le module n'est pas appelée par le contrôle ;
aucune borne1/3 n'est introduite dans la représentation effective.
Le facteurT est retiré exactement une fois ;T>0 dans le domaine physique.
La formule Pascal directe, l'identité inverse vers les puissances et les
dix évaluations rationnelles contrôlent les coefficients et leurs échelles.

Les310 faces paramétriques sont examinées. Toute face nulle maximale est
exclue par une taille ou un rapport strict ; ainsi les coefficients non
négatifs donnentCν/T>0 aux points physiques, y compris sur les faces de
marges. Les masses nulles restent admises. Le total418950=10×41895,
avec281448 positifs et137502 nuls, correspond bien aux degrés(17,6).
Les douze mutations du rapport sont cohérentes avec les contrôles du code.

Les phases9,10,11 sont vérifiées contenues dansp11, dans les deux ordres.
`round48/check_contract.py` conserve les statuts historiques et compare
le nouveau catalogue au lot47 : huit cas1000 nouvellement fermés parP1148,
puis leurs huit compléments, soit16. Les autres phases déjà exclues ne
sont pas recomptées. Le complément transporte le supportp11/haut/1000
versp00/bas/1110 avecs inversé, conformément àTP39.

La preuve peut être acceptée comme obstruction analytique appuyée sur un
certificat rationnel exact. Elle ne démontre aucune rationalité centrale
générale, aucun optimum IG irrationnel, aucune priorité historique et
aucune formalisation compilée. Le manifeste MH48 de l'agent est resté gelé
pendant cette revue ; le seul fichier écrit ici est la présente revue.
