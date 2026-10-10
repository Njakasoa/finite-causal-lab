# Équilibrage modal des profils IG par mélange bistochastique des populations de types

## Réponse

**Équilibrage à T=3 : oui.** On peut toujours répartir les comptes hauts d'un profil optimal aussi également que possible entre les modes. L'argument vaut en fait pour tout T.

**Norme N0 : non décidé.** L'opération ci-dessous conserve exactement la norme. Elle ne peut donc ni prouver ni réfuter que le minimum est toujours de norme N0.

**Idée.** La convexité ne s'applique pas aux *valeurs* du profil, qui sont binaires. Elle s'applique aux *multiplicités de types*. En multiplicités, le problème est un cône homogène, et l'énergie y est conjointement convexe.

## Théorème MB (preuve analytique, non relue)

**Notations.**
- Un *type* est τ = (côté bas/haut, valeur δ_τ).
- Pour un profil δ, la matrice des populations est n(t,τ) : le nombre de sommets du mode t portant le type τ.
- E(δ) = min_B δᵗ L_B^† δ, c'est-à-dire Φ à un facteur c²/(2m) près.

**Énoncé.** Soit D une matrice T×T bistochastique telle que Dn soit entière. Alors Dn est la matrice de populations d'un profil admissible δ*, et

    E(δ*) ≤ E(δ),   ||δ*||² = ||δ||².

### Étape 1 : agrégation exacte

Un tenseur de types β ≥ 0 est indexé par les T-uplets de types. Il est porté par les couches k et k+1 et vérifie la contrainte suivante, pour tout mode t, tout type τ et toute couche j :

    Σ_{cellules : τ_t=τ, couche j} β = n(t,τ) · u_{côté(τ), j}.

On pose, pour x indexé par (t,τ) :

    Ψ(β,x,n) = Σ_{t,τ} n(t,τ)(2δ_τ x_{t,τ} − T x_{t,τ}²) + Σ_cellules β (Σ_t x_{t,τ_t})²,
    Ê(n) = inf_β sup_x Ψ.

On a E(δ) = Ê(n), pour les raisons suivantes.

- **Forme de l'énergie.** Comme tous les degrés valent 1, IG.4 donne 2δ·x − xᵗL_Bx = 2δ·x − T||x||² + Σ_e B_e x(e)².
- **Restriction à U levée.** L_B préserve U et U^⊥. Sur U^⊥, le terme vaut −xᵗLx ≤ 0, et δ·x = 0. La restriction x ∈ U est donc sans effet.
- **Sens Ê(n) ≤ E(δ).** Pour tout B, on restreint x aux vecteurs constants par type, puis on agrège B en β(B).
- **Sens E(δ) ≤ Ê(n).** Soit β admissible. On pose B_e = β(type(e)) / Π_t n(t,τ_t).
  - Les degrés de chaque couche sont exacts, et un type de population nulle reçoit une masse nulle.
  - B est invariant par les permutations de sommets de même type dans un mode.
  - Par concavité, le sup en x est alors atteint sur les x constants par type.

### Étape 2 : convexité conjointe et symétrie

- Ψ est linéaire en (β,n) pour chaque x. Donc sup_x Ψ est conjointement convexe, à valeurs dans ]−∞,+∞].
- Les contraintes sont linéaires et homogènes en (β,n).
- La minimisation partielle en β laisse donc Ê convexe en n. Elle est même 1-homogène.
- Les degrés u ne dépendent que du côté. Ê est donc invariante par permutation des modes, appliquée simultanément à β, x et n.

### Étape 3 : l'opération conjointe

Par Birkhoff, D = Σ λ_π P_π. On prend β optimal pour n et on pose β* = Σ λ_π πβ.

- Le couple (β*, Dn) satisfait les deux marges de couche, par linéarité.
- On a G(β*, Dn) ≤ Σ λ_π G(πβ, πn) = G(β, n).
- On désagrège ensuite β* comme à l'étape 1.

### Admissibilité de δ*

On utilise la caractérisation CP telle que résumée dans RESEARCH_QUESTION : je n'ai pas relu sa preuve. δ* vérifie chacune de ses conditions.

- **Valeurs.** δ* utilise les mêmes valeurs que δ. Les degrés restent entiers et dans leurs bornes.
- **Lignes.** Chaque ligne de Dn est une moyenne de lignes valides. Elle a donc r hauts, l bas et une somme centrée nulle.
- **Total haut.** Les colonnes de D somment à 1, donc le total haut est conservé.
- **Norme.** La norme est linéaire en n et symétrique en t, donc elle est conservée. δ* reste dans D_s : même réseau, ||δ*||² ≤ R.

## Corollaires

**(a) Question posée à T=3.** Sur l'étage où chaque sommet est arrondi à l'un de ses deux voisins, la ligne du mode t est affine en c_t, le nombre de hauts arrondis vers le haut, et la même pour tout t.

- On a Σ c_t = T r φ_H.
- Le vecteur entier équilibré c* (entrées ⌊·⌋ ou ⌈·⌉) est majoré par tout c de même somme. Par Hardy–Littlewood–Pólya, c* = Dc.
- Donc E(c*) ≤ E(c) : le profil équilibré est optimal sur cet étage.
- Plus généralement, tout profil optimal reste optimal après tout échange entier sur le segment [n_s, n_t] qui le rapproche du milieu.

**(b) Réduction échangeable.** On prend D = J/T, la matrice de coefficients tous égaux à 1/T. On note N_τ = Σ_t n(t,τ), le total de colonne du type τ, et N le vecteur de ces totaux.

- Pour tout profil dont les totaux de colonnes valent N : E(δ) ≥ Ê(N/T) = Ê_{Tm,Tr}(N)/T.
- Le membre de droite est l'énergie d'un profil identique dans les modes, pour le système à paramètres (Tm, Tr). Les degrés u sont inchangés par cette mise à l'échelle.
- Ses moyennes par côté sont nulles.
- Les profils asymétriques ne sont donc que des arrondis entiers de profils échangeables.

**(c) Cas rφ_H entier.** Le barycentre de l'étage des arrondis voisins est alors un vrai profil, identique dans les modes, à deux charges par type et de moyenne nulle. Sous les hypothèses d'EP (exception B0 comprise), son énergie est rationnelle. Elle minore tous les profils asymétriques de cet étage, donc ce barycentre est optimal sur tout l'étage. EP couvre ainsi aussi les profils asymétriques dans ce cas.

## Contrôle manuel : m=4, r=2, T=3, q≡2 mod 3

Calculs faits à la main, sans aucun outil.

**Paramètres.**
- k=1, h=2, φ_H = 1/3, φ_L = 2/3.
- Σ c_t = 2 ; N0 = 8/3 pour les deux profils comparés.
- c = (2,0,0) est purement constant par bloc.

**Rigidité à T=3.**
- Les masses de motifs sont forcées uniformes.
- Sur les directions de déséquilibre W, la valeur propre vaut λ_W = 3 − m²/(3rl) = 5/3 pour tout B.
- Donc E(2,0,0) = N0/λ_W = 8/5 exactement : minorant valable pour tout B, atteint en B0.

**Profil équilibré.**
- En B0 : E(1,1,0) ≤ (2/3)/(5/3) + 2/2 = 7/5.
- Ce résultat est cohérent avec MB, et l'inégalité est ici stricte.
- La borne barycentrique (b) est ≤ 4/3.

## Limites

- **N0 non tranché.** MB conserve la norme et tous les totaux de colonnes N_τ. La question N0 se réduit à comparer des énergies échangeables Ê(N/T) entre étages de normes différentes, plus les pertes d'arrondi. Pour les étages autres que celui des arrondis voisins, EP ne couvre pas les barycentres à plus de deux charges.
- **Pas de stricte convexité.** Les profils déséquilibrés ne sont pas exclus ; aucune unicité n'est annoncée.
- **Équilibrage simultané.** Hors de l'étage des arrondis voisins, un équilibrage simultané de toutes les colonnes peut ne pas s'écrire sous la forme Dn entière.
- **Portée.** Le résultat est asymptotique, au niveau de C_s via IG. À q fini, il dit seulement qu'un profil équilibré figure parmi les profils minimisants.
- **Rationalité globale.** Elle n'est obtenue que dans le cas (c).
- **Statut.** Preuve analytique d'un seul agent, en 30 minutes, sans relecture ni formalisation. Elle dépend de CP pour l'admissibilité, que je n'ai pas revérifiée.
- **Nouveauté.** Non auditée. La symétrisation par mélange de populations est un procédé de type Schur ou échangeabilité, probablement classique.

Rien n'a été écrit dans le dépôt. Si MB survit à une relecture, il faudra l'ajouter au registre et à STATE.md.
