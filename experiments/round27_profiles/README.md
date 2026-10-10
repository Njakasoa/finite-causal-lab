# Question globale de norme minimale, boucle 27

Le lot compare des classes entières IG, pas seulement les valeurs de profils
fixés. La borne arithmétique croissante `g(N)` et le saut de norme `+2`
excluent TOUS les profils non minimaux dans trois classes sélectionnées.

- `m14,T3,r5,q31 mod135` : minimum global exact `E=71407/18176`,
  coefficient IG `185913225/11171987456`.
- `m15,T3,r6,q4 mod9` : tous les optima ont `N=N0`, valeur globale ouverte.
- `m33,T3,r12,q29 mod42` : même conclusion et même limite.

Toutes les listes minimales sont conservées et vérifiées : seize profils,
trois attainers de la borne AC et treize certificats de Farkas. Six graines
entières CP sont directement recomptées. Huit mutations sont rejetées.

La preuve universelle `proofs/global_minimal_profile_question.md` établit
aussi la formule globale dans les régimes extrêmes `k=0` ou `k=T-1`, et
réfute une méthode trop forte de comparaison par orbitope. Elle ne tranche
pas la suffisance générale de `N0` dans le régime intérieur à trois tours.
La rationalité des profils identiques est traitée dans le fichier EP de
root ; elle n’implique pas l’optimalité globale de cette symétrie.

À la racine du dépôt :

```sh
python3 experiments/round27_profiles/reproduce.py
```

Le constructeur n’effectue que des LP Fraction de faisabilité et quatre
mélanges rationnels prédéfinis. Le checker reconstruit les données sans
importer le constructeur ni aucun solveur. Standard library uniquement,
un processus de calcul à la fois, alarme 470 secondes par commande. Aucun
fichier antérieur modifié, aucun commit. Manifestes, échecs et commandes
sont conservés localement. Aucun audit d’antériorité ni compilation formelle
revendiqué.
