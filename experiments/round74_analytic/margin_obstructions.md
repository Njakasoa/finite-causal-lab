# MG74 — dix obstructions marginales mixtes signées

Statut : preuve analytique locale et certificat rationnel autonome PASS ;
contrelectures documentaire et arithmétique indépendantes favorables.
GEL scientifique74 favorable, sur instruction explicite de la racine.
Aucune formalisation compilée.

## Contrat et quantificateurs

Conserver IG/CP/PB, T=3 : un encodeur et un transducteur communs à toutes
les préparations et politiques adaptatives, action avant observation, label
initial seul, m états persistants, horloge externe, aucune graine persistante
gratuite. Fixer m,T,r et la classe CP avant la limite IG. Les objets ci-dessous
sont des couplages limites ; aucun noyau optimal à taille finie n'est annoncé.

Supposer huit populations entières strictement positives, c=2l−r>0,
h=2r−l>0, hard1000 strict, exactement une paire dure utilisable, et les sept
colonnes d'une carte mixte SC51 tendues pour le même dual. Conserver
A=(0,X,y,y+z), S=(0,u,0,w), X>max(z,u)>0, w>0,
a=z/X et b=u/X indépendants. Ni a=b ni H0/H1 n'est imposé.

Pour tout candidat global sous ce contrat, les branches signées
49−,51−,109+,145−,165−,189−,191−,193−,207−,209− sont exclues.
Toutes les masses de cellules peuvent s'annuler ; aucune matrice énergétique
n'est inversée. Les dix signes opposés restent ouverts à ce stade, donc
les trente étiquettes mixtes restent ouvertes en tant qu'étiquettes.

La preuve est plus élémentaire que la stationnarité énergétique : elle
certifie l'impossibilité de satisfaire simultanément les deux systèmes
linéaires de marges sur ces supports. L'intégralité n'intervient qu'à travers
p=1/l>0,q=1/r>0 et le décalage signé d'une unité. Le certificat ne dépend
ni de a,b, ni d'une borne supérieure de l,r.

## Marges physiques et normalisation

Poser α=a0/l,ρ=b0/r,p=1/l,q=1/r,s∈{−1,1},
αs=α−sp,ρs=ρ+sq. Les huit catégories sont toujours ordonnées
AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1.

La masse cube totale de chaque couche vaut2, celle des lignes vaut1.
Les marges normalisées sont :

| Catégorie | Couche dure H | Couche douce S |
|---|---|---|
|AL0,AL1|4(1−α),4α|2(1−α),2α|
|AH0,AH1|2(1−ρ),2ρ|4(1−ρ),4ρ|
|SL0,SL1|2(1−αs),2αs|1−αs,αs|
|SH0,SH1|1−ρs,ρs|2(1−ρs),2ρs|

Une cellule cube dure(i,j,k) contient ALi,AHj,SLk ; une ligne dure(n,L)
contient2−n occurrences AL0,n occurrences AL1 et SHL. Une cellule cube
douce(i,j,k) contient AHi,ALj,SHk ; une ligne douce(n,L) contient2−n
occurrences AH0,n occurrences AH1 et SLL. Les multiplicités sont comptées.

Écrire Hcijk,Scijk pour les masses cube, HℓnL,SℓnL pour les masses ligne.
Les covecteurs ci-dessous sont appliqués aux huit équations de marges,
puis leurs valeurs sont additionnées sur les deux couches. Ils donnent
les identités suivantes pour tout s, tant que le contenu du support est
celui indiqué dans le catalogue :

| Cartes | Identité marginale | Signe exclu |
|---|---|---|
|49,51|Hc100+3Hc001+2Hℓ00+4Sc011=6sq|−|
|109|2Sc100+Sc110+Sℓ11=−2sp−4sq|+|
|145|2Hc010+2Hℓ01+2Sc010+7Sc011+2Sℓ00=6sp+8sq|−|
|165|2Hℓ11+2Sc001+3Sc011+2Sℓ00=2sp+8sq|−|
|189,191,193,207,209|Hc001+Hℓ10+2Sc011=2sq|−|

Chaque membre de gauche est une somme de masses avec coefficients entiers
non négatifs. Le membre de droite est strictement négatif au signe indiqué.
Il n'est donc pas nécessaire de supposer les quatorze masses strictement
positives, ni de calculer les paramètres libres des transports.

Les deux covecteurs, dans l'ordre des huit catégories, sont :

| Cartes | Covecteur H | Covecteur S |
|---|---|---|
|49,51|(0,−2,3,0,0,0,2,0)|(0,4,0,0,0,0,−4,0)|
|109|(0,0,0,0,0,0,0,0)|(−1,−2,0,1,−2,0,2,0)|
|145|(1,−1,−1,−1,2,0,2,0)|(0,7,0,−2,2,0,−5,0)|
|165|(1,1,−1,−1,0,0,−2,0)|(2,3,0,−2,2,0,−3,0)|
|189,191,193,207,209|(0,−1,1,0,0,0,2,0)|(0,2,0,0,0,0,−2,0)|

Le contrôleur vérifie chaque coefficient des14 cellules et chacun des5
coefficients dans la base(1,α,ρ,p,q), sans reprendre l'élimination du
constructeur. Le JSON conserve toutes les cellules et leur ordre exact.

## Contenu du support et diagonale

MX72 établit que toutes les cellules cubes hors carte ont un coût réduit
strictement positif. Hors a=b, les lignes hors carte sont aussi strictes.
La complémentarité donne alors le contenu du support nécessaire aux
identités ci-dessus. On ne transfère aucune égalité à un sous-support où
une des sept colonnes cesse d'être tendue.

Sur a=b, les paires10/L0 ou01/L1 peuvent ajouter une ligne. Les covecteurs
s'évaluent directement sur cette nouvelle colonne :

|Carte|Ligne ajoutée|Poids de Farkas ajouté|Union SC51|
|---|---|---|---|
|51|10|0|59|
|109|10|−1|116|
|191|10|0|197|
|193|11|0|197|
|207|01|0|197|
|209|20|0|197|

Les cartes49,145,165,189 n'ont pas de colonne supplémentaire. Les neuf
obstructions autres que109+ restent donc marginalement contradictoires,
même si l'éventuelle huitième masse est positive : son coefficient vaut0.

Pour109+, ne pas omettre la colonne additionnelle. L'identité sur l'union116
est

    2Sc100+Sc110+Sℓ11−Sℓ10=−2p−4q.

Elle n'est plus un certificat marginal de non-faisabilité : elle impose
seulement Sℓ10≥2p+4q. La diagonale est exclue ici par DL65/FCL-239,
qui ferme116 pour les deux signes sous le même contrat. La branche109+
complète utilise donc ce raccord énergétique historique explicite ; aucun
nouveau résultat marginal sur toute l'union116 n'est annoncé.

## Portée et provenance

Les 42 cartes et leurs solutions affines viennent de SC51 ; les42 familles
mixtes sont identifiées dans l'inventaire64. Les identités MG74 sont déjà
implicitement déductibles de ces données linéaires gelées. Le résultat
nouveau de ce sous-lot est leur extraction et leur certification uniforme
explicite, avec la distinction des dix signes et des frontières.

L'inventaire64 ne donne aucune exclusion explicite pour ces dix étiquettes.
CO72 en exclut douze autres. Le pilote72 avait une liste vide de profils CP
pour neuf des dix signes ci-dessus, dans3≤l,r≤10 ;165 était omise du pilote
hors H0/H1. Une liste vide bornée ne justifiait pas l'impossibilité uniforme.
MG74 la justifie maintenant par les identités, indépendamment de cette liste.
Aucun audit primaire externe nouveau n'est réalisé ; priorité historique
et nouveauté externe ne sont pas établies.

Après CO72, les30 étiquettes restantes sont48,49,51,109,110,111,112,113,
126,127,128,129,144,145,161,162,164,165,188,189,190,191,192,193,206,
207,208,209,216,217. Elles sont toutes encore ouvertes à l'échelle des
deux signes après le seul MG74 ; les obligations signées passent de60 à50.
Parmi les dix exclusions,165− est compatible H1 ; les neuf autres sont
hors H0∪H1. Les26 étiquettes hors H0∪H1 restent donc26, mais leurs52
obligations signées passent à43. Ce décompte ne prouve aucune réalisation.

Les158 supports sans circuit, populations absentes, autres régimes et
raccord global restent distincts. Borne32 et degré maximal certifié6
inchangés ; aucune percée majeure externe ou formalisation compilée.
