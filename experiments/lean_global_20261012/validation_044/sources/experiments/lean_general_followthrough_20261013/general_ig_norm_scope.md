# Noyau spectral général GH : portée compilée (13 octobre 2026)

Cette étape ajoute uniquement deux modules Lean, `DegreeSix.GeneralTensorNorm` et
`DegreeSix.GeneralTensorScalarReference`. Elle formalise le vrai problème de
norme tensorielle en dehors de D6, puis un certificat spectral pour un tenseur
réel à deux couches construit à partir du théorème CP existant. Elle ne clôt ni
FCL-071 ni FCL-072. Les définitions analytiques visées sont GH.1, GH.3 et GH.4
de `proofs/general_horizon_integer_margins.md`. Les notes
`proofs/eventual_layer_construction.md`,
`proofs/eventual_integer_structure.md`,
`proofs/sharp_integer_gap_asymptotics.md` et
`proofs/integer_gap_limit.md` ont été consultées pour les obligations
ultérieures ; aucune de leurs conclusions asymptotiques n'est importée comme
hypothèse cachée.

## Objet et quantificateurs

Une cellule est une fonction `Fin T → Fin m` ; l'indice `t` est l'ordre des
`T` tours. Un tenseur réel `A` donne un coefficient à chaque cellule. Le
domaine `unitDomain` contient **tous** les profils non négatifs `x` tels que,
pour chaque tour `t`, `∑ i, (x t i)^T = 1`. La norme `norm A` est le supremum
réel de la somme **multilinéaire complète**
`∑ e, A e * ∏ t, x t (e t)` sur ce domaine. Aucune diagonalisation, symétrie,
restriction à deux groupes ni positivité de `A` n'entre dans cette définition.
Le produit de simplexes `probabilityDomain` autorise aussi ses faces.

Pour `m>0` et `T>0`, `norm_maximizer` prouve par compacité l'atteinte de la
norme ; `probability_norm_attained` prouve l'atteinte de la fonction
probabiliste `∑ e, A e * ∏ t, (p t (e t))^(1/T)` ;
`probability_sup_eq_norm` identifie **les deux vrais suprema** par les
applications coordonnées `p=x^T` et `x=p^(1/T)`. Cela couvre également les
tenseurs signés et les profils de bord. `integer_probability_sup_eq_norm`
instancie l'égalité pour les incidences naturelles. Le code admet `T=1`
mathématiquement ; les énoncés IG et les applications causales du laboratoire
exigent `T≥2`. `m=0` est exclu des théorèmes d'atteinte : le simplexe est vide.

## Certificat à deux couches et existence du tenseur

`weighted_norm_le` est une borne AM–GM de la **vraie norme** pour tout
tenseur non négatif : si les marges pondérées de chaque mode et sommet
sont bornées par `R` fois la puissance `T` d'un potentiel positif, alors
`norm A≤R`. `scalarPotential` réalise le profil commun à deux valeurs
positives, mais le majorant vaut pour tous les profils concurrents.
`two_layer_norm_eq_scalar` fixe une partition des états en groupes bas/hauts
non vides (`l=lowSize high`, `r=highSize high`), `k<T`, un tenseur non
négatif porté uniquement par les couches `k,k+1`, leurs masses réelles
`a,b`, et **les quatre degrés exacts par couche, tour et sommet** :

| Couche | Sommet bas | Sommet haut |
| --- | --- | --- |
| `k` | `(T-k)a/(Tl)` | `ka/(Tr)` |
| `k+1` | `(T-k-1)b/(Tl)` | `(k+1)b/(Tr)` |

Si `z>0` satisfait l'équation GH.4
`l(ka+(k+1)bz)=r z^T((T-k)a+(T-k-1)bz)`, le théorème conclut
**`norm A=(a z^k+b z^(k+1))/(l+r z^T)`**. La borne inférieure évalue un
profil admissible réel ; la borne supérieure contrôle toutes les amplitudes
du domaine par AM–GM et les degrés exacts. Le résultat ne suppose pas que
les cellules de `A` soient symétriques.

`exists_scaled_two_layers` utilise le théorème compilé
`DegreeSix.GeneralCP.exists_two_layers` avec l'échelle entière
`S=T*l*r`. Les deux tenseurs naturels ont masses `Sa,Sb`, support dans
les couches requises et degrés entiers prescrits, sans comptage des cellules
binomiales. `exists_real_two_layer_gh` divise réellement leurs incidences
par `S>0` : pour **toute** paire de masses naturelles `a,b`, `k<T`, `T>0`
et deux groupes non vides, un tenseur réel non négatif avec les quatre
tables GH existe. `exists_gh_reference_norm` choisit ce vrai tenseur et,
pour un `z>0` satisfaisant GH.4, prouve simultanément son égalité de norme
et que ce `z` maximise le quotient GH.3 parmi **tous** les `w>0`. Ce
certificat n'est pas une simple attribution de valeur à une abstraction ;
il porte sur un témoin issu des incidences CP. La racine `z` est ici fournie
en hypothèse, et le témoin CP n'est pas déclaré uniforme cellule par cellule.

## Interface causale et limites

Le modèle analytique GH vise une machine commune à toutes les préparations
et politiques adaptatives, avec action avant observation, encodeur lisant le
label une fois, temps externe, et seulement `m` états de mémoire persistante.
Les nouveaux modules parlent exclusivement du tenseur de cellules et de sa
norme ; ils ne construisent pas cette machine ni ne prouvent le pont du
succès causal pour `T` général. Le paramètre `m` indexe ici exactement les
états à chaque tour et `T` l'ordre des modes ; aucune mémoire auxiliaire
n'est introduite par les définitions tensorielles.

Restent ouverts dans ces modules : l'existence et l'unicité de la racine
positive GH.4 (et `z>1` dans le régime IG), la réduction globale du minimum
relaxé à ces deux couches et donc l'identification de `lambda_q`, les
divisibilités et la réalisation entière optimale, la construction entière
à erreur `O(q^-3)` de FCL-071, la structure de **tous** les minimiseurs
entiers de FCL-072, les limites de l'écart entier et le raccord opérationnel
général. Les équations de masse `n=mq+r` et de marges `q/q+1` ne sont pas
conclues par le seul certificat générique : il faut spécialiser les masses
`a,b,k` GH et prouver les identités correspondantes. L'antériorité et la
nouveauté de ce morceau n'ont pas été auditées sur les textes primaires ;
aucune revendication de priorité n'est faite.

## Reproduction et archives

Compilations locales sous `flock -w45 /tmp/finite_causal_lab_lean.lock`,
avec `lean -j2`, au plus 540 secondes par essai. Le helper
`experiments/lean_general_followthrough_20261013/compile.py` a archivé
chaque source, journal et JSON de commande, durée, code retour et SHA-256.
Les commandes finales sont :

```bash
flock -w45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_followthrough_20261013/compile.py DegreeSix.GeneralTensorNorm --tag norm
flock -w45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_followthrough_20261013/compile.py DegreeSix.GeneralTensorScalarReference --tag scalar
```

Dernier essai de `GeneralTensorNorm` :
`norm_attempt_1791882066213632242_DegreeSix_GeneralTensorNorm.json`,
retour 0, source SHA-256
`1ac3cd3f93225474a56d1bf3986ae525194ee999e0eb7079adafa4ca8ef8fb28`.
Dernier essai de `GeneralTensorScalarReference` :
`scalar_attempt_1791883592179168614_DegreeSix_GeneralTensorScalarReference.json`,
retour 0, source SHA-256
`e6a2a57280026a209dd1a246a407e66b2cd04be3e286ee94b402824223f1e94d`.
Les deux journaux sont vides et ont SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Les 33 tentatives Lean (4 pour la norme, 29 pour le certificat scalaire)
conservent aussi les échecs de développement ; aucun `sorry`, `admit`,
`axiom`, `native_decide` ou `trace_state` n'apparaît dans les deux sources.
Les sources préexistantes, manuscrits, registre et Git n'ont pas été modifiés
dans ce sous-travail. Aucun commit ni accès réseau.
