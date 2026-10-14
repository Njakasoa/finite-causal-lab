# Prochaine obligation — équilibre individuel sans hypothèse circulaire

## Frontière après le rejeu validation_013

La stabilité structurelle uniforme est compilée pour tous les tenseurs proches : centralité, équilibre individuel, permutations canoniques et famille finie commune de profils de première couche. Restent Taylor, hessienne, limites singulières, extraction compacte, faisabilité limite, récupération et limite tensorielle complète. La minoration des cellules n’est pas une conclusion générale de stabilité. Le plan antérieur reste ci-dessous.

Plan analytique local non compilé. Les constantes ci-dessous sont des cibles
à vérifier dans Lean avant tout enregistrement comme résultat formel.
Il complète le plan du résidu central et ne modifie aucune source figée.

## Perturbation polynomiale avec deux modes fixes à deux niveaux

Pour A≥0, un profil unitaire strictement positif y, λ=Φ_A(y)>0 et un mode r,
poser β_i=y_ri³ et ρ_i=margin(weightedTensor A y)_ri/β_i−λ.
Les identités à démontrer sont Σβ=1, Σβρ=0, puis, pour le profil p obtenu en
multipliant uniquement le mode r par (1+sρ_i),

  Φ_A(p)=λ+sV,   cubeMass(p_r)=1+3s²V+s³T,
  V=Σβ_iρ_i²,   T=Σβ_iρ_i³.

Sous s>0, |sρ_i|≤1/2 et λs≤1/8, on aurait
s²V≤1/4 et |s³T|≤s²V/2. Les deux comparaisons polynomiales attendues sont

  cubeMass(p_r)≤(1+2s²V)³,
  (λ+sV/2)(1+2s²V)≤λ+sV.

L’inégalité de normalisation déjà compilée évite de calculer une nouvelle
racine réelle : les deux modes fixes ont masse cubique un et, en comparant
les cubes non négatifs, on déduirait ν(A)≥λ+sV/2.
Ne pas employer `oneModeProfile` : ses deux autres modes sont uniformes.

Pour y à deux niveaux et q≥40, y_i≥1/4, y_i≤1 et β_i≥1/64.
La masse 16q+10≤17q et λ_q≤2q fourniraient |ρ_i|≤1090q.
Le choix s=1/(8800q) satisfait alors les contraintes de signe et de taille.
Pour tous les tenseurs proches, on attend V≤17600K/q² et
ρ_i²≤1126400K/q². Chaque constante reste à compiler.

## Forcer les degrés par des intervalles, avant de définir δ

Cette voie évite de borner préalablement les offsets entiers. Pour un tenseur
central dans les groupes dérivés, noter D_i son degré total et F_i celui de
la première couche. La non-négativité donne 0≤F_i≤D_i. Si le type est σ_i,

  λ_q+ρ_i=[t F_i+t²(D_i−F_i)]/t^(3σ_i).

L’estimation scalaire donne t≤1+1/(2q) pour q≥48, car
45/128+7/q≤1/2 ; λ_q≤q+3/4 pour q≥16.
Pour les labels bas (σ_i=0), le membre de droite appartient à
[tD_i,t²D_i]. Les degrés entiers D_i≤q−1 imposeraient une valeur ≤q,
et D_i≥q+1 une valeur ≥q+1.
Pour les labels hauts (σ_i=1), il appartient à [D_i/t²,D_i/t].
D_i≤q imposerait une valeur ≤q. Pour D_i≥q+2, l’inégalité
(q+7/8)(1+1/(2q))²≤q+2 dès q≥48 donnerait une valeur ≥q+7/8.
Comme λ_q≥q+5/8, tout degré différent de q+σ_i impose donc |ρ_i|≥1/8.
Cela contredit la borne de résidu pour q assez grand, uniformément en A.
Tous ces intervalles et seuils restent à démontrer dans Lean.

Cette route n’utilise pas `stationary_central_margin`, dont l’hypothèse
actuelle d’équilibre individuel serait circulaire. Il faut d’abord démontrer
la formule pondérée et la valeur exacte Φ_A(y)=λ_q à partir des seules
sommes par groupe et du support central déjà compilés.

## Après l’équilibre individuel

Aligner les groupes six/dix sur la partition canonique par permutations,
ou démontrer les variantes pour σ arbitraire avant ce transport.
Définir les deux couches comme restrictions du tenseur central ; contrôler
le sens de la permutation et l’invariance de la norme et des marges.

Avec l’équilibre acquis, l’identité stationnaire donne
ρ_i=(t−t²)δ_i/t^(3σ_i), où δ_i=F_i−relaxedDegree(q,σ_i).
La minoration q(t−1)≥45/256 et la borne sur q²ρ_i² conduiraient à une borne
sur δ_i indépendante de q. Sur q≡7 mod45, le centrage rationnel et
l’intégralité pourraient ensuite fournir une famille finie de profils.
La positivité de couplages limites, Taylor, l’extraction et la récupération
restent des étapes séparées, avec leurs propres hypothèses explicites.
