# État reprenable — 10 octobre 2026

**Objectif actif : « continuer jusqu’à ce qu’on a un percée majeur ».**
La dernière boucle est un progrès : nouvelle initialisation uniforme sur
les préparations, théorèmes exacts, antécédent couvrant découvert, certificats
validés. Ne pas appeler cela une percée majeure acquise : priorité et portée
restent non établies. Aucun blocage ni autorisation manquante. Même cible C3.

## Contrats : ne pas les confondre

1. Préparation p fixe : Q peut être optimisé pour p, avec état initial
   indépendant du label tiré. Même Q pour toutes les politiques adaptatives.
2. Préparations quelconques : un canal E(s|i) lit i une seule fois et transmet
   un état parmi m ; mêmes E et noyaux Q pour toutes p, via E#p. Aucun accès
   ultérieur à i, aucune graine commune extérieure. C'est le contrat actuel.
3. Une graine commune accessible pendant tout l'horizon est une ressource
   persistante extérieure, traitée séparément. La préparation est choisie
   indépendamment de la graine, sauf dans la variante explicitement adverse.

Dans tous les cas, noyaux joints émission/transition dépendant du temps,
horloge externe, m états persistants ; l'enregistreur final du testeur est
illimité. L'interface modulaire choisit l'action avant la réponse. Un même
modèle garantit l'erreur face à toutes les politiques autorisées.

## Résultats actuels : toutes les préparations via un encodeur commun

Le succès s=max_(E,Q)min_iPr(i^T|E(i)) et l'erreur TV robuste1-s sont exacts
pour toutes les lois p et les politiques modulaires. Forme normale avec
T partitions (code initial compris), sans facteur initial a_i libre.
La redirection domine toutes les diagonales depuis chaque état initial ;
l'élagage conserve ensuite les succès pertinents depuis l'encodeur choisi.
Preuve : proofs/preparation_robust_encoding.md.

Écrire n=mq+r, S=(m-r)qlogq+r(q+1)log(q+1). Alors s<=exp(-TS/n).
Pour n>m,r>0, égalité iff n divise T r(q+1), avec construction rationnelle.
Si n<=m, s=1 ; si r=0, s=q^(-T). À n,m fixés, le rapport s/exp(-TS/n)
vaut1-O(1/T), par rotations connexes et courbure du dual, S=0 si n<=m.
Preuve : proofs/robust_capacity_asymptotics.md. Les erreurs tendent vers1
pour n>m ; le gain exponentiel porte sur les succès, pas un écart TV constant.

**Classification complète statique/dynamique.** Succès statique ceil(n/m)^(-T).
Gain dynamique strict iff T>=2,n>m et m ne divise pas n ; égalité partout
ailleurs. Construction à deux partitions équilibrées décalées, norme
strictement inférieure à ceil(n/m), puis prolongement temporel.
Preuve : proofs/robust_two_round_spectrum.md.

**T2.** Une matrice entière A_ab=|P_a intersect Q_b| de taille m×m et somme n
donne succès1/||A||². Optimiser sur toutes ces matrices est exact. Si n<2m,
poser L=ceil(n/(2m-n)) : s=1/[4cos²(pi/(L+2))], réalisé par une forêt de
chemins équilibrés avec bipartition m:m. Isolés permis, pas d'unicité affirmée.
Pour m2,tousn : n=2q donne1/q² ; n=2q+1>=3 donne4/(1+sqrt(1+4q²))².
Cas n<=2 exacts. Preuves robust_two_round_spectrum.md et
robust_two_state_two_round.md. En particulier n8,m5,T2 donne succès1/3.

**n3,m2,tousT.** Comptes des trois paires équilibrés par convexité symétrique ;
formules selon T modulo3 dans proofs/robust_three_labels.md. T1 succès1/2,
T2 (3-sqrt5)/2,T3 1/4,T4 (9-sqrt17)/32. La symétrie complète des arêtes
est spécifique à trois labels ; ne pas l'étendre sans preuve.

**Graine commune extérieure.** Succès min(1,m/n) à tous T, préparation
indépendante de la graine. Si l'adversaire observe la graine avant de choisir
i, E_theta min_i remplace min_i E_theta et rétablit exactement s privé.
À n3,m2,T3 : succès statique1/8, dynamique1/4, graine extérieure2/3.
Ce dernier cas n'est pas une compression admissible à deux états physiques.

## Antécédent couvrant important, à préserver dans toute présentation

Audit literature/round6.md : Frenkel–Weiner2015, Lalonde–Mande–de Wolf2023,
Bergou–Feldman–Hillery2013 lus ; distinctions canal complet/mémoire séquentielle,
enveloppe convexe/graine commune et critères de réussite explicites.

**Lu–Man arXiv1402.5402v3 déf3–4/lemmes3–4 couvre le calcul spectral de
TOUT calendrier fixé**, via alpha-normal labeling. Hypergraphe T-parti
T-uniforme : sommets=blocs temporels, arêtes étiquetées=labels, poids
incidence=probabilités. Multiplicités et composantes vérifiées explicitement.
Avec Lambda=max T sum_e d_e^(1/T)prod_v x_v, sum x_v^T=1, succès normalisé
=Lambda^(-T). Convention Lu–Man rho=(T-1)!Lambda. Le coût antérieur vaut
C_P(d)=Lambda^T quand la première partie est un singleton ; à T2,
A_ab=sum_(e reliant a,b)sqrt(d_e). d≡0 séparé avec C(0)=0.
Preuve et attribution : proofs/partition_hypergraph_bridge.md.

Le minimum spectral du chemin est classique, lu avec preuve dans Csikvári,
On a poset of trees, cor4.8(a),p9. Attribution historique Lovász–Pelikán1973,
original inaccessible. Donc les formules spectrales ne constituent pas en
elles-mêmes un nouvel outil. Le maillon opérationnel et l'optimisation
combinatoire sous contraintes de parties restent les cibles à auditer.
Aucune nouveauté conclue d'une recherche sans résultat ; pas Lean compilé.

## Validation et archives

Commande python3 -B reproduce.py : PASS, 101 tests en 3,542 s,total7,554 s.
Journal reports/round6_validation.log ; revue reports/round6_review.md.
Six modèles privés,28 lois conditionnelles complètes,3 extrema adaptatifs
indépendants (820 nœuds par préparation),1 contre-exemple à graine séparé.
Les deux modèles spectraux donnent13 lois ; racines à 80 bits et matrices
rationnelles. Les 16 nouveaux tests vérifient aussi les données altérées.

Vérificateurs sans imports des générateurs ou de src ; le lecteur de lois
est partagé entre les deux vérificateurs indépendants. Optimalité universelle
conditionnelle aux preuves analytiques, pas prouvée par les seules instances.
Régénération temporaire, octets et provenance contrôlés sans réécriture.
Le noyau src et les anciens certificats restent inchangés. Seule l'empreinte
de reproduce.py change dans experiments/round4/entropy_provenance.json.

SHA256 round6 :
- certificate.json :14035c4b0012e37084759772f627b8af1778e175d427fb59ec660c2db8d9a151
- shared_seed_certificate.json :6505474feb5b84ae1c9404551b7f8db8ff50b84d251e016e4c52203bc614d9d5
- spectral_certificate.json :cf52bd1bb4d5eb955a5961486fd458d050aafbfb26929402d80fca3269dcc25b

## Acquis antérieurs conservés

Préparation fixe p : coût concave symétrique et préfixe optimal tous horizons
par majorisation. n=m+1 pondéré : étoile optimale tousT ; avantage dynamique
à un horizon iff p_(m-1)<p_m+p_(m+1), seuil inclus dans la branche sans gain.
Tous n>m,p fixés : étoile éventuellement optimale ; sum_(i<=m)max(p_i,c)=1,
B=sum log(c/p_i)_+, gain résiduel ~cB exp(-1-B/2)(B/N)^N/N, N=T-1.
Preuves majorization_prefix.md,nonuniform_*.md ;85 tests au jalon précédent,
81 témoins pondérés,40 optima encadrés (27 statiques,13 gains dynamiques).

Capacité uniforme C>=K exp(NS/K), égalité arithmétique K|Nr(q+1) ; ratio
hors divisibilité<=2/(e log2) et tend vers1. Optima uniformes n=m+1,m+2
pour tousT, n=m+3,T3 exact. Quatre familles rationnelles, quatre sélections
étoile et exclusion globale n5,m2,T3 : intervalle de largeur<10^-6.
Les 34 cas,4 régimes,10 histogrammes,256 paires et tout round5 passent encore.

Audits antérieurs conservés : rang1 Kubjas–Rosen connu ; reset Yang2023 sous
KL, TV locale Wu–Noé2010 ; sMPS/NTT positives et compatibilité des coupures.
OpenAI catalogue au commit fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb, audit
initial des 8 entrées. Registre reports/claims.json : FCL-001 à FCL-038.

## Prochaine action précise

1. Exploiter l'antécédent positif : auditer l'optimisation extrémale des
   multihypergraphes T-partis avec taille de chaque partie bornée. Ne pas
   réinventer alpha-normal labeling ni relancer tout l'audit initial.
2. Frontière quantitative concrète : T2,n>=2m,m>=3. La matrice entière
   minimale reste à caractériser. Commencer n7,m3 et n8,m3 avec énumération
   bornée des compositions de n en 9 cellules et bornes spectrales rationnelles
   certifiées couvrant TOUTES les matrices, pas seulement des formes équilibrées.
   Comparer les cas trouvés à une proposition générale avant de coder trop.
3. Autre frontière : T>=3 avec plus de trois labels ; choisir une question
   combinatoire précise suggérée par la réduction hypergraphique, pas un
   nouveau vocabulaire. Préserver les limites d'horloge et de graine.
4. Réexaminer la forme normale pour des cibles non constantes seulement si
   l'extension reste contrôlée ; aucune généralisation implicite à toutes
   les sources physiques, au quantique ou à une mémoire finale bornée.

## Dépôt

Branche codex/first-milestone, Git isolé, aucun distant. Commits antérieurs
cedc528,28d0a81,60e0bc4,62a1838 ; ce jalon identifié par git log -1.
Patch reports/fifth-milestone.patch basé sur 62a1838, hors suivi ; anciens
patchs conservés. Aucun push, publication, contact, paiement, licence,
installation globale, tâche planifiée ou calcul laissé en arrière-plan.
