# Revue d’assemblage GH général — 13 octobre 2026

G029 demeure le socle préservé. Le nouveau lot travaille sur le format m^T,
avec T modes indépendants et norme lT. Le domaine relaxé exige des cellules
réelles non négatives, la masse naturelle mq+r et T*m marges naturelles.
L’intégralité des cellules n’est pas requise. Les blocs vides sont permis.

## Domaine et réduction

La formulation initiale du domaine utilise des témoins de marge dans
Fin(mq+r+1), ce qui rend sa fermeture finie. L’équivalence avec de simples
témoins naturels est démontrée grâce à 0≤marge≤masse ; il ne s’agit pas
d’une borne supplémentaire sur les concurrents. Compacité, non-vacuité,
continuité de la vraie norme et atteinte du vrai infimum sont démontrées.
Les permutations sont indépendantes dans chaque mode. Les mélanges de
tranches sont de vrais tenseurs réels et contractent la norme ; une
descente finie construit un minimiseur équilibré. Cette existence ne
prouve pas que TOUS les minimiseurs soient équilibrés.

## Borne de tous les concurrents

La sélection de r marges de somme≥r(q+1) ne suppose pas l’équilibre des
marges. Elle traite séparément les lignes ayant au moins r valeurs>q et
celles qui en ont moins ; dans ce deuxième cas tous les degrés restants
sont≤q. Les groupes peuvent varier avec le mode. Le profil construit est
admissible dans le vrai produit des domaines lT, normalisé par la même
valeur (m−r)+rz^T dans chaque mode. Il n’y a pas de réduction tacite au
maximum diagonal ni de permutation initiale supposée.

La sécante de z^j pour j naturel et z≥1 est orientée correctement avant
et après k ; sa sommation utilise la masse et une minoration du moment.
Le coefficient z^(k+1)−z^k est non négatif. La borne scalaire s’applique
donc directement à chaque tenseur réel admissible, sans support central,
stationnarité, symétrie ou connexité initiale. La contre-revue indépendante
de cette partie figure dans gh_scalar_lower_independent_review.md.

## Paramètres et témoin de minimum

La version finie pose n=mq+r,H=r(q+1), k=TH/n, b=TH%n, a=n−b.
Sous m,T≥2,q≥1,0<r<m, les divisions sont non nulles, H<n, k<T,
b<n et a>0. b peut être zéro ; les constructions ne le remplacent pas
par une hypothèse stricte. La conservation de la masse et de l’incidence
donne F(1)=T(m−r)r>0. L’existence z>1 est obtenue sur un intervalle fini
par le théorème des valeurs intermédiaires. Le cas k=0 n’utilise pas la
racine parasite0 ; k=T−1 n’utilise pas un coefficient dominant qui
s’annule. L’unicité concerne les racines strictement positives.

Les deux tenseurs naturels CP sont divisés par une échelle entière
strictement positive pour produire le vrai tenseur réel candidat. Ses
marges exactes sont q/q+1 et son énergie spectrale est le quotient GH.
Le module GHMinimum prouve `IsMinOn` contre tout concurrent du domaine,
identifie la vraie valeur d’infimum à la norme du témoin et identifie cette
valeur au vrai supremum scalaire sur toute la demi-droite positive.
L’existence de la racine et du couplage n’est pas une prémisse du théorème
final ; elles sont construites. Les cas b=0 et les indices extrêmes sont
inclus dans la plage q≥1, sans seuil artificiel q≥2mT.

## Frontière conservée

La nécessité des marges et des degrés de couche pour TOUS les minimiseurs
de FCL-061 est distincte de la valeur exacte du minimum et reste ouverte.
Le critère entier GH.5, les constructions FCL-071, la structure de tous
les minimiseurs entiers FCL-072, les limites IG générales et le raccord
opérationnel ne sont pas des conséquences déjà compilées de ce seul lot.
Les machines générales doivent encore expliciter interface, ordre
action/observation, encodeur, préparations, quantificateurs et toute mémoire.
Le tenseur ne fournit aucune mémoire persistante gratuite.

Le module scalaire final dérive réellement le quotient sur z>0. Son
numérateur dérivé multiplié par z est z^k·GH.4 ; l’identité traite k=0
séparément et n’introduit aucun exposant naturel négatif. Un maximum global
sur la demi-droite positive est un maximum local intérieur, donc son dérivé
s’annule. L’unicité positive de GH.4 donne l’unicité du maximum. Le wrapper
`finite_gh_unique_scalar_maximizer` décharge k<T,a>0,F(1)>0 à partir des
paramètres finis pour tous q≥1. Les bornes q<λ<q+1 ne sont pas revendiquées
par ce lot et restent une obligation distincte.

NP53.3/4/5/6 complètes, corps minimal du témoin D6, exigences pondérées,
anciennes normalisations et correspondance historique exhaustive restent
dans l’objectif intégral. Aucun texte primaire extérieur supplémentaire
n’a été audité dans cette étape ; aucune nouveauté n’est établie.
Toutes les sources finales devront être fraîchement rejouées dans un
certificat à liste explicite avant le nouveau jalon et le PDF WSL.
