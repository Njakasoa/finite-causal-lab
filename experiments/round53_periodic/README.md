# NP53 — Incréments fixes, corps des coordonnées et dénominateurs

Tour 53, base `39f0f1421124df8bd1ad404843628b65a2f1a215`.
La [preuve NP53](../../proofs/nonperiodic_sharp_integer_gap.md) établit trois
conséquences de D6 pour `(m,T,r)=(16,3,10)`, `q≡7 mod45` :

- le corps des coordonnées de tout couplage algébrique globalement optimal
  contient `Q(E*)`, de degré six, même lorsque le Laplacien est singulier ;
- un calendrier entier à incrément fixe ne peut atteindre le coefficient
  optimal `C` de l'écart `q^-3` ; une borne positive explicite dépend de
  son incrément de taille ;
- aucun ensemble infini de calendriers exactement optimaux n'est
  semilinéaire, donc définissable dans l'arithmétique de Presburger.

La périodicité concerne la taille `q` de la construction ; `n=16q+10`
varie, tandis que les seize états persistants et les trois tours sont fixes.
Les suites rationnelles variables et les bibliothèques de blocs utilisées
avec des fréquences non périodiques restent permises. L'exposant de hauteur
270 n'est pas annoncé optimal. Aucune convexité stricte globale, unicité
ou continuité du pseudoinverse au bord n'est utilisée.

```sh
python3 -B experiments/round53_periodic/check.py --output /tmp/np53-review.json
```

Ce contrôle ciblé utilise seulement Python standard et des fractions exactes,
un processus et une alarme de 540 s. Durée initiale : 0,337 s. `--output`
permet de reproduire les résultats sans écraser `verification.json` gelé.
Les deux altérations non estimables sont rejetées. Ce programme ne prouve
pas les quantificateurs universels de NP53 ; ceux-ci sont analytiques.

- `check.py` : inclusion explicite des corps et vrai couplage singulier sur
  48 sommets, avec marges et équations complètes.
- `verification.json` : expressions de `theta` et `tau` dans `Q(E*)`, bloc
  principal, énergie et contrôles exacts.
- `review.md` : raccords analytiques, portée du contrôle et revue parentale.
- `precision_review.md` : contre-relecture du checker de constantes root.
- `errors.md` : incidents de chemins/interpréteur/contrat de statut conservés.
- `commands.json` et `manifest.json` : reproduction, limites et empreintes.

Les preuves et certificats antérieurs jusqu'au tour 52 restent inchangés.
L'audit primaire est [literature/round53.md](../../literature/round53.md) ;
aucune priorité historique ni formalisation compilée n'est revendiquée.
