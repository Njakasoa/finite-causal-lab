# État reprenable — 10 octobre 2026

**Objectif actif : « continuer jusqu’à ce qu’on a un percée majeur ».**
La huitième boucle apporte une borne constructive en dimension générale,
avec ordre optimal et certificats indépendants. L'objectif de percée majeure
reste ouvert : priorité et portée ne sont pas établies. Aucun blocage ni
autorisation manquante. Même cible C3 et contrat de préparation commune.

## Huitième boucle : écart entier, dimension générale et ordre optimal

La relaxation globale est connue : Ben-Shimon–Eisner–Hoory, préprint
arXiv:2607.17895v1 du 20 juillet 2026, théorèmes 1.4–1.5, preuves lues.
Pour n=mq+r, renommer les groupes (g,D),(l,F), gD<=lF, degrés q/q+1.
Avec t=gD/l, lambda est la racine positive de z²−(F−t)z−Dt.
Pour toute matrice entière admissible, M(n,m)>=lambda. Égalité si et
seulement si l divise gD ; les blocs équitables caractérisent tous les
minimiseurs dans ce cas. Cela couvre les familles quadratiques m3,
la demi-résidue pour m pair (tous q) et n=m²−1. Attribuer ces résultats.
Voir proofs/dimension_general_extrema.md et literature/round8.md.

Complément quantitatif : pour q>2m,
0<=M−lambda<=1/[4q²(q−2m)]. Pour q>=4m, avec s=M^(-2),
1−q^(-4)<=s/lambda^(-2)<=1 et lambda^(-2)−s<=q^(-6).
Construction symétrique : X arrondi cyclique de (D/l)J ; colonnes c_j
plancher/plafond de t ; Y=floor((F−t)/l)J+diag(F−c_j−l floor((F−t)/l)).
C=[[0,X],[Xᵀ,Y]] garde exactement les marges ; E=C−A* a norme <=2m.
Le vecteur de Perron à deux niveaux donne vᵀEv=0 et ||Ev||²<=1/(4q²).
Le complément de Schur donne la borne. Outils d'arrondi et de perturbation
connus ; l'écart additionnel des entrées entières est la cible distincte.

Ordre optimal : pour m3, r1/q pair ou r2/q impair, les cubiques exactes
donnent q³(M−lambda)->4/81, q⁴(1−lambda²/M²)->8/81 et
q⁶(lambda^(-2)−M^(-2))->8/81. Ne pas annoncer la constante générale 1
comme optimale, ni une constante positive pour chaque famille sans preuve.
Preuve proofs/integer_gap_asymptotics.md, relue par root, counterexamples
et literature. Pas de formalisation compilée ni de nouveauté établie.

Validation globale : 126 tests PASS en 9,472 s, total 18,189 s ; journal
reports/round8_validation.log. Trois optima m4,n9/10/11 couvrent exactement
12 302 424 matrices via exclusions de marges et 2 103 tables énumérées.
Valeurs carrées : (7+sqrt13)/2, (9+sqrt17)/2, plus grande racine de
z⁴−15z³+61z²−39z+1. Types : 1,3,1 ; multiplicités : 96,648,576.
Cinq constructions jusqu'à dimension dix passent 35 mineurs dominants
rationnels directs, en plus des identités de résidu. Audits : 17 et 16
altérations rejetées. Aucun nouveau transducteur opérationnel compté.
Sources et archives régénérées sans réécriture, empreintes contrôlées.
Registre FCL-043 à FCL-046. Noyau src inchangé, aucune dépendance nouvelle.

## Septième boucle : trois états, toutes les sommes

Poser M(n,m)=min ||A||_2 sur matrices entières non négatives m×m de somme n.
À deux tours, succès s=M^(-2). La preuve integer_matrix_extrema.md détermine
M(n,3) pour tous n>0, sans supposer l'équilibre des marges : elle l'impose
par une exclusion utilisant la somme des carrés des degrés.

n<=3 : M=1 ; n=3q : M=q ; n5 : M=2cos(pi/7).
Pour n=3q+1,q impair : M=(q-1+sqrt(9q²+14q+9))/4.
Pour n=3q+2,q pair positif : M=(q+2+sqrt(9q²+4q+4))/4.
Pour n=3q+1,q=2h,h>=1 : M est Perron de
[[0,h+1,h],[h+1,0,h-1],[h,h-1,1]], polynôme
z³-z²-(3h²+2)z-(2h³-h²-4h-1).
Pour n=3q+2,q=2h+1,h>=1 : M est Perron de
[[0,h+1,h],[h+1,0,h+1],[h,h+1,1]], polynôme
z³-z²-(3h²+4h+2)z-(2h³+3h²-1).
Les deux familles cubiques ont une unique orbite sous permutations
indépendantes des lignes et colonnes. Pas d'unicité générale dans les autres.

Étape décisive : la relaxation à marges équilibrées donne un quotient 2×2.
Pour les parités obstructives, la case singleton a>=1 coûte strictement trop ;
à a=0, sym(A)=C+(x+y)D/2+dL, x,y,d>=0. Le vecteur de Perron de C a un ordre
strict qui rend v^t Dv et v^t Lv positifs. Cela prouve le minimum entier,
pas seulement sa découverte dans une grille. Voir sections5.1–5.3.

n7 : M² est la plus grande racine de z³-11z²+33z-16 (~5,71871), strictement
sous le minimum binaire3+2sqrt2 (~5,82843). Le raccourci qP+reste est également
réfuté. Aucun contre-exemple à l'équilibre général des marges n'est conclu.

Famille m>=3,n=m²-1 : M=(m-1+sqrt(m²+2m-3))/2. TOUS les minimiseurs sont,
à permutations près, [[0,1^t],[1,C]], C entière non négative de taille m-1
avec toutes ses marges m-1. Preuve near_square_integer_extrema.md : extension
explicitement attribuée de Cioabă–Gupta–Marques2024, sans connexité supposée.
Relectures indépendantes : root et counterexamples pour cette famille ;
root, counterexamples et kernel pour la classification3×3.

Audit literature/round7.md : Cioabă–Gupta–Marques2024, thèse Gupta2025,
Kostić et al.2024 et Cheng–Weng2025 lus dans les passages identifiés.
Les quotients et comparaisons Perron sont connus, y compris sans connexité.
Aucun énoncé couvrant toute la classification entière3×3 n'a été identifié
par cette recherche bornée ; nouveauté NON établie. Schwarz1964 non obtenu.

Validation : python3 -B reproduce.py PASS,113tests en8,602s,total16,758s.
Journal reports/round7_validation.log. Six optima exacts n7..12 sur288925
matrices, tous blocs vides inclus ;36 matricesbinairesn7 contrôlées en plus.
19types minimaux, toutes multiplicités certifiées. Générateur récursif,
vérificateur indépendant étoiles/barres ; sept mineurs principaux entiers
et intervalles de racines rationnels. Pas de filtre sur les marges.
Trois modèles rationnels supplémentaires,23loisconditionnelles complètes.
Succèsn7=1000000000/5718709703 ; n8=732050807/5464101614.
N13/n14 : valeurs couvertes analytiquement ; pas de certificat exhaustif fini
supplémentaire. Classification numérique n14 reste exploratoire.
SHA certificate.json e192b6ad441c036a303c0a827f25a92a81461ffd61e1dd123dbb92cb4df089d8.
SHA operational_certificate.json03ab54f5f1d88609e6c07daf2cb234ec01332ea8ebbcceb5d52e7bb18a634488.
Le noyau src et les anciens certificats sont conservés. Seule l'empreinte du
lanceur racine change dans le manifeste d'entropie antérieur. Aucun effet externe.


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

## Validation et archives de la sixième boucle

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
initial des 8 entrées. Registre reports/claims.json : FCL-001 à FCL-046.

## Prochaine action précise

1. Étudier une minoration quantitative pour chaque obstruction de
   divisibilité, à m fixé. La minoration sous marges équilibrées est
   accessible par variance des sous-degrés ; il faut encore traiter
   toutes les marges pour un résultat global. Une preuve par finitude
   des contractions de lissage est en cours de rédaction/relecture
   (brouillon séparé, hors affirmations du jalon 8).
2. Ne pas refaire m3,T2 ni m4,n9/10/11, ni présenter les réalisations
   équitables comme nouvelles. La relaxation globale est déjà couverte.
3. La frontière T>=3 avec plus de trois labels demeure une autre cible ;
   la réduction hypergraphique est connue. Garder la cible actuelle tant
   qu'une extension quantitative précise progresse.
4. Auditer le complément entier de manière ciblée ; ne jamais déduire
   l'originalité ou l'importance d'une absence de résultat de recherche.

## Dépôt

Branche codex/first-milestone, Git isolé, aucun distant. Commits antérieurs
cedc528,28d0a81,60e0bc4,62a1838,1c71f85,57332a2 ; ce jalon identifié par git log -1.
Patch reports/seventh-milestone.patch basé sur 57332a2, hors suivi ; anciens
patchs conservés. Aucun push, publication, contact, paiement, licence,
installation globale, tâche planifiée ou calcul laissé en arrière-plan.
