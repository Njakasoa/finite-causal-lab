# Portée — limites inverse-puissance générales par classe

Cette contribution ajoute uniquement `GeneralTensorInversePowerLimits.lean` et
`GeneralTensorGHClassConsequences.lean`. Elle ne remplace aucun module G039,
aucun ancien lot, aucun registre, README, STATE ni goal partagé.

## Énoncé terminal compilé

`DegreeSix.GeneralTensor.gh_global_class_variational_inverse_power_limits`
s'applique à tous les entiers fixés m,T≥2 et 0<r<m. Il reprend de G039 :

- une borne D≥0, une même famille finie de profils centrés et une période
  suffisante P>0, choisies avant les classes s<P ;
- dans chaque classe, un vrai profil ensemencé, un tenseur IG faisable B,
  l'atteinte du minimum variationnel par B et une représentation réelle
  finie C≥0 de ce minimum ;
- pour toute suite q_n→∞ finalement congrue à s modulo P, la convergence
  du vrai écart q_n³(M_qn−λ_qn) vers C.

Il ajoute, pour chacune de ces suites :

    q_n⁴ (1−(λ_qn/M_qn)^T) → T C,
    q_n^(T+4) (λ_qn^(−T)−M_qn^(−T)) → T C.

Ici λ est le vrai minimum relaxé, et M le vrai minimum sur TOUS les tenseurs
naturels de masse mq+r. Leur définition et leur domaine ne sont pas changés.
Aucun profil, support, équilibre ou candidat particulier n'est supposé pour
les concurrents entiers. Les constantes peuvent dépendre de la classe ; la
période n'est pas déclarée minimale.

## Dérivation, sans convergence ajoutée comme prémisse terminale

`finite_gh_minima_ratio_limits` dérive λ_q/q→1 et M_q/q→1 des DEUX
théorèmes de développement scalaire G035 pour les vrais minima. Le lemme
`first_order_ratio_of_second_order_scaled_limit` utilise la seule identité,
valable pour q≠0 :

    F/q = [q(F−q−a)] q^(−2) + 1 + a/q.

Les inverses q⁻¹ tendent vers zéro par q→∞. La non-annulation de q est
obtenue finalement par q≥1, jamais postulée dans le terminal de classe.

`relative_inverse_power_factorization` prouve exactement :

    q⁴(1−(L/M)^T)
      = [q³(M−L)] (q/M) Σ_(j<T) (L/M)^j.

Le rapport L/M tend vers 1, q/M vers 1 et la somme finie vers T. Cette
factorisation ne divise ni par M−L, ni par C. `C=0` est donc inclus sans
hypothèse distincte. Le format matriciel exceptionnel T=2 à reste nul
conserve le C=0 construit par G039.

`absolute_inverse_power_factorization` prouve exactement :

    q^(T+4)(1/L^T−1/M^T)
      = (q/L)^T [q⁴(1−(L/M)^T)].

Le dernier facteur multiplicatif (q/L)^T tend vers 1. L'exposant naturel T
est arbitraire dans le transfert algébrique abstrait ; le raccord aux
minima tensoriels utilise bien m,T≥2 et 0<r<m.

## Positivité et notation Lean

`finite_gh_minima_positive` dérive pour CHAQUE q≥1 :

    0 < λ_q,  λ_q ≤ M_q,  0 < M_q.

En effet, G039/G035 importent la stricte inégalité q<λ_q déjà compilée et
la relaxation est inférieure au minimum entier. Les puissances naturelles
des deux dénominateurs sont donc strictement positives et non nulles.
Le seuil affiché est q≥1, et non seulement un seuil asymptotique non nommé.
À q=0 les fonctions Lean restent définies par les inverses totaux du corps ;
aucune interprétation de déficit à dénominateur strictement positif n'y est
revendiquée. Toute suite divergente satisfait finalement le seuil strict.

Toutes les valeurs λ,M,q après coercition sont réelles. `1 / L ^ T`
signifie `1 / (L ^ T)` et vaut `(L⁻¹)^T`. Le théorème
`tensor_absolute_inverse_power_notation` compile cette identité de notation.
L'expression mathématique L^(−T) désigne donc la puissance T de l'inverse
réel ; aucun inverse naturel ni exposant naturel négatif n'est utilisé.

## Limites de portée

Le résultat est une formalisation Lean compilée de conséquences TENSORIELLES
de G035/G039. Il ne définit aucune nouvelle interface causale, préparation,
mémoire ou probabilité opérationnelle. Identifier M^(−T) à un succès causal
général exige toujours le pont causal FCL-073, encore ouvert. La preuve
opérationnelle D6 déjà existante n'est pas étendue ici aux formats généraux.
Les correspondances complètes D6/générales, la classification des constantes
strictement positives, le critère complet du noyau et la formule pseudo-inverse
ne sont pas fermés par ces deux modules. Aucun audit primaire d'antériorité
n'a été ajouté ; aucune nouveauté historique n'est revendiquée.
