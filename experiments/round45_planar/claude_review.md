# Audit analytique et exact de Claude45

La réponse `experiments/round45_claude/response.md` ne revendique aucune
exclusion universelle. Ses sections2–4 sont cohérentes avec le modèle
corrigé, dont le coefficient y du premier vecteur de rang un est r.
L'audit utilise le modèle40 par différences de paires, sans inversion
de Ψ ou du système projeté et sans élimination par C.

`audit_claude.py` vérifie 82 identités polynomiales rationnelles, pour
les deux signes et les deux triangles : normales θ/η, factorisations
U et W, constantes des rangées, somme G, coefficient mixte λν de Φu,
formes fermées F(0), F(1), identité affine F★ et formule Ωρ du triangle
bas. Tout est PASS en 8,335 s. Les différences sont conservées
explicitement dans `claude_formula_audit.json` ; aucune erreur
supplémentaire n'a été détectée dans ces identités.

La correction haute de W concerne la somme pondérée des gradients,
et vaut bien −2t2(κ−1)(1−λ)X. Dans la somme U/αS+W/ρS, les termes
du deuxième rang un disparaissent ; ceux du premier se combinent en
2P et le coefficient λν s'annule. Le coefficient mixte de Φu est
strictement négatif, car après multiplication par 9pq(p+q) il vaut

    2(p²−7pq+q²)=−(2p−q)(2q−p)−9pq<0.

La proposition F★ est analytiquement valide sous les hypothèses qu'elle
annonce. Noter D0=N−a−b>0 et L=λθ/αS+m11/ρS∈[0,1+2λ]. La somme
des deux rangées donne D0/X=G−t1L. ST donne X≥1/(2A), donc sans
aucune division par un coefficient susceptible de changer de signe,

    G−t1(1+2λ) ≤ D0/X ≤ 2D0A.

Le membre gauche moins le membre droit est exactement

    F★(λ)+2(r−b−s)(1−ν).

Comme r−b−s>0 et ν<1, F★(λ)<0 est nécessaire. Cela justifie la
borne conditionnelle sur λ lorsque F★(0)>0 et F(1)<0.

En revanche, la région proposée avec F★(0)≥0 et F(1)≥0 ne contient
aucun point de nos quatre domaines nécessaires. Le contrôle exact
de degré deux donne

    −3pq F(1)=10q+7p−12αq−12ρp>0

sur leurs 56 simplexes, avec le contrôle des faces nulles. Il compte
840 coefficients. Root réalise séparément la conversion combinatoire
indépendante ; ce résultat auxiliaire est distinct de MP45.2. L'exemple
α=ρ=3/4 de Claude illustre une évaluation des formules hors des
marges dures admissibles, où J est vide. Il ne constitue donc pas une
nouvelle région effective d'exclusion pour le problème étudié.

Les fenêtres IX, Iu et Iw demandent des dénominateurs positifs pour
leurs bornes inférieures. Au vrai candidat, leur positivité découle
des constantes strictement positives et des masses non négatives.
Une borne supérieure dont le dénominateur est inférieur ou égal à
zéro vaut +∞. Dans le triangle haut, Iw doit employer Φw effectif,
avec la correction −2t2(κ−1)(1−λ)/ρS. Les seules fenêtres ne sont
pas déclarées suffisantes pour la stationnarité complète.

L'audit ne transfère ni l'unicité LP42 ni une positivité définie de Ψ.
Aucune nouvelle racine physique, réalisation IG, irrationalité globale
ou nouveauté historique n'est établie.
