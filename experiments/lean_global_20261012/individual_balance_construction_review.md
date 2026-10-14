# Revue locale — stabilité uniforme et profils de première couche

Revue de l’auteur de la formalisation, sans contre-revue indépendante.
Les dix modules de preuve et l’audit des 59 théorèmes compilent sans
avertissement. Le rejeu intégral `validation_013` est validé : 153 modules, 911 déclarations
auditées, dont 59 nouvelles, sans avertissement ni nouvel axiome.

## Portée des énoncés

Pour tout K réel non négatif, un entier Q≥48 commun est construit.
Pour tout q≥Q et tout tenseur entier A de masse 16q+10 dont l’écart
ν(A)−λ_q est au plus K/q³, il existe trois permutations indépendantes.
Le tenseur relabellé conserve la masse, la norme et les marges transportées ;
il est central dans la partition canonique et chaque marge vaut exactement
q+highIndicator. Son profil de première couche appartient à une famille
finie commune, définie indépendamment de q. Le même résultat couvre tous
les vrais minimiseurs, en utilisant le majorant C0/q³ déjà compilé.

Les cellules nulles sont incluses. Il n’est pas supposé que A soit central,
équilibré, proche cellule par cellule d’un couplage positif, ni que son graphe
soit connecté. La positivité demandée pour le test concerne uniquement le
profil de référence, dont les coordonnées cubiques sont ≥1/64.

## Vérification de la chaîne et absence de circularité

1. Un test modifie un seul mode autour d’un profil unitaire positif y.
   Les deux autres modes gardent exactement leurs coordonnées. Avec
   β_i=y_i³ et ρ_i=margin(weightedTensor A y)_i/β_i−λ, les identités
   Σβ=1 et Σβρ=0 sont prouvées à partir de Φ_A(y)=λ.
   Le numérateur devient λ+sV, V=Σβρ² ; sa masse cubique est calculée.
2. Sous |sρ_i|≤1/2 et λs≤1/8, les comparaisons polynomiales et la
   normalisation générale compilée fournissent ν(A)≥λ+sV/2. Aucun
   développement de Taylor ni hypothèse cachée de stationnarité n’intervient.
3. La marge pondérée non négative est au plus la masse pondérée totale λ.
   Cette observation fournit |ρ_i|≤128q dès β_i≥1/64 et λ≤2q.
   Le choix s=1/(1024q) donne V≤2048K/q², puis ρ_i²≤131072K/q².
4. La valeur du test à deux niveaux est exactement λ_q, à partir des seules
   sommes par groupe et de la centralité précédemment compilées.
   Sa marge pondérée dépend des degrés effectifs D_i et F_i sous la forme
   [tF_i+t²(D_i−F_i)]/t^(3σ_i). Les bornes 0≤F_i≤D_i sont déduites.
5. Dès q≥48, t≤1+1/(2q) et q+5/8≤λ_q≤q+3/4. Les quatre cas d’un
   degré entier trop petit ou trop grand, en groupe bas ou haut, donnent
   |ρ_i|≥1/8. Un seuil commun contredit alors la borne de résidu et force
   D_i=q+σ_i. L’équilibre individuel est une conclusion.
6. Les permutations canoniques sont construites par équivalences de fibres
   de même cardinal. Leur direction est labels canoniques vers labels
   originaux. La norme et la masse utilisent trois permutations indépendantes ;
   aucune préservation supplémentaire des sous-catégories marquées n’est requise.
7. Les deux couches sont les restrictions effectives aux cellules autorisées.
   Elles sont non négatives, disjointes et leur somme redonne le tenseur.
   La formule stationnaire antérieure n’est appliquée qu’après la preuve
   de l’équilibre individuel. La pente scalaire fournit δ_i²≤33554432K.
8. Pour tout q, 45δ_i est un entier calculé à partir du degré naturel
   de première couche. Les tables entières bornées forment un ensemble fini ;
   leur image par division par45 contient tous les profils obtenus.
   Aucun solveur, grille exploratoire ou restriction de congruence n’intervient.

## Limites maintenues

La famille finie est un surensemble des profils réalisables ; il n’est pas
prétendu que chacun de ses éléments soit réalisé. La stabilité ne force pas
la positivité des cellules centrales. Taylor/hessienne, faisabilité des
profils limites, extraction compacte et récupération restent à formaliser.
La borne inférieure asymptotique doit couvrir les limites singulières ;
l’égalité locale ne doit être revendiquée que sous ses hypothèses positives.
Le contre-exemple historique pour une limite déconnectée est conservé.

La limite tensorielle complète, son raccord causal, les conséquences et le
rattrapage historique restent ouverts. Les 262 affirmations scientifiques,
le manuscrit et le PDF ne changent pas. Les échecs et avertissements des
tentatives intermédiaires restent archivés. Aucune priorité historique,
publication ou contre-revue indépendante n’est annoncée.

Rapport : `validation_013/verification.json`, SHA-256 12bbec1489b7280d9003dcd0ae850f0198376f349a31afe9ae25452da1a93814.
Les deux lots de 50 et 103 modules ont duré 388.6580579799993 s et 315.77054528499866 s. Les 221 entrées figées, les 205 entrées du précédent jalon et les 4976 fichiers historiques protégés sont conservés.
