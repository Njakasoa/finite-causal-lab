# Revue root de Claude40 — en cours

Un seul appel Opus5.5High, délai1800s, terminé en1032,679344953s.
Mission mathématique autonome ; aucun document du dépôt joint.
La réponse brute ne démontre aucune exclusion des supports π0/p00.

## Résultats et corrections analytiques

R1 : les marges fixent effectivement les masses sur chacun des deux
supports. Il faut définir séparément `ω=0` pour π0 et
`ω=2(α+3g−1)` pour p00. La formule brute pour ω, si elle était appliquée
à π0 dans `α+3g<1`, donnerait une masse négative et un mauvais modèle.
La formule de masse du cube000 vaut uniquement sur π0 ; sur p00 cette
cellule est absente. Ces deux expressions ne décrivent pas simultanément
un seul couplage.

Pour p00, les marges donnent exactement la masse ligne00
`1−αS−ω=3(1−μ2)`. Pour π0, la masse cube000 non négative donne
`α+3g≤1`. Puis `α+3g−μ2=g+sp/3>0` : pour s−, les populations
entières positives impliquent b≥2, donc g≥5q/3 et p<2q ; pour s+,
la positivité est immédiate. Ainsi μ2<1 sur π0. Le motif dur impose
θ≥0 et θ≤3μ1−3 ; μ1≥1. Enfin μ1=2μ2−3g<2, ce qui confirme R5
sous les hypothèses de faisabilité. Cela ne prouve aucune rationalité
centrale. Les coûts réduits de R1 sont confirmés en soustrayant les prix
π pour I,J,K, zéro pour L, et la constante−π pour le cube. Sur π0,
tous les prix valent zéro. Les cellules supplémentaires ont un coût
réduit strictement positif pour0<λ,ν<1 et Y=1−λν.

R3 : sur un intervalle où Ψθ est définie positive, avec
`Ψθ=Ψ−2t1θH` et `h(ξ)=ξᵀHξ`, la dérivation donne bien
`F′=2t1 h(ξ)` et `F″=8t1²(Hξ)ᵀΨθ⁻¹(Hξ)>0`.
La stricte convexité donne au plus une racine admissible ; elle ne
garantit pas l'existence d'une racine relaxée. L'affirmation d'existence
générique de la réponse n'est donc pas retenue.

Le système projeté4×4 n'est équivalent à toutes les cinq équations
stationnaires qu'après reconstruction de η et vérification de ses masses.
L'énoncé initial de R3 omet cette condition, pourtant réintroduite plus
loin dans la réponse. La condition définitive doit la conserver.

Enfin, singularité de Ψθ et `D=det(PλᵀΨθPλ)=0` ne sont pas
interchangeables. En algèbre linéaire, prendre Ψ=diag(1,1,1,0) dans
l'ordre(y,X,z,u) et Pλ de la réponse donne
`D=λ²(1+λ²)>0` pour λ>0 malgré Ψ singulière. Ce témoin réfute
l'implication générale utilisée, sans prétendre être un profil IG.
La branche singulière4×4 exige donc son propre argument.

## Reconstruction symbolique achevée

`check_reduced_form.py` reconstruit M par différences de paires, puis
projette sur(y,X,z,u), x=w=X. Après multiplication par9pq(p+q), les
dix entrées indépendantes de R2 et K11 coïncident exactement, pour s±
et les deux supports :44 identités polynomiales génériques. ω est corrigé
comme ci-dessus. Il ne s'agit pas d'un échantillonnage de paramètres.

R4 est également confirmé génériquement. Sa première identité est
exactement le résidu `Ry−Rz/ρ`, multiplié parρ9pq(p+q), avec son
terme en θ. Sa reconstruction par Γ correspond à la rangée w, après
multiplication par9pq(p+q). Les coefficients des quatre variables, les
constantes et la variation θ passent pour les quatre modèles :56
identités supplémentaires. Rapport `reduced_form_verification.json`.

Statut : R1/R5 corrigés et dérivation conditionnelle de convexité relus ;
R2/R4 corrigés vérifiés symboliquement (100 identités). Exclusion uniforme,
branche singulière4×4, rationalité et nouveauté historique restent
ouvertes. Aucun résultat brut inscrit comme théorème global.
