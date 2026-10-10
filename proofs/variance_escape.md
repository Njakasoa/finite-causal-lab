# Faisabilité centrale exacte et période des degrés

Boucle21, 10 octobre2026. Preuve constructive analytique et contrôles entiers
indépendants ; aucune formalisation compilée. La construction binaire de Gale
est un outil connu. Son application à IG reste sans
nouveauté établie ; l'audit des textes primaires est distinct.

Ce fichier conserve la preuve CP dans le chemin autorisé à ce sous-agent.
La création de `proofs/central_profile_feasibility.md` a été rejetée par le
contrôle automatique de périmètre. La recherche de fuite qui précédait CP
est conservée dans `experiments/round21_escape` ; aucun contre-exemple au
profil minimal n'y a été certifié.

## CP.1 — Contrat et problème fini

Reprendre le contrat IG : UN encodeur et UN transducteur pour TOUTES les
préparations et politiques adaptatives ; label lu seulement à l'initialisation,
action avant observation i+u modulo n ; m états persistants, horloge externe,
aucune mémoire ou graine persistante extérieure. La construction ci-dessous
calcule préalablement les partitions ; elle n'ajoute aucune mémoire au modèle.

Fixer m,T>=2,0<r<m,n=mq+r,q entier non négatif, puis

    l=m−r, k=floor(Tr/m), h=Tr−km,
    a=(m−h)q+r(k+1−T), b=hq+r(T−k).

Chaque mode possède l sommets bas et r hauts ; sigma_v=0 ou1 selon le type.
Un tenseur central entier A>=0 porte sur les cellules ayant k ou k+1 sommets
hauts et possède les marges q+sigma_v. Ses masses de couches sont a,b :
sa masse totale est n et le total des incidences hautes vaut Tr(q+1).
On exige a,b>=0, ce qui vaut en particulier pour q>=2mT. Poser

    d*_L=(T−k)a/(Tl), d*_H=ka/(Tr), d_v=d*_v+delta_v.

**Théorème CP fini.** Un tenseur central entier de degrés d_v dans la couche
k existe SI ET SEULEMENT SI

    d_v est entier et 0<=d_v<=q+sigma_v pour chaque sommet ;
    somme_(v dans mode t) delta_v=0 pour chaque mode t ;
    somme_(v haut, tous modes) delta_v=0.                (CP.1)

Aucune symétrie ni connexité n'est présupposée. On caractérise l'EXISTENCE
d'une réalisation entière, pas l'intégralité de tous les sommets d'un
polytope de transport multidimensionnel.

## CP.2 — Lemme d'une couche et algorithme

Donner T modes, une masse entière A>=0, j dans {0,...,T}, et des degrés
entiers g_(t,v)>=0 de somme A dans chaque mode. Noter H_t leur somme sur
les sommets hauts du mode t. Un multiensemble de A cellules de couche j
réalise ces degrés SI ET SEULEMENT SI

    0<=H_t<=A pour chaque t, somme_t H_t=jA.             (CP.2)

Les bornes sur H_t découlent déjà de la non négativité des degrés et de leur
somme A. Le total jA est nécessaire par comptage des incidences hautes.

Pour la suffisance, avec N colonnes restant à remplir, conserver les résidus
entiers 0<=H_t<=N et somme H_t=jN. Si N>0 et j>0, au moins j résidus sont
positifs, sinon leur somme serait au plus (j−1)N ; au plus j résidus égalent
N, sinon leur somme dépasserait jN. Choisir les j plus grands résidus
(départage par indice de mode), mettre1 dans ces modes pour la nouvelle
colonne, puis les décrémenter. Les nouveaux résidus sont non négatifs ; tous
ceux qui valaient N ont été choisis, donc ils sont maintenant tous au plus
N−1 ; leur somme vaut j(N−1). L'induction construit A colonnes binaires de
poids j aux sommes de lignes prescrites. Les cas j=0,j=T,A=0 sont immédiats.

Dans chaque mode, affecter aux H_t slots hauts chaque sommet haut exactement
g_(t,v) fois, puis faire de même pour les slots bas. Les modes se remplissent
indépendamment : chaque colonne impose seulement un type haut/bas et un
sommet par mode. Les colonnes deviennent des cellules de couche j. Leur
comptage donne le tenseur entier demandé.

Cette construction est la spécialisation aux colonnes de somme j du
critère et de l'algorithme de David Gale, *A theorem on flows in networks*
(1957), §3 : critère p1080, glouton p1081 et preuve p1081–1082 ;
[texte primaire](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-p.pdf).
L'intégralité des flots est explicitée p1078. CP.2 n'est donc pas un nouvel
outil de décomposition. L'affectation des sommets aux slots, puis
l'application aux profils IG, sont les déductions utilisées ici. Aucun
solveur flottant ni hypothèse d'intégralité du polytope de transport
multidimensionnel n'intervient.

## CP.3 — Preuve de CP.1

La nécessité des bornes et de l'intégralité est immédiate. La masse de la
couche k est a dans chaque mode, comme celle des degrés relaxés : les sommes
centrées par mode sont nulles. Cette couche porte ka incidences hautes,
comme les degrés relaxés ; leur total centré est donc nul.

Réciproquement, CP.1 donne des degrés entiers non négatifs de somme

    l(T−k)a/(Tl)+rka/(Tr)=a

dans chaque mode et de total haut ka. Le lemme CP.2 réalise la couche k.
Les degrés complémentaires e_v=q+sigma_v−d_v sont entiers non négatifs,
de somme n−a=b dans chaque mode et de total haut

    Tr(q+1)−ka=(k+1)b.

Le même lemme réalise séparément la couche k+1. Réunir les deux multisets
de cellules donne les marges et le profil prescrits. Aucune contrainte de
compatibilité supplémentaire ne relie leurs affectations de labels.

## CP.4 — Liste explicite des profils IG

Écrire d*_v(q)=u_v q+v_v, où

    uL=(T−k)(m−h)/(Tl), uH=k(m−h)/(Tr),
    vL=r(T−k)(k+1−T)/(Tl), vH=k(k+1−T)/T.

On a 0<=u_v<=1, car

    1−uL=(T−k−1)h/(Tl), 1−uH=(k+1)h/(Tr).             (CP.3)

Poser P_deg=lcm(den(uL),den(uH)), dénominateurs réduits et den(0)=1.
Fixer une classe s modulo P_deg. Un profil delta FIXÉ est réalisable pour
TOUS les q≡s assez grands SI ET SEULEMENT SI

    sommes de delta par mode nulles ; total haut nul ;
    u_v s+v_v+delta_v entier pour chaque sommet ;
    v_v+delta_v>=0 quand u_v=0 ;
    sigma_v−v_v−delta_v>=0 quand u_v=1.                (CP.4)

L'intégralité dépend seulement de la classe. Les deux dernières inégalités
sont celles dont le coefficient en q est nul. Toutes les autres sont
satisfaites dès

    q>=Q(delta):=ceil max(2mT,
      (−v_v−delta_v)/u_v pour u_v>0,
      (v_v+delta_v−sigma_v)/(1−u_v) pour u_v<1).        (CP.5)

Prendre le premier q>=Q(delta) dans la classe fournit donc une graine par
CP.2 ; le constructeur fonctionne directement à CHAQUE q de cette classe
au-dessus du seuil. Aucun arrondi implicite de marges n'est requis.

Conserver R et L=lcm(Tl,Tr) de IG.2. Pour une classe s modulo P0 de IG,
D_s est EXACTEMENT l'ensemble CP.4 avec ||delta||²<=R. La condition
supplémentaire delta dans (1/L)Z est automatique, puisque l'intégralité CP.4
et les dénominateurs de d* la donnent. On peut la conserver sans changement.

La nécessité vient de CP.1 appliqué à la graine de la définition IG. Pour
la suffisance, CP.5 fournit un q de la classe s modulo P0, puis CP.2 le
tenseur entier correspondant. La clause opaque « il existe un A0 à un q0 »
est donc remplacée par congruences et inégalités linéaires explicites.
La finitude vient du réseau décalé et de la borne de norme, sans promesse
d'énumération rapide des profils.

## CP.5 — Période suffisante du coefficient entier

P0 B0 est entier dans IG, donc ses degrés P0 u_v sont entiers et P_deg divise
P0. CP.4 dépend seulement de s modulo P_deg ; le polytope P et Phi sont
indépendants de s. Les constantes IG.8 sont ainsi égales dans toutes les
classes modulo P0 qui ont le même reste modulo P_deg.

Une classe modulo P_deg est la réunion FINIE de ces classes modulo P0.
Chacune a la même limite IG.8 : pour tout epsilon>0, le maximum de leurs
seuils établit la limite sur leur réunion. Il en résulte

    lim_(q→infini,q≡s mod P_deg) q³(M_q−lambda_q)
      = min_(delta satisfaisant CP.4, ||delta||²<=R)
        min_(B dans P) Phi(B,delta).                   (CP.6)

P_deg est une période SUFFISANTE, pas nécessairement la période minimale de
la constante. Les dénominateurs des cellules de B0 peuvent rester utiles
aux récupérations/régularisations IG ; ils ne sont plus requis comme période
de la constante. Le cas T=2,r=m/2, exactement GH, reste inclus sans connexité.

## CP.6 — Masse constante et types absents

Si h=0, alors uL=uH=1 et vL=vH=−alpha, avec

    alpha=k(T−k−1)/T, P_deg=1.

CP.4 impose notamment

    delta_v−alpha entier ;
    delta_v<=alpha en bas, delta_v<=1+alpha en haut.    (CP.7)

Ces bornes sont essentielles : la couche supérieure a la masse CONSTANTE
b=r(T−k). Augmenter q ne peut réparer un degré complémentaire négatif.
Les sommes par mode et le total haut de CP.4 restent exigés. CP.6 ne remplace
pas la constante explicite déjà calculée par CG dans ce régime.

Si k=0, les degrés hauts de la couche inférieure sont nuls ; CP.4 donne
chaque delta haut>=0 et leur total est nul, donc chaque delta haut vaut0.
Si k=T−1, les degrés bas de la couche supérieure sont nuls ; CP.4 donne
chaque delta bas<=0 et leur total est nul, donc chacun vaut0. Le constructeur
traite ces extrémités sans convention implicite.

## CP.7 — Contrôles et portée

Le lot `experiments/round21_escape` contient un constructeur entier et un
vérificateur indépendant qui recompte les marges, couches, degrés et profils.
Paramètres, commandes, témoins et échecs restent archivés. Ces contrôles ne
remplacent ni l'induction CP.2 ni l'identification analytique IG.

Les recherches bornées de fuite au PROFIL MINIMAL n'ont fourni aucun témoin
certifié. CP est distinct de cet échec : il supprime le quantificateur de
faisabilité dans IG et réduit sa période suffisante, sans calculer toutes
les constantes ni classifier les optima finis. Nouveauté historique,
importance majeure et formalisation compilée restent non établies.
