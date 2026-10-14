# Contre-expertise globale du laboratoire *finite-causal-lab*

**Rapport de rapporteur indépendant.** Il est établi sur le seul dossier fourni (instantané G032), sans accès au dépôt, sans outil et sans navigation.

---

## 0. Périmètre, méthode et limites de ce rapport

**Ce que j'ai relu ligne à ligne et contrôlé à la main :**

- le manuscrit 0.8-local en entier ;
- `semantics.md`, `memory_minimax.md`, `preparation_robust_encoding.md`, `general_horizon_integer_margins.md` (GH) ;
- `eventual_layer_construction.md` (EC), `eventual_integer_structure.md` (ES), `eventual_layer_counterexamples.md` (EL) ;
- `population_balancing_global.md` (PB), `degree_six_integer_gap.md` (D6), `nonperiodic_sharp_integer_gap.md` (NP53) ;
- `universal_degree_thirty_two.md` (DG54), `fixed_horizon_algebraicity.md`, `irrational_profile_energy.md`, `rational_pencils_and_quadrics.md`, `global_minimal_profile_question.md` ;
- les cinq fichiers Lean fournis, les quatre notes de portée Lean, l'audit de clôture et les audits bibliographiques ;
- les 262 entrées du registre, en survol critique.

**Contrôles arithmétiques effectués moi-même.** Tous concordent :

- Normalisations du manuscrit :
  - $c=g/V=(45/64)/2=45/128$ ;
  - $\Gamma=c^2/32=2025/524288$ ;
  - limite de la hessienne, $-\tfrac{16}{9}L_B$ (diagonale $-32/9$) ;
  - constante de courbure $1/(16m^2T^2)=1/36864$ ;
  - arithmétique de $C_0$ et seuil $q\ge 7200$ ;
  - masses du tableau du certificat (sommes 2 et 14) ;
  - charges du profil canonique (sommes nulles par mode et sur les hauts) ;
  - $N_0\approx 7{,}911$.
- La positivité des quatorze écarts duaux découle bien des seuls ordres $0<z,u,w<x$.
- La classe $q\equiv7\pmod{45}$ est obstructive. Le critère GH.5 appliqué à $(16,3,10)$ donne l'atteinte exacte seulement pour $q\equiv5\pmod{45}$ : c'est cohérent avec $C>0$.
- La formule commensurable FCL-079 redonne exactement $1/128$ et $1/81$ (FCL-076), ainsi que $0$ et $1/(8T^2)$ (FCL-081). C'est un bon indice de cohérence interne.

**Ce que je ne peux pas évaluer faute de texte :**

- les preuves générales IG (`integer_gap_limit.md`), FD (classification des 115 circuits), CS, UD et BX ;
- tout le programme d'exclusion de cartes (FCL-181 à 262) ;
- les certificats JSON et les vérificateurs ;
- le calcul effectif d'irréductibilité modulo 53, l'isolation de Sturm et les valeurs de $x,z,u,w,\tau$ ;
- les sources Lean hors des cinq fichiers fournis, notamment l'encodage `DegreeSix.Tensor` du cœur D6, et donc la fidélité des signatures G017/G022 au texte ;
- les textes primaires eux-mêmes : je ne dispose que des audits.

Je n'affirme rien sur une source que je n'ai pas lue.

**Bilan de la recherche d'erreurs.** Dans les textes relus, je n'ai trouvé **aucune erreur mathématique démontrée** dans la chaîne principale. Les objections qui suivent sont de trois natures : des incohérences documentaires démontrées, des lacunes réelles d'assemblage, de portée ou de statut de revue, et des questions ouvertes. Cette absence d'erreur trouvée par un relecteur sans outil ne remplace pas une relecture humaine experte, qui n'a jamais eu lieu (voir R9).

---

## 1. Le problème scientifique et la séparation des statuts

### 1.1 Reformulation

**Question initiale.** Combien de mémoire persistante faut-il pour qu'un simulateur causal fini reproduise, à erreur TV minimax donnée, un processus avec actions et observations ? Le simulateur doit servir sous toutes les politiques adaptatives et pour des préparations quelconques, le testeur gardant tout le transcript.

**Ce que le laboratoire a réellement traité.** La question générale a été spécialisée très tôt (FCL-031) à une seule famille de sources : la *mémoire d'un label*.

- Une préparation $i\in\mathbb Z/n$ est lue une fois par un encodeur commun $E$.
- La source idéale répond $i+u_t$ à chaque tour.
- Un transducteur commun à $m$ états, avec horloge externe gratuite, doit reproduire $i^T$.

Dans ce modèle, le succès robuste vaut exactement $\nu(A)^{-T}$, minimisé sur les tenseurs entiers $A\ge0$ de format $m^T$ et de masse $n$. Ces tenseurs sont les calendriers de $T$ partitions, et $\nu$ est la norme multilinéaire $\ell_T$ (rayon H d'un multihypergraphe $T$-parti).

**Le régime asymptotique.** $m$ et $T$ sont fixés et $n=mq+r\to\infty$ : le nombre de labels croît, la mémoire reste fixe. Tout le programme après le tour 13 porte sur l'écart entier $M_q-\lambda_q$, où $\lambda_q$ est la relaxation à cellules réelles et marges entières (GH).

### 1.2 Séparation des statuts

| Statut | Contenu (selon le dossier et mes vérifications) |
|---|---|
| **Établi analytiquement, preuve relue par moi sans défaut trouvé** | Réduction aux calendriers (manuscrit, prop. normale ; PR §§2 et 6) ; GH.1–GH.2 (relaxation, classification, critère GH.5) ; EC et ES (construction en $O(q^{-3})$, structure éventuelle de tous les minimiseurs, $m,T,r$ fixés) ; pour l'instance $(16,3,10)$ : lemme scalaire, courbure globale, majorant entier, stabilité des quasi-minimiseurs, identification variationnelle (prop. IG), PB, certificat dual, degré 6, corps nécessaire (NP53.1), rayon (NP53.3), séparation en hauteur (NP53.4), non-semilinéarité (NP53.5–6) ; DG54 (borne 32), sous réserve de CS et UD non fournis |
| **Établi analytiquement selon le registre, texte non fourni** | IG général (FCL-075) ; FD/AW (degré ≤ 6 à $T=3$, FCL-178–180) ; BX (calcul exact en temps polynomial, FCL-157) ; CS/UD ; tout le programme de cartes |
| **Vérification exacte finie (non rejouée par moi)** | Certificat D6 (racine isolée, rang, irréductibilité modulo 53) ; classifications finies FCL-055/060/064/069 ; certificats Bernstein des cartes |
| **Lean compilé, portée précise (G032 accepté)** | Cœur D6 : vrai minimum entier, limite de degré 6 sur la classe $7\bmod 45$, minimax causal à 16 états et 3 tours (G003, G009, G017, G022–G025) ; PB général éventuellement CP (G028) ; NP53.1 conditionnel et séparation en $\mathrm{den}^{-6}$ (G029) ; FCL-061 (G030–031) ; GH.5 tensoriel avec écart strict (G032) ; contre-exemples FCL-083 et FCL-135 |
| **Lean compilé séparément, NON accepté globalement** | Composants FCL-071/072 : arrondi constant par couche, estimations de racine, structure des quasi-minimiseurs **sous l'hypothèse explicite** d'un majorant en $C/q^3$. La courbure globale prend Poincaré en hypothèse |
| **Ouvert** | Valeur entière exacte dans les classes obstructives à $q$ fini ; degré maximal ($6\le\cdot\le32$) ; classification de la rationalité ; horizon croissant avec $q$ ; pont causal général formalisé ; toute source autre que la mémoire de label ; correspondance historique exhaustive |

### 1.3 Le changement de question autour de D6

La chronologie du registre montre trois phases.

**Avant D6 (tours 22 à 50) : un programme de preuve de rationalité.**

- FCL-101 : degré borné par $D(T)$.
- FCL-106/107 : rationalité à $T=2$.
- FCL-115 : une énergie irrationnelle *à profil fixé*, mais une constante globale nulle.
- FCL-139/140 : rationalité si $rf_H$ est entier, puis PB.
- FCL-178–180 : degré ≤ 6 à $T=3$.
- FCL-181 à 214 : exclusion systématique des faces et supports susceptibles de porter de l'irrationalité. FCL-190 l'écrit en clair : « une éventuelle irrationalité globale nécessite désormais une moyenne strictement centrale ».

L'objectif implicite était donc la conjecture « toutes les constantes IG sont rationnelles », au moins à $T=3$.

**D6 (FCL-218, tour 52) réfute cette conjecture** par une constante de degré exactement 6 à $(16,3,10)$, $q\equiv7\pmod{45}$. Le témoin vit précisément sur une carte du catalogue (SC51[113]+, FCL-259).

**Après D6, la question s'est fragmentée en quatre directions, sans terminal unique :**

1. Conséquences arithmétiques : corps des optima, incréments fixes, Presburger (NP53).
2. Degré maximal : borne universelle 32 (DG54) contre l'exemple 6, puis recherche de circuits de rang 5 à $T=4$ (FCL-226–230), sans résultat au-delà de 6.
3. Reprise du catalogue de cartes à $T=3$ (FCL-235–262). Son but n'est plus énoncé : « alignement », « H0∪H1 », « rationalité centrale générale ».
4. Formalisation Lean et rattrapage des 262 entrées.

Ma lecture : l'objet scientifiquement saillant est passé de « rationalité universelle » à « algébricité de degré borné, calculabilité exacte et irrationalité effective ». C'est un bon déplacement. En revanche, la phase 3 n'a pas été reformulée en fonction de ce déplacement (voir R7 et R8).

---

## 2. Solidité mathématique

### 2.1 Points vérifiés et solides

**Quantificateurs et interface.**

- L'ordre $\inf_{E,Q}\sup_{i,\pi}$ est explicite partout.
- Les mélanges de préparations sont couverts par convexité.
- Les politiques randomisées sont couvertes par conditionnement.
- La graine publique est traitée comme une autre classe de ressources (PR §7). Le contre-exemple $n=3$, $m=2$, $T=1$ (succès $2/3$ contre $1/2$) justifie de l'exclure.
- La borne inférieure par la politique nulle, puis la bijection causale $y_t=z_t+u_t$ (PR §6, manuscrit prop. normale), sont correctes.
- La réduction aux formes normales (encodeur déterministe, redirections rétrogrades, redistribution des émissions hors bloc) est correcte. Elle ne concerne que les mots constants, ce qui suffit puisque la cible est déterministe.

**Bord et singularités.** C'est le point le mieux traité du dossier.

- La courbure globale (manuscrit lemme courbure, EC.14–17, `GeneralTensorGlobalCurvature.lean`) passe par AM–GM sur les racines carrées. Elle vaut jusqu'au bord des simplexes, sans dérivée aux coordonnées nulles.
- L'énergie étendue $F=+\infty$ hors de l'image est gérée par la définition variationnelle.
- Le minorant liminf (éq. liminf) est établi avant toute égalité. L'égalité n'est revendiquée que pour une limite strictement positive.
- Les faces singulières sont atteintes par régularisation $B_\eta$, avec $F(B_\eta)\le F(B)/(1-\eta)$ et semi-continuité inférieure. L'ordre des limites est explicite.
- Le contre-exemple FCL-077 (constante réelle $27/320$ contre $\Phi=27/640$) justifie que cette prudence n'est pas cosmétique.

**Stabilité de tous les quasi-minimiseurs** (lemme near, ES). La chaîne se tient, sans hypothèse initiale de support, de connexion ni d'équilibre :

- moyenne de puissances $P=T/(T-1)$ ;
- ensemble fini de lissages ;
- Jensen strict en $c/q^2$ contre un écart en $K/q^3$ ;
- défaut de sécante $\ge(z-1)^2$ ;
- gain tangent en $\Omega(q^{-1})$ ;
- gradient résiduel exact.

L'identité d'Euler (homogénéité de degré $1/T$ par mode) est correctement utilisée pour la dérivée dans la direction $e_v-p^*_t$.

**Identification variationnelle (prop. IG, instance D6).**

- La substitution $x=-(3c/16)p$ donne bien $\Gamma(2\delta\cdot p-p^\top L_Bp)$.
- La récupération $A_q=A_0+tH_0+jDB$ conserve les marges de chaque couche, parce que $d^*(q)$ est affine de pentes $u_v$.
- La borne $F\ge\|\delta\|^2/3$ découle de $L_B\le3I$ et rend la liste de profils finie.
- Le passage de 60 classes modulo 2700 à la classe modulo 45 est légitime. L'ensemble $\mathcal D_s$ ne dépend de $s$ que par les parties fractionnaires de $d^*(s)$, donc par $s\bmod45$. Le manuscrit devrait le dire explicitement plutôt que de s'appuyer seulement sur PB.

**Certificat D6.**

- La preuve d'optimalité contre tout $B\in\mathcal P$, invariant ou non, est correcte. Les minorants affines sont cellulaires, le potentiel est invariant par échange des deux modes A, et les marges de couche sont fixées.
- Le degré de la *valeur* est établi séparément de celui du paramètre, par le rang de $1,E,\dots,E^5$ dans $\mathbb Q(\theta)$. C'est la bonne obligation.

**NP53.** Ces résultats sont corrects mais élémentaires une fois D6 et la prop. IG acquis.

- NP53.1 : élimination de Gauss sur $K$ ; l'énergie est indépendante de la solution par symétrie de $A$.
- NP53.3 : marges affines appartenant à $\{q_j,q_j+1\}$ infiniment souvent, d'où la pente 1 et une orientation fixe.
- NP53.4 :
  - la diagonale de $R^\top L_BR$ vaut 4 ;
  - Hadamard s'applique aux matrices PSD ;
  - $c\in\tfrac1{45}\mathbb Z^{45}$ ;
  - Liouville est appliqué sur $[0,5]$.
- La borne de hauteur $\mathrm{den}\le2025(4N)^{45}$, qui reste une *hypothèse* en Lean, est démontrée analytiquement dans le manuscrit. L'écart concerne uniquement la formalisation.

**DG54.** L'argument me paraît correct sous ses dépendances :

- échange minimax $\min_B\sup_x=\sup_x\min_B$ par Sion ($B$ compact convexe, objectif linéaire en $B$, concave en $x$) — l'échange n'est pas nommé dans le texte et devrait l'être ;
- $E=1/\rho$ ;
- compte de Nie–Ranestad $2^a\binom{k}{a}$ (fonction symétrique homogène complète en $a+1$ variables de degré $k-a$) ;
- spécialisation le long de $\varepsilon\to0$ après extraction de la plus grande puissance commune de $\varepsilon$.

Je ne peux pas vérifier la réduction à $\dim W\le5$ (CS, UD), qui porte toute la constante 32.

### 2.2 Objections numérotées

**R1 — Lacune réelle (assemblage et portée), manuscrit 0.8.** Le paragraphe « Statut de cette version » et la §sec:lean introduisent un énoncé général : GH.5 tensoriel pour tout $m,T\ge2$, $0<r<m$, plus la classification FCL-061. Cet énoncé n'a ni numéro, ni preuve dans le texte ; seule la compilation est invoquée. Il est étranger au titre et au théorème principal, qui ne l'utilise pas. Un lecteur ne peut pas le vérifier. **Action :** le retirer, ou l'énoncer et le prouver en annexe comme résultat auxiliaire.

**R2 — Incohérences documentaires démontrées.**

1. `claims.json` FCL-218 (« priorité historique, portée majeure externe et formalisation compilée non établies ») contredit le manuscrit 0.8 et la ligne G017 du tableau : « Vraie limite de $q^3(M_q-\lambda_q)$ sur toute la classe $7\bmod45$, avec constante de degré exactement six ». Le registre porte `audit_date 2026-10-11`, mais FCL-061/062 y citent déjà `validation_032` du 13 octobre. La synchronisation est donc partielle.
2. La §sec:lean du manuscrit cite le temps de rejeu « 105,275 secondes » et les comptes de G026 juste après G032. Le README donne 44,393 s pour G032. Le paragraphe est périmé.

**Action :** resynchroniser le registre et purger l'historique G025/G026 du manuscrit.

**R3 — Question (correspondance d'encodage).** Le cœur D6 est compilé dans l'espace de noms `DegreeSix.Tensor` (G017, G022), alors que GH.1 et GH.5 le sont dans `DegreeSix.GeneralTensor` (G030–G032). Le dossier ne montre aucun théorème compilé identifiant le $M_q$ et le $\lambda_q$ spécialisés de D6 avec `integerMinimum 16 3 q 10` et `relaxedMinimum 16 3 q 10`. Le manuscrit juxtapose les deux sans dire s'ils sont prouvés égaux. Ce n'est pas une erreur, mais une affirmation de cohérence implicite non certifiée.

**R4 — Lacune réelle (Lean FCL-071/072).** Trois éléments manquent encore à la chaîne formelle :

- `finite_gh_eventual_integer_minimizers_of_upper_bound` prend `hupper` en prémisse ;
- `norm_le_reference_add_residual_square` prend `hgraph` (Poincaré pondéré) en prémisse ;
- `finite_gh_constant_integer_reference` donne $|A_e-C_e|\le|\mathrm{Cell}|+1$, mais le gradient résiduel en $O(1/q)$ au point de référence, Poincaré avec constante explicite sur les couches complètes, et l'assemblage final ne sont pas compilés.

Le théorème formel des quasi-minimiseurs ne contient pas non plus la bornitude des profils (FCL-073, EL.1), indispensable à IG. Le registre est honnête (« aucune formalisation compilée »). En revanche, la phrase du README, « des composants nouveaux FCL071/072 compilent séparément », ne doit être lue que comme une préparation.

**R5 — Lacune d'exposition (réel/entier, sens opérationnel).** Le résumé annonce « une obstruction aux couplages limites rationnels », ce qui reste un énoncé sur un objet continu. Le corollaire opérationnel naturel n'est pas énoncé, alors qu'il découle immédiatement de la prop. IG et de PB :

> Tout point d'accumulation des fréquences $A_q/q$ de calendriers entiers *exactement optimaux* (après extraction d'un profil constant) est un couplage optimal, donc a une coordonnée irrationnelle.

Il est démontrable en quelques lignes et donne au théorème du corps un contenu sur les objets entiers réels. **Action :** l'ajouter.

**R6 — Lacune de vérifiabilité, manuscrit §3.1.** « Les quatorze masses sont strictement positives. » Pour $1/5-\theta$, $1/15-\theta$ et $\theta$, cela se lit sur l'intervalle de $\theta\approx0{,}0265$. Mais $\tau$, $2/5-\tau$ et $2/3-\tau$ dépendent de $x,z,u,w$, dont ni les numérateurs ni les encadrements ne figurent dans le texte (« conservés dans les données exactes jointes »). **Action :** donner des encadrements rationnels de $x,z,u,w,\tau$ en annexe.

**R7 — Question (cohérence interne du registre).** FCL-178–180 affirment, à $T=3$ et pour *tous* les paramètres IG, valeur et témoins dans un corps de degré ≤ 6. Or :

- FCL-233 (instance $m9T3r4$) établit conditionnellement un degré ≤ 12 ;
- FCL-262 établit conditionnellement, localement, un degré ≤ 6 sur quatre cartes $T=3$.

Si FD/AW tiennent, ces deux résultats sont redondants sur la question du degré. S'ils sont nécessaires, FD est moins fort qu'énoncé. Je ne peux pas trancher sans `full_three_round_degree.md`. Le manuscrit ne dépend pas de FD, mais FCL-218 invoque « borne FD atteinte ».

**R8 — Lacune réelle (programme) : le catalogue de cartes post-D6.** Le registre affiche, à $T=3$ :

- 136 supports indépendants sur 154 encore ouverts (FCL-261) ;
- 450 obligations signées sans plafond ;
- 158 supports sans circuit ;
- les populations absentes ;
- le raccord global.

Aucun théorème terminal n'est formulé. FCL-157 (BX) affirme déjà un calcul exact, théorique et en temps polynomial, de chaque constante, ce qui rend la rationalité de toute classe donnée *décidable*. Classer les supports n'ajoute donc aucun pouvoir de décision, seulement de la structure. FCL-259 (« correction du suivi récent 113 sans réalisation ; degré 6 causal déjà connu au labo ») montre que le programme a perdu la trace de son propre résultat principal.

**R9 — Lacune réelle (statut de revue).** Toutes les « relectures indépendantes », « contre-revues » et « trois relectures internes » sont faites par des agents du même pipeline (Sol 6.1 Max, Claude Opus 5.5 High, « root »). Aucune relecture humaine experte n'est documentée. Le vocabulaire du registre surestime l'indépendance. Pour une publication, c'est la lacune la plus importante.

**R10 — Surévaluation de portée, théorème Presburger.** Le théorème 6.1 est une reformulation logique du théorème 5.1 : un rayon d'optima a une limite rationnelle, or $C$ est irrationnel, et Ginsburg–Spanier fait le reste. Il est correct mais n'a pas sa place au même rang que le théorème principal dans le résumé. Il faut le présenter comme un corollaire.

**R11 — Question de cadrage (mémoire, horloge, échelle).**

- L'horloge est externe et gratuite : une implémentation stationnaire demanderait $3\times16$ états.
- La « mémoire finie » est fixe pendant que l'alphabet $n=16q+10$ croît.
- L'effet opérationnel est un déficit relatif de succès d'ordre $3Cq^{-4}\approx0{,}035\,q^{-4}$.

Rien de cela n'est faux, et le manuscrit le dit en partie. Mais un lecteur venu de la simulation causale y verra un effet négligeable. L'intérêt réel est arithmétique et combinatoire, pas opérationnel.

**R12 — Question (minimalité et contexte de l'exemple).** Pourquoi $(16,3,10)$ ? Le dossier signale un premier candidat $(l,r,a,b,s)=(4,7,2,1,+)$ rejeté par parité, sans documenter la zone balayée. Un rapporteur demandera :

- existe-t-il une constante irrationnelle pour $m<16$ à $T=3$ ?
- quelle fraction des classes est irrationnelle ?

À $T=2$, la rationalité est affirmée (FCL-106/107, analytique seulement). Il faut le rappeler pour situer $T=3$ comme premier horizon possible.

**R13 — Hygiène du registre.** FA/FCL-101–102 (degré $(4T+1)^{O(4^T)}$, algorithme polynomial en la valeur de $m$) sont subsumés par DG54 et BX mais restent sans mention « superseded ». FCL-003 et FCL-007 sont correctement marqués « réfuté ». Le registre mélange de plus preuves et provenance (noms d'agents, délais, budgets), ce qui est du bruit pour un lecteur.

### 2.3 Lacunes d'assemblage entre phrases du manuscrit et théorèmes compilés

| Phrase du manuscrit | Couverture réelle |
|---|---|
| Théorème 1.1 (limite de degré 6) | G017 selon le tableau ; encodage non vu par moi (R3) |
| Proposition 1.2 (réduction aux calendriers) | G022 pour D6 ; portée exacte de la classe de politiques et de simulateurs non vérifiable |
| Théorème 4.1 (corps) | Noyau conditionnel G029 (égalité énergétique en hypothèse) ; le corollaire « aucun optimal rationnel » demande le raccord PB↔COUPL001, trivial mais non montré comme assemblé |
| « Le témoin atteint le degré minimal » | Analytique (trivial) ; Lean le déclare ouvert ; le manuscrit le dit |
| Théorème 5.1 (liminf strict) | Analytique ; Lean ne couvre que la rigidité affine sous hypothèse de proximité |
| Théorème 5.2 (hauteur) | Analytique complet ; Lean conditionnel à la hauteur |
| Théorème 6.1 (Presburger) | Analytique |
| Statut 0.8, GH.5 général | Lean seulement, sans preuve dans le texte (R1) |

---

## 3. Nouveauté : connu, possiblement spécifique, non revendicable

Je m'appuie uniquement sur les audits fournis, sans avoir lu les sources.

**Vraisemblablement connu (les audits l'attribuent correctement) :**

- sémantique et programmation dynamique max-somme (Vaudenay, Maurer) ;
- bornes de bisimulation (Bian–Abate, Haesaert et al.) ;
- approximation produit d'une diagonale à $T=2$ (Aaronson et al., Ganardi) ;
- région diagonale pour tout $T$ (Kubjas–Rosen, Kahle et al., selon FCL-004) ;
- pont spectral calendrier ↔ rayon H (Lu–Man, pondérations α-normales) ;
- relaxation matricielle $T=2$ (Ben-Shimon–Eisner–Hoory, préprint de juillet 2026) ;
- ordre convexe discret (Courtois–Denuit) ;
- réalisation de marges (Gale) ;
- proximité entière (Cook–Gerards–Schrijver–Tardos) ;
- stabilité AM–GM (Aldaz) ;
- $c$-optimalité contrainte (Sagnol) ;
- symétrisation par groupes (Giovagnoli–Pukelsheim–Wynn) ;
- semilinéaire ⇔ Presburger (Ginsburg–Spanier) ;
- irrationalité comme obstacle aux plans exacts (Zheng, rapportant Kunert–Martin, non lu par le laboratoire).

**Le degré 6 lui-même n'est pas revendicable.** Il faut distinguer trois objets :

- **Degré critique générique 6** : degré ED de la quadrique déterminantale $2\times2$ sous métrique générique (Draisma et al., ex. 7.2 ; Ottaviani–Spaenlehauer–Sturmfels, table 1). Le faisceau de D6 et la relation $zu=xw$ relèvent exactement de cette géométrie. Un degré 6 est donc *attendu* dès que la structure « une quadrique de rang ≤ 4 sous métrique rationnelle non standard » est identifiée.
- **Degré de la valeur réelle sélectionnée** : $[\mathbb Q(E_*):\mathbb Q]=6$, démontré séparément. C'est l'obligation propre de D6.
- **Degré minimal du témoin** : par NP53.1, tout corps d'un couplage optimal contient $\mathbb Q(E_*)$. Le témoin vit dans $\mathbb Q(\theta)=\mathbb Q(E_*)$, donc 6 est minimal.
- Quant à 32 (DG54), c'est un compte générique de points critiques complexes. Ce n'est pas un degré observé, et sa finesse est inconnue.

**Possiblement spécifique (aucun antécédent couvrant identifié dans le périmètre audité, ce qui n'établit rien) :**

- l'écart entier en $q^{-3}$ pour $T\ge3$ et la structure éventuelle de *tous* les minimiseurs entiers (EC/ES) ;
- l'identification de la limite par une énergie de type $c$-optimalité à marges de couche séparées, avec récupération entière et traitement des faces singulières (IG) ;
- l'équilibrage PB, avec retour exact au système initial après dilatation ;
- les formules fermées commensurables (FCL-079, FCL-081) et les constantes $T=2$ par classe (FCL-049) ;
- la borne uniforme 32, en tant que raccord du compte générique à cette famille via la réduction à dimension ≤ 5 ;
- la réalisation arithmétique précise D6 : classe CP, optimalité globale, valeur de degré 6.

**Non présentable comme nouveau :** l'irrationalité en optimisation convexe, le degré 6, la caractérisation de Presburger, la forme normale spectrale, la relaxation $T=2$, les outils de convexité et de dualité.

**Lacunes d'audit.** Aucun audit visé ne porte sur les problèmes extrémaux spectraux à poids entiers et nombre de sommets fixé, côté minimisation. Je ne cite aucun titre, faute de l'avoir vérifié. L'arrondi de plans exacts au-delà de Pukelsheim–Rieder n'est pas non plus couvert. Les huit dossiers partiels (Kunert–Martin, Kunert–Mersmann, Kiefer, Giovagnoli–Wynn) touchent directement l'argument « valeur irrationnelle ⇒ pas de plan exact périodique ».

**Risque de concurrence.** Le préprint BSEH est daté de juillet 2026, sur la version matricielle du même problème. Une extension à l'écart entier par ces auteurs ou d'autres est plausible. La question de priorité ne doit pas être négligée.

---

## 4. Avis de rapporteur sur le manuscrit 0.8-local

### 4.1 Peut-il constituer une première publication ?

Oui, comme **note de recherche ciblée**, après les corrections ci-dessous et une relecture humaine. La chaîne mathématique du théorème principal est autonome dans le texte, et je n'y ai trouvé aucune erreur : stabilité, majorant, identification, PB, certificat, degré. Le dossier Lean du cœur D6 est un atout réel, si l'encodage est décrit fidèlement.

**Contribution centrale défendable :**

> Pour le minimum du rayon H des multihypergraphes tripartis à 16 sommets par partie et $16q+10$ arêtes avec multiplicités, l'écart à la relaxation à marges entières vaut $Cq^{-3}+o(q^{-3})$ sur $q\equiv7\pmod{45}$. La constante $C$ est algébrique de degré exactement 6. En conséquence, les fréquences des calendriers optimaux n'ont aucun point d'accumulation rationnel, et aucune famille d'optima exacts n'est décrite par incréments fixes.

**Lectorat :** combinatoire spectrale (hypergraphes, rayon H), optimisation entière et plans d'expériences exacts, géométrie algébrique réelle de l'optimisation (degré algébrique). L'interprétation causale est une motivation, pas un apport pour la communauté de la simulation ou de la théorie de l'information.

### 4.2 Corrections concrètes, par ordre d'importance

1. **Relecture humaine indépendante** de §§2–4 : prop. IG, lemme near, prop. PB, certificat. Sans elle, je déconseille toute soumission (R9).
2. **Purger la bureaucratie interne** : identifiants FCL et G, historique G025/G026, compteurs de modules, noms d'agents. La remplacer par une annexe « Vérification formelle » avec un tableau énoncé → statut (compilé avec signature et hypothèses / analytique), corrigeant R2 et R3, et une phrase sur la correspondance des encodages.
3. **Retirer GH.5 général** du statut, ou en faire un énoncé auxiliaire prouvé (R1).
4. **Ajouter le corollaire de R5** sur les points d'accumulation des fréquences optimales. C'est la forme la plus parlante du résultat.
5. **Fournir les encadrements** de $x,z,u,w,\tau$ (R6).
6. **Rétrograder Presburger en corollaire** (R10). Dans le résumé, mettre en avant l'écart entier et l'irrationalité de la limite.
7. **Positionnement dès l'introduction** : dire que le degré 6 est attendu par la géométrie ED pondérée, et que l'apport est la réalisation arithmétique, l'optimalité globale et l'identification de l'écart entier. Citer le contexte $T=2$ (rationalité) et l'existence d'une borne 32 (hors du papier ou en remarque).
8. **Expliciter** que la classe $5\bmod45$ atteint exactement la relaxation et que $7\bmod45$ est obstructive, ce qui explique pourquoi $C>0$. Dire que $\mathcal D_s$ ne dépend que de $s\bmod45$.
9. **Section opérationnelle** : indiquer l'échelle $q^{-4}$, l'horloge externe, et l'alphabet qui croît à mémoire fixe (R11).
10. **Documenter la recherche** ayant mené à $(16,3,10)$ et poser la minimalité comme question ouverte (R12).
11. **Compléter l'audit** des huit dossiers partiels, en priorité Kunert–Martin.

### 4.3 Alternative plus forte

Une publication plus substantielle serait : théorème général IG (limite variationnelle pour tous $m,T,r$ fixés) + formules commensurables + algébricité ≤ 32 + D6 comme exemple d'irrationalité. Elle exige que les preuves générales FCL-071/072/075 (non fournies pour IG) passent une relecture humaine. Si ce n'est pas réaliste à court terme, la note D6 corrigée est le bon premier jalon. Elle ne réduit pas le programme.

**Titre possible :** « Écart entier de degré six pour le rayon spectral minimal d'hypergraphes tripartis à multiplicités ».

**Résumé possible (trois phrases) :** On minimise la norme multilinéaire $\ell_3$ de tenseurs entiers $16^3$ de masse $16q+10$ et on la compare à la relaxation qui conserve des marges entières. Dans la classe $q\equiv7\pmod{45}$, l'écart est équivalent à $Cq^{-3}$ avec $C$ algébrique de degré exactement six, certifié par un point-selle explicite contre tous les couplages admissibles. Il en résulte que les fréquences de cellules des tenseurs optimaux n'ont aucun point d'accumulation rationnel ; on en tire une séparation quantitative à dénominateur fixé et une interprétation pour un simulateur à seize états commun à toutes préparations et politiques.

---

## 5. Statut du laboratoire entier

### 5.1 Ce qui est résolu par rapport à la question initiale

La question initiale (processus quelconques, mémoire minimale) **n'est pas résolue**, et le laboratoire ne prétend pas l'avoir résolue. Elle a été spécialisée à une famille, la mémoire d'un label sous interface modulaire. Pour cette famille, à $m$ et $T$ fixés, l'état est le suivant :

- forme normale exacte et pont spectral ;
- relaxation exacte et critère d'atteinte entière pour tous $m,T$ ;
- optimum entier complet pour $m=2$, $T\in\{3,4\}$ et pour $T=2$, $m=3$ ;
- structure éventuelle de tous les minimiseurs et écart en $\Theta(q^{-3})$ ;
- constante limite variationnelle, algébrique de degré ≤ 32, calculable, irrationnelle dans au moins un cas.

C'est **une théorie asymptotique au second ordre essentiellement complète** pour cette famille, sous réserve de relecture humaine. NP53 suggère en outre qu'il n'existe pas de description additive simple des optima exacts. C'est un point d'arrêt naturel pour cette branche.

Les familles antérieures (bit répété, cibles diagonales, $n=m+1$ et $n=m+2$, étoiles à long horizon) sont des optima exacts ponctuels, en partie connus.

### 5.2 Programme élargi, hors cœur

- Classification de la rationalité classe par classe.
- Degré maximal effectif.
- Catalogue de cartes à $T=3$.
- Valeurs exactes à $q$ fini dans les classes obstructives.
- Horizon croissant (EL §6 montre que la théorie à $T$ fixé ne s'étend pas uniformément).
- Formalisation exhaustive des 262 entrées.
- Toute autre famille de sources : préparations non diagonales, cibles non déterministes, horloge comptée.

### 5.3 Critères finis de clôture pour un programme accepté

Je propose de fixer explicitement que le programme accepté est **la théorie asymptotique de la mémoire de label à $m,T$ fixés**, et de le déclarer clos lorsque les cinq critères suivants sont remplis :

- **(C1)** Les preuves analytiques EC, ES, IG, PB, CS/UD et DG54 ont reçu au moins une relecture humaine experte documentée, chaque objection étant traitée.
- **(C2)** La chaîne Lean générale FCL-071 → FCL-072 → bornitude des profils (FCL-073) est compilée sans prémisse de majorant (G033). IG général est soit compilé, soit explicitement déclaré « analytique, relu » dans toute publication.
- **(C3)** Le degré maximal est soit borné plus finement, soit laissé comme problème ouvert énoncé, avec une règle d'arrêt explicite pour la recherche d'un degré supérieur à 6 à $T=4$ (budget, espace balayé, résultat négatif documenté).
- **(C4)** Les 262 entrées sont triées en trois niveaux : (a) utilisées dans une publication, à vérifier et formaliser si l'on revendique la formalisation ; (b) résultats autonomes à publier ou abandonner ; (c) archives internes marquées « non revues extérieurement ». Elles ne sont pas toutes formalisées.
- **(C5)** Les audits bibliographiques ciblés sur les énoncés publiés sont complétés, avec les dossiers partiels résolus ou déclarés inaccessibles.

Toute extension à d'autres sources est un **nouveau programme**, avec sa propre question. Ce n'est pas un rétrécissement silencieux : l'objectif humain initial reste ouvert et doit être affiché comme tel.

### 5.4 Jalons ordonnés

| # | Jalon | Dépend de | Preuve attendue | Risque | Condition d'arrêt ou de bifurcation |
|---|---|---|---|---|---|
| J1 | Nettoyage du manuscrit D6 (R1–R6, R10–R12) et tableau de correspondance énoncé ↔ preuve ↔ Lean | — | Texte où chaque énoncé a un statut unique ; encodage D6 décrit | Faible | Terminé quand un lecteur extérieur peut reconstituer chaque statut |
| J2 | Relecture humaine experte du manuscrit | J1 | Rapport écrit, objections traitées | Découverte d'une faille dans IG ou PB | Si PB ou IG tombe, le théorème se réduit à l'énoncé à profil fixé ; on reformule |
| J3 | Audit primaire ciblé (huit dossiers partiels + domaine extrémal spectral à poids entiers) | — (parallèle) | Passages lus, limites consignées | Antériorité trouvée | Repositionnement de la contribution |
| J4 | G033 : Poincaré explicite sur couches complètes, gradient résiduel, assemblage FCL-071, puis FCL-072 sans prémisse, puis profils bornés | — | Théorèmes compilés dont l'hypothèse initiale est le domaine entier | Moyen : cas $Tr/m$ entier, $T=2$, $r=m/2$ | Si l'effort dépasse un budget fixé à l'avance, déclarer la chaîne « analytique, relue » (via J5) et arrêter |
| J5 | Relecture humaine des preuves générales IG, CS/UD et DG54 | J2 conseillé | Rapport écrit | Spécialisation de DG54 et réduction à dimension ≤ 5 | Si CS tombe, la borne 32 tombe, mais FA (degré $D(T)$) reste |
| J6 | Décision sur le programme post-D6 : énoncer en deux pages un théorème terminal pour le catalogue $T=3$ et pour la recherche à $T=4$, ou les arrêter | — | Note de cible | Faible | **Arrêt** si aucun terminal fini n'est formulable ; sinon budget fixé |
| J7 | Solveur exact certifié pour les constantes à $T=3$ (réduction FD, ≤ 17 variables, quadrique de rang ≤ 4) et statistique sur de nombreuses classes : proportion rationnelle, degrés observés, plus petit exemple irrationnel | J6 | Certificats rejouables | Moyen | Remplace le catalogue de cartes comme moyen de décision |
| J8 | Second article (théorie générale IG + algébricité + familles explicites), puis tri C4 du registre | J2, J5 (J4 facultatif) | Manuscrit relu | Moyen | Clôture du programme accepté (C1–C5) |

---

## 6. Usage des outils

**Preuves analytiques.** Elles forment le cœur, et elles sont de bonne qualité : la gestion des quantificateurs, du bord et des singularités est meilleure que la moyenne. Les arguments sont parfois redondants entre fichiers (EC, ES, EL et manuscrit répètent la même chaîne), ce qui coûte de la maintenance sans gagner en sûreté.

**Arithmétique rationnelle exacte.** Elle est excellente pour certifier des objets finis : point-selle D6, irréductibilité, classifications finies. Les séparations rigoureuses entre découverte flottante et vérification exacte sont exemplaires. Deux réserves :

1. Le générateur et le vérificateur sont écrits par la même famille d'agents. « Indépendant » signifie ici « autre code », pas « autre esprit ».
2. La reproduction aux octets identiques prouve le déterminisme, pas la correction.

Le programme de cartes repose sur des millions de coefficients Bernstein. Ce qu'il faut vérifier est l'**exhaustivité du catalogue et la conformité du contrat** (« hard1000 strict, une seule paire dure, sept colonnes tendues pour le même dual… »), pas le signe des coefficients. C'est là que le risque se concentre, et il est peu visible.

**Lean.**

- *Bien ciblé* : le cœur D6, incluant le vrai minimum entier, la limite et le minimax causal. C'est la meilleure garantie du dossier, sous réserve de R3.
- *Sur-formalisation relative* : GH.1/FCL-061 et GH.5 sont élémentaires et étaient peu douteux ; ce sont toutefois des briques de FCL-071/072, donc défendables. Formaliser la borne de hauteur, NP53.3–6 ou le témoin de degré minimal apporte peu : arguments courts, risque faible.
- *Priorité formelle* : (i) l'assemblage FCL-071/072 et la bornitude des profils, fondation de tout le programme après le tour 16 ; (ii) un pont compilé entre les encodages D6 et général.
- DG54, FD et le catalogue de cartes sont les dépendances les plus risquées, mais aussi difficiles à formaliser (Nie–Ranestad absent de mathlib). Pour eux, la **relecture humaine** est l'outil adapté, pas Lean.
- Rappel : la compilation prouve l'énoncé encodé. La fidélité au texte exige une comparaison humaine des signatures, que je n'ai pu faire que pour les cinq fichiers fournis. Dans ces fichiers, les hypothèses `hupper` et `hgraph` sont bien explicites et la quantification « $C$ fixé avant $q$ » est correcte.

**Audits de sources.** La discipline est bonne : passages ciblés, versions, limites d'accès, aucune absence prise pour une preuve. Les audits suivent toutefois les outils que le laboratoire utilisait déjà, et trop peu les problèmes voisins.

**Contre-revues par agents.** Elles sont utiles pour attraper des facteurs 2 ; le dossier en documente deux, corrigés. Elles ne remplacent pas une expertise humaine et ne doivent pas être étiquetées « indépendantes ».

**Travail redondant :** redites EC/ES/EL/manuscrit ; programme de cartes face à BX et FD ; FCL-262 face à FCL-179/180 ; journalisation de provenance (agents, délais, jetons) dans le registre scientifique.

---

## 7. Verdict

**Verdict franc.** Le laboratoire a produit un résultat mathématique réel, vérifiable et à mon avis correct : la constante d'écart entier de degré exactement six. Il a aussi produit une théorie asymptotique du second ordre vraisemblablement complète pour une famille de sources bien définie. Le cœur D6 est remarquablement bien certifié (preuve, certificat exact, Lean).

En revanche :

- la question initiale (processus quelconques) n'est pas traitée au-delà de cette famille ;
- l'intérêt opérationnel est minime, avec des corrections d'ordre $q^{-4}$ ;
- les techniques et le phénomène de degré 6 ont des antécédents clairs ;
- **aucune relecture humaine n'a eu lieu** ;
- depuis D6, une partie importante de l'effort (catalogue de cartes $T=3$, formalisation exhaustive) n'a pas de terminal défini et a une valeur marginale décroissante.

Le manuscrit 0.8 n'est pas soumissible en l'état, mais il est à deux corrections structurelles près d'une note défendable : purge bureaucratique et relecture humaine.

| Point critique | Gravité | Évidence | Action |
|---|---|---|---|
| R9 : aucune relecture humaine ; « indépendant » = agents du pipeline | **Élevée** | Registre, statuts | J2, J5 |
| R8 : catalogue $T=3$ sans terminal ; redondant face à BX et FD ; perte de suivi (FCL-259) | **Élevée** (coût) | FCL-157, 178–180, 259, 261 | J6 : arrêter ou reformuler ; J7 |
| R4 : FCL-072 formel conditionnel au majorant ; Poincaré et profils bornés manquants | Moyenne | Sources Lean fournies | J4 (G033) |
| R1 : GH.5 général sans preuve dans le manuscrit D6 | Moyenne | Manuscrit, « Statut » | Retirer ou prouver |
| R3 : pont entre encodages D6 et général non montré | Moyenne | Tableau Lean | Théorème de correspondance ou mention |
| R7 : FCL-233 et 262 face à FD/AW | Moyenne (cohérence) | Registre | Clarifier ou marquer superseded |
| R2 : registre et manuscrit désynchronisés | Faible à moyenne (démontrée) | FCL-218 ; §sec:lean | Resynchroniser |
| R5 : corollaire opérationnel sur les fréquences absent | Faible (gain élevé) | Prop. IG | Ajouter |
| R6 : positivité des masses en $\tau$ invérifiable depuis le texte | Faible | §3.1 | Encadrements en annexe |
| R10, R11 : Presburger et cadrage opérationnel surévalués | Faible | Résumé | Rétrograder, recadrer |
| R12 : minimalité et contexte de $(16,3,10)$ | Faible | Manuscrit | Documenter, poser comme question ouverte |
| Antériorité : huit dossiers partiels ; domaines voisins non audités ; concurrence BSEH | Moyenne | Audit | J3 |

### Les trois actions qui changeraient réellement la valeur scientifique

1. **Faire relire par au moins un mathématicien humain extérieur** la chaîne D6 (stabilité, identification, PB, certificat), puis les preuves générales IG, CS/UD et DG54. C'est la seule action qui transforme « vrai selon le pipeline » en résultat crédible pour la communauté.
2. **Arrêter ou reformuler le programme post-D6.** Remplacer le catalogue de cartes $T=3$ par un solveur exact certifié des constantes à $T=3$ et une étude systématique (proportion irrationnelle, plus petit exemple, degrés observés). Fixer une règle d'arrêt pour la recherche d'un degré supérieur à 6 à $T=4$.
3. **Recentrer la publication** sur le bon lectorat. Soit la note D6 corrigée immédiatement, soit, de préférence, un article « théorie asymptotique de l'écart entier + algébricité + irrationalité effective » adossé à G033 et à la relecture humaine, avec audit bibliographique ciblé sur les problèmes extrémaux spectraux entiers et les plans exacts. Déclarer explicitement la question initiale générale comme encore ouverte.

Ce rapport, comme la consultation précédente, ne remplace ni une validation Lean, ni un audit primaire, ni une relecture humaine experte.
