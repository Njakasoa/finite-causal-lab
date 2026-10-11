# Obstruction analytique du support extrême — EX49

## Contrat

Conserver l'interface IG, l'ordre action puis observation, les préparations,
politiques adaptatives, quantificateurs et mémoires de RESEARCH_QUESTION.md.
Le même encodeur et le même transducteur servent toutes les préparations ;
le label ne sert qu'à l'initialisation, l'horloge est externe, sans graine
persistante gratuite. Ce résultat concerne la branche T3,k1 et huit
populations entières strictement positives, c=2l−r>0 et h=2r−l>0.
Le motif dur est 1000/P10, avec x=w=X>max(z,u)>0, λ=z/X, ν=u/X,
y=X(1−λν). La complémentation TP39 transporte le résultat au motif1110.

Le support doux est contenu dans twoA haut : cube110,101,011,111 et
lignes20,21. Les cellules absentes peuvent avoir masse zéro. Les poids
normalisés sont ceux de EG40. Les cellules supplémentaires d'un événement
complet ne sont pas couvertes si elles ont une masse positive.

**EX49.** Aucune selle globale physique du problème initial n'a ce support,
pour s=−1 ou s=+1 et pour aucun ordre de λ et ν.

## Réduction aux conditions de signe

EG40.1 (`proofs/extreme_two_pair_bound.md`) donne λ<1/4, pour les deux
signes et tous les ordres. Sa preuve utilise la positivité semi-définie
projetée et traite le déterminant nul par l'adjointe. ST donne X≤1/2.
Nous allons montrer que la stationnarité complète, avec λ≤1/4 et
0≤ν≤1, impose au contraire X≥2/3. Cette dernière implication ne requiert
aucune division par un déterminant, ni positivité semi-définie additionnelle.

Poser p=1/l, q=1/r, T=p+q, c'=2q−p>0, h'=2p−q>0,
α=a/l, ρ=b/r, αS=α−sp, ρS=ρ+sq, ε=1−ρ>0 et A=α+sq.
Les populations positives donnent 0<α,ρ,αS,ρS<1 et q≤1.
Ainsi A<2. La masse douce cube111 vaut σ=2(A−3ε)≥0 ; donc
ε≤A/3<2/3. En particulier 6−8ε+2ν>0.
Les masses dures cube011 et cube001 sont θ≥0 et k3=2αS−θ≥0.

## Identité issue de la stationnarité complète

Écrire v=(X,X−νZ,Z,νX,X), Z=λX, et les équations Mv=b de TP39.
La combinaison résidu_z−ρ résidu_y annule les deux corrections de rang un.
La direction dure η s'annule également ; la direction θ est conservée.
Définir

    Sz = X(4+2ε−2A−2ναS) + (1−ν)(6−8ε)Z,
    Φ = c'[2ρX+4ρZ−θνX] + h'[Sz+8ρνZ] − 6pρ.

L'identité polynomiale exacte est

    3pq [(Mv−b)_z−ρ(Mv−b)_y]
       = εΦ − c'ρ k3(1−ν)X.

À la stationnarité, εΦ=c'ρk3(1−ν)X≥0. Puisque ε>0, Φ≥0.
Le contrôle indépendant reconstruit M et b par les comptes de catégories,
y compris les directions dures θ et η, et vérifie cette identité avec
Mhat=9pqT M et bhat=3pq b (le facteur supplémentaire est 3T).

## Décomposition signée et contradiction

Poser W=c'ρ+(2/3)h'(3−A)>0. On a exactement

    Φ = (3X−2)W
        − c'X[ρ(1−4λ)+θν]
        − h'{X[(1−ν)/2+2ναS+(1/4−λ)(6−8ε+2ν)] + (2/3)σ}.

Tous les termes soustraits sont non négatifs sous les conditions précédentes.
Il suit 0≤Φ≤(3X−2)W, donc X≥2/3. Pour X≤1/2, on obtient même
Φ≤−W/2<0, contradiction. Cela exclut le support entier, y compris ses
sous-supports et les masses nulles, sans hypothèse D≠0 ou NX≠0.

## Validation et provenance

La décomposition a été proposée par l'unique appel Claude Opus5.5High du
tour49, après autorisation explicite d'envoyer le seul prompt préparé.
L'appel a terminé en408,152s, sans limite de durée. Sa réponse constitue
une proposition de preuve, pas l'affirmation qu'il aurait exécuté un contrôle.

`experiments/round49_extreme/audit.py` et `count_model.py` reconstruisent
indépendamment les identités à partir des comptes de catégories45 adaptés
au supporttwoA. Résultat :22 identités polynomiales rationnelles, huit
mutations rejetées, les deux signes traités. Les inégalités de cette note
sont un argument analytique séparé du contrôle algébrique. EG40 reste une
dépendance vérifiée antérieure, non rejouée dans cet audit.

Statut : preuve analytique avec contrôle algébrique exact et dépendance
au certificat EG40 ; aucune formalisation compilée ni priorité historique
revendiquée. L'exclusion est régionale, pas une rationalité globale de IG.
