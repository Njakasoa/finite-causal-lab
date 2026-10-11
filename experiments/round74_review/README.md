# Revue indépendante74

Avis favorable sous IG/CP/PB, T=3, huit populations entières positives,
c,h>0, hard1000 strict, exactement une paire dure utilisable et sept
colonnes douces tendues pour le même dual. Les angles sont indépendants,
les masses nulles et matrices énergétiques singulières sont admises.
Voir `audit.md` pour le contrat entier et les limites.

- `model.py` reconstruit huit catégories, marges, moments et MX72.
- `check.py` vérifie les10 Farkas et144−/144+/145+ :90cellules,
  329670positions,310915positifs,79faces nulles exclues ;22.449s.
- `exposure.py` reconstruit42domaines et294coûts réduits ;0.161s.
- `mutations.py` rejette16corruptions ;8.734s.
- `coefficients.json` conserve les listes rationnelles complètes.
- `final_integrity.json` compare les résultats et empreintes ; ce n'est
  pas un gel scientifique ni un certificat de préservation globale.

Reproduction sans modification du lot :

    python3 -B -m experiments.round74_review.check --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round74_review.exposure --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round74_review.mutations --output OUTPUT_DIRECTORY

Chaque commande a une alarme540s ; Python standard, un processus de calcul.
Le sous-lot est gelé après autorisation explicite du parent ; voir
`manifest.json`. La racine reste responsable de la validation globale.

Sorties stables : `verification.json`, `exposure_verification.json` et
`mutation_verification.json` se comparent exactement après retrait de la
clé supérieure `elapsed_seconds`. `coefficients.json` se compare octet
pour octet. Les trois interfaces acceptent `--output DIRECTORY` et
redirigent tous leurs effets secondaires dans ce répertoire.
