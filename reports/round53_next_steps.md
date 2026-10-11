# Après NP53 : portée et prochaine question

NP53 donne une obstruction structurelle à des règles additives fixes de
construction des optima, pas une nouvelle indécidabilité. Son lien avec D6
et le théorème classique de Ginsburg–Spanier doit rester explicite.
La priorité historique demeure non établie.

## Cible suivante candidate : borne algébrique explicite à tout horizon

UD/CS donnent déjà une borne de degré absolue via élimination réelle, mais
le passage par24/17 variables pourrait être évité. Piste À VÉRIFIER :

- PB réduit à deux groupes de modes et quatre catégories par groupe.
- Les jauges modales puis le contraste commun de type, dont L_B zeta
  est indépendant de B, réduisent l'énergie à au plus5 coordonnées
  rationnelles avec un faisceau PSD M(B). Traiter les catégories absentes.
- Pour b non nul, E^−1=min_(b·p=1) max_(B∈P) pᵀM(B)p. Il reste4
  coordonnées libres ; les sommets rationnels finis de P donnent un
  maximum de quadratiques convexes, puis un épigraphe à5 variables.
- La borne classique de degré avec k contraintes quadratiques actives
  et objectif linéaire serait 2^k binom(4,k−1), maximale64 pour1≤k≤5.
- Il faut PROUVER le transfert aux données non génériques : perturbation
  rationnelle, domaine compact auxiliaire, continuité de la valeur,
  sélection d'un ensemble actif fixe et spécialisation d'un polynôme
  non nul de degré≤64. Ni une invocation générique ni un test numérique
  ne suffisent. Vérifier aussi E=0, frontières et singularités.

Cette piste n'est ni un résultat ni une revendication dans le registre.
Source primaire candidate : Nie–Ranestad2008/2009, théorème2.2,
corollaire2.5 et §3 ; relire précisément, et chercher les erreurs de
comptage/dimension avant de lancer des calculs. Le but est un théorème
à tous m,T,r, pas un nouveau balayage de petits exemples.

## Lecture primaire préparatoire effectuée

Nie–Ranestad, arXiv:0802.1233v1 (9février2008),
https://arxiv.org/pdf/0802.1233, proposition2.1, théorème2.2 p6 et
corollaire2.5 p8 lus. La formule est un comptage générique de solutions
critiques ; le texte couvre aussi le cas non générique lorsque le système
KKT est de dimension zéro. Il ne supprime pas notre obligation de traiter
les familles critiques de dimension positive. Pour n=5,d0=1 et k
contraintes de degré2, la substitution donne2^k binom(4,k−1), soit
2,16,48,64,32. Le maximum64 n'est encore qu'une borne candidate :
la réduction à cinq variables et le transfert dégénéré restent à prouver.

## Réduction déjà disponible et point technique restant

CS§2 fournit directement d=v−g−1≤5, catégories vides omises, et la
direction propre commune éliminée. Il n'est pas nécessaire de redémontrer
un complément de Schur. UD§3 et CS assurent l'atteinte et un B0 positif
sur U. Ainsi Q(x)=max_B xᵀM(B)x est coercive sur W ; ses sommets rationnels
finis donnent une famille finie de quadratiques. Pour b≠0, l'homogénéité
du dual max_x[2b·x−Q(x)] suggère E=1/min_(b·x=1)Q(x).

Pour la dégénérescence, envisager une boule rationnelle dans toutes les
variables d'épigraphe (y,t), contenant un optimum et un point strictement
faisable. Perturber génériquement aussi cette boule, en conservant sa
partie quadratique définie négative : les ensembles restent bornés. Une
petite augmentation de t rend les contraintes originales strictes près
d'un optimum intérieur à la boule, donc permet une récupération après
perturbation. Toute limite faisable reste originale. Cette stratégie doit
encore être rédigée avec un unique chemin rationnel générique et un
polynôme annihilateur sur Q(epsilon), puis spécialisation non nulle.
La convergence de nombres algébriques de degré borné prise isolément
NE SUFFIT PAS à borner le degré de leur limite.
