# Question SE : suffisance de fL = fH = f et Tf entier quand h > 0

## Résultat en bref

- **Je n'ai pas de contre-exemple ni de preuve pour tous les T.** La question reste ouverte pour T ≥ 4 en général.
- **T = 3 est entièrement résolu** (théorème S3). Les conditions sont nécessaires et suffisantes pour tous m, r et toutes les classes, y compris quand rf n'est pas entier. Je classe aussi exactement quels profils d'arrondi fonctionnent.
- **Hors de T = 3**, deux familles avec rf non entier atteignent la borne. Je les ai vérifiées à la main : T=4, m=8, r=3 et T=12, m=8, r=1.
- **Une réduction exacte vaut pour tout T** : l'égalité revient à deux problèmes de couplage finis, un par couche.

Statut : preuve analytique et calculs manuels, sans vérification machine ni relecture indépendante. Aucune nouveauté n'est annoncée. Conformément à la consigne, je n'ai utilisé aucun outil et n'ai écrit aucun fichier.

## 0. Conventions

Les notations sont celles d'IG §1. φ_v désigne la partie fractionnaire de d*_v, et δ_v = n_v − φ_v avec n_v entier.

Les deux arrondis de chaque sommet valent −φ et 1−φ. Les valeurs « f, f−1 » de CG correspondent à f = 1−φ. Tout ce qui suit est symétrique sous φ ↔ 1−φ, en échangeant sommets marqués et non marqués.

J'utilise une relation tirée de a(q) : a = (k+1)n − Tr(q+1) = Tlq − (T−k−1)n. On en déduit :

- φ_H = frac(k(k+1)n/(Tr))
- φ_L = frac(−(T−k)(T−k−1)n/(Tl))

Deux conséquences :
- **Régime non trivial.** k=0 donne φ_H=0 et k=T−1 donne φ_L=0. Le régime avec φ ≠ 0 impose donc 1 ≤ k ≤ T−2.
- **Degrés intérieurs.** On a alors u_H, u_L ∈ ]0,1[ (1−u_H = h(k+1)/(Tr), 1−u_L = h(T−k−1)/(Tl)). Aucune restriction persistante u ∈ {0,1} n'intervient.

## 1. Borne Λ et cas d'égalité

**Lemme N (norme minimale).** On a Σ_bas δ = Σ_haut δ = 0, car le total haut vaut k·a. Pour n entier, (n−φ)² = φ(1−φ) + (1−2φ)(n−φ) + n(n−1). Donc :

‖δ‖² = Λ + Σ_v n_v(n_v−1), avec Λ = T[lφ_L(1−φ_L) + rφ_H(1−φ_H)].

Il y a égalité si et seulement si chaque δ_v ∈ {−φ_v, 1−φ_v}.

**Lemme E (égalité).** IG.4, IG.5 et IG.7 donnent C_s ≥ c²Λ/(2mT). Si Φ(B,δ) = c²‖δ‖²/(2mT), alors δᵗL_Bδ = T‖δ‖². Sinon, la direction δ seule donne une valeur strictement plus grande, c²‖δ‖⁴/(2m δᵗLδ). Cette condition équivaut à : toute cellule du support de B a une somme de δ nulle.

L'égalité C_s = c²Λ/(2mT) vaut donc si et seulement s'il existe :
- un profil minimal réalisable ;
- un B ∈ P supporté par des cellules de somme nulle.

La borne supérieure vient d'IG §8 (IG.16–18), valable pour tout profil réalisable. La réalisabilité des profils minimaux repose sur CP, tel que résumé dans RESEARCH_QUESTION : degrés dans leurs bornes, sommes nulles par mode, total haut nul. C'est une dépendance non redémontrée ici.

Supposons fL = fH = φ. Une cellule a une somme nulle exactement quand elle contient τ = Tφ sommets « marqués » (δ = 1−φ). Cela redonne la nécessité énoncée dans SE. En cas d'égalité :

**C_s = c²φ(1−φ)/2.**

Pour h = 0, on a c = 1/T, ce qui redonne exactement la constante f(1−f)/(2T²) de CG.

## 2. Réduction exacte, pour tout T (proposition R)

Chaque mode a M = mφ sommets marqués (entier) : y_t sont hauts et x_t = M − y_t sont bas, avec Σ_t y_t = rτ. Posons α_t = y_t/r et β_t = x_t/l.

**Proposition R.** L'égalité vaut si et seulement s'il existe un profil y admissible tel que, pour **chaque** j ∈ {k, k+1}, il existe une loi de (S,N) ⊂ [T]² vérifiant :

- |S| = j et |N| = τ presque sûrement ;
- P(t∈S∩N) = (j/T)α_t ;
- P(t∈S∖N) = (j/T)(1−α_t) ;
- P(t∈N∖S) = (1−j/T)β_t.

Ici S est l'ensemble des coordonnées hautes et N celui des coordonnées marquées.

Preuve :
- **Sens direct.** Symétriser B sous les permutations internes à chaque classe (mode, haut/bas, marqué) préserve P et le support. Les degrés séparés u (couche k) et 1−u (couche k+1) donnent exactement les lois ci-dessus. On vérifie que r·(1−u_H)/h = (k+1)/T et que r·u_H/(m−h) = k/T.
- **Sens réciproque.** On pose B(e) = masse_j · P(motif de e) / ∏_t |classe de e_t|.

Les marges séparées des deux couches sont toutes imposées. Les deux couplages doivent utiliser **le même** profil y.

## 3. Théorème S3 : T = 3

**Théorème S3.** Pour T = 3 et h > 0, les conditions fL = fH = f et 3f ∈ ℤ sont nécessaires et suffisantes pour atteindre la borne. Ceci vaut pour tous m, r et toutes les classes, que rf soit entier ou non.

On oriente de sorte que τ = 1. Alors k = 1 est forcé, donc m ≤ 3r < 2m. On pose μ = m/3, qui est entier car mφ ∈ ℤ, et l'on a r/2 < μ < r. Enfin Σ y_t = r.

**Couche 1.** S = {s} avec s uniforme, et N = {n}. La matrice P(s,n) a pour lignes 1/3, pour diagonale α_t/3, et pour sommes de colonnes hors diagonale 2β_t/3. Pour un transport à diagonale interdite, la condition de Hall se réduit aux singletons :

(1−α_t)/3 + 2β_t/3 ≤ 2/3, soit 2β_t − α_t ≤ 1.

**Couche 2.** Le symétrique, avec ℓ = la coordonnée basse, donne 2α_t − β_t ≤ 1.

**Classification exacte des profils.** Un profil y convient si et seulement si chaque y_t est dans l'intervalle [Lo, Up], avec :

- Lo = r(r−μ)/(r+3μ), et Lo < r/5 ;
- Up = r(4μ−r)/(6μ−r), et Up > r/2.

Le profil équilibré, avec y_t ∈ {⌊r/3⌋, ⌈r/3⌉}, satisfait toujours ces bornes, car r ≥ 3 est forcé par l'existence de μ. Les autres arrondis peuvent échouer.

**Exemple.** m=9, r=4, n ≡ 40 mod 90 (q ≡ 4 mod 10), φ = 2/3.
- L'intervalle est [4/13, 16/7].
- Le profil (2,1,1) fonctionne ; (3,1,0) et (2,2,0) échouent.
- La constante vaut c = 10/27 et C = 100/6561.

## 4. Hors de T = 3 : deux constructions avec rf non entier

**T=4, m=8, r=3** (k=1, h=4, l=5, n ≡ 75 mod 120, φ=1/2, τ=2, M=4, y=(2,2,1,1)) :
- **Couche 1.** Coordonnée haute s uniforme. Les probabilités conditionnelles hors s valent q_aa=2/5, q_ab=7/15, q_ba=2/5, q_bb=13/15. Ici a désigne y=2 et b désigne y=1. Les lignes valent 2−α_s et les colonnes 3β_u. Le lemme de Minkowski des hypersimplexes donne les deux branches s∈N et s∉N.
- **Couche 2.** On prend s₁=1 presque sûrement, n₁ ∈ {1,2} avec poids 14/15 et 1/15. Les tirages conditionnels sont P(z₁=1)=9/14 et P(z₀=1)=5/14.
- **Constante.** c = 15/56 et C = 225/25088.

**T=12, m=8, r=1** (k=1, h=4, n ≡ 105 mod 168, φ=1/2, τ=6) :
- Le profil est forcé à y_t ∈ {0,1} sur un ensemble U de taille 6.
- **Couche 1.** Les espérances cibles sont E[w₁]=33/14 et E[w₀]=22/7.
- **Couche 2.** s₁=1 presque sûrement, E[w₁]=15/7 et E[w₀]=20/7.
- Toutes ces valeurs sont dans les intervalles admissibles.
- **Constante.** c = 21/248 et C = 441/492032.

## 5. Ce qui reste ouvert

- **Les moyennes ne suffisent pas en général.** Avec deux coordonnées, j=τ=1, la loi π₁ = ½(H¬N) + ½(LN) et la loi π₂ = ½(HN) + ½(L¬N) ont les bonnes moyennes, mais n'ont aucun couplage. Le polytope axial 2×2×2 n'est pas entier.
- **Une méthode naïve échoue.** La décomposition à marge haute constante, mélangeant deux valeurs de |S∩N|, échoue sur m9,T3 alors que le couplage existe. La preuve doit donc passer par des coupes de Hall et Gale, pas par une formule générique.
- **Ce qui manque pour T ≥ 4.** Il faut une preuve que, pour chaque couche, une famille de coupes reste satisfaite par un profil commun. Le critère exact est fini (proposition R, programme linéaire par coupes). Je n'ai trouvé aucune obstruction. Les pertes d'arrondi n'apparaissent que lorsqu'une case de la table cible 2×2 d'une classe a une masse inférieure à 1.

À consigner dans le registre et STATE.md, mais je ne l'ai pas fait faute d'autorisation d'écrire :
- S3 et la proposition R comme preuves analytiques non relues ;
- les deux exemples T=4 et T=12 comme calculs manuels ;
- la dépendance à CP.
