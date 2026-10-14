# Revue de construction : localisation et offsets des marges

Revue par l’auteur de la formalisation, pas une revue indépendante. Les
attestations de compilation et d’axiomes relèvent du rejeu intégral. Cette
note expose les quantificateurs et les constantes des nouvelles sources.

## Tous les maximiseurs sous des hypothèses centrales explicites

`central_reference_localization` porte sur tout q≥6, des couches B non
négatives, centrales, équilibrées en marges totales q/q+1, une constante
κ>0 de minoration des cellules fusionnées et un majorant R≥0 de la valeur
absolue de chaque erreur de degré de première couche. Pour tout profil
admissible x avec G_A(x)≥λ_q, la distance en coordonnées cubiques satisfait

  Σ_ti (x_ti³−y_q,ti³)² ≤ C(κ,R)/q⁴,
  C(κ,R)=48(2R/3)²(83165184/κ)².

Le cas de tout maximiseur suit de la valeur exacte du test de référence.
On ne choisit pas seulement un maximiseur favorable. Une seconde utilisation
de la complétion du carré, avec la moitié de la courbure, suffit ; aucun
argument de dérivabilité ou de stricte positivité de x n’est importé.

`positive_limit_central_lower` construit κ et un seuil commun à partir de
la convergence cellule par cellule de A_q/q vers un tenseur strictement
positif sur toutes les cellules centrales. Le minimum d’une fonction
positive sur les 4096 cellules est construit en remplaçant les cellules
non centrales par 1. La moitié de ce minimum convient. La finitude des
cellules donne un seuil commun. Avec les hypothèses centrales équilibrées
et R borné finalement, tous les maximiseurs vérifient finalement
1/64<x_ti³≤1. Cette intériorité est une conclusion pour la suite de Taylor.

## Valeur scalaire autour de la moyenne

Une identité polynomiale exacte donne, avec D(t)=6+10t³ et μ=q+5/8,

  N(q,t)−μD(t)=−2q(t−1)²(5t+3)+(t−1)(−25t²+55t+15)/4.

Pour q≥0 et 1≤t≤2, D≥16 et le dernier coefficient est≤32. On obtient
scalarQuotient(q,t)≤μ+2(t−1). Le paramètre construit satisfait t−1≤1/q,
donc 0≤λ_q−μ≤2/q dès q≥6. La limite déjà compilée q(t−1)→45/128 et
l’identité exacte donnent q(λ_q−μ)→2025/16384.

L’identité divisée exige explicitement t≥0 pour exclure D(t)=0. Une
première tentative avait omis cette hypothèse et n’a pas compilé. Ses
sources et journaux sont conservés ; elle n’est jamais utilisée comme
résultat. La version finale et ses applications ont toutes l’hypothèse.

## Variance des marges sans hypothèse de centralité

Soit A réel non négatif de masse n>0, d_i ses marges dans un mode, et
u_i=d_i/n. Alors u_i≥0, Σu_i=1. Poser e_i=u_i−1/16, S=Σe_i² et
z_i=1+e_i. Les identités exactes donnent

  Σe_i=0, 0≤S≤16, z_i>0,
  Σz_i³≤16+4S, Σu_i z_i=1+S.

Deux vecteurs uniformes et le troisième égal à z/(Σz³)^(1/3) constituent
un véritable test dans `unitDomain`. Les trois modes sont couverts. Le
cube de son évaluation vaut n³(1+S)³/(256Σz³). L’identité

  (1+S)³−256(1/16+S/32)³(16+4S)
  =S(40+60S+S²(22−S))/32≥0

prouve ν(A)≥n/16+nS/32. Comme n²S=Σ(d_i−n/16)², on obtient

  Σ(d_i−n/16)²≤32n(ν(A)−n/16).

Les marges d_i peuvent être nulles. Le vecteur z reste strictement positif.
Aucune convexité différentiable de x^(3/2) au bord n’est supposée.

## Tous les tenseurs entiers proches

Pour tout K≥0, tout naturel q≥6 et chaque A∈integerDomain q satisfaisant
ν(A)−λ_q≤K/q³, la borne scalaire et 16q+10≤26q donnent, dans chaque mode,

  Σ(d_i−q−5/8)²≤832(2+K),
  Σ(d_i−q)²≤832(2+K)+25/4.

Le second passage est une identité exacte, car les marges ont somme
16q+10. Il ne suppose pas que les marges individuelles soient équilibrées.
`nearMarginOffsetFamily K` contient les tables entières d_i−q des 48 sommets
satisfaisant le majorant coordonnée par coordonnée. Un intervalle entier
commun est construit par un majorant naturel, et le produit fini de ces
intervalles prouve la finitude, indépendamment de q. Le résultat s’applique
en particulier à tous les vrais minimiseurs, avec K=integerGapConstant.

## Frontière qui reste ouverte

Cette famille finie concerne les offsets des marges totales. Les erreurs
δ de première couche ne sont pas encore bornées pour tous les tenseurs
proches. Leur support central et leur équilibre individuel ne sont pas
encore déduits. Les matrices de lissage finies, la séparation des groupes,
l’exclusion des couches extérieures et les variations locales restent à
formaliser. La localisation des maximiseurs à limite positive ne remplace
pas cette stabilité structurelle générale. Taylor, compacité/extraction,
récupération, limite complète, raccord causal et rattrapage historique
restent ouverts. Manuscrit/PDF inchangés, aucune nouveauté revendiquée,
aucun commit ni publication.
