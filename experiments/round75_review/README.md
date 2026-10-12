# Revue indépendante75

Avis favorable126..129/216/217 sous IG/CP/PB, T=3, huit populations entières
positives, c,h>0, hard1000 strict, une paire dure utilisable et sept
colonnes douces tendues pour un même dual. Angles indépendants, masses
nulles et matrices énergétiques singulières admises. Voir `audit.md` pour
le contrat et les limites. Sous-lot gelé sur autorisation explicite racine,
avec empreintes propres et dépendances dans `manifest.json`.

- `model.py` reconstruit huit catégories, marges, moments et MX72.
- `check.py` vérifie228simplexes,1059960positions,935023coefficients positifs
  et371faces nulles exclues ; inverses angulaire, affine et triangulaire.
- `exposure.py` reconstruit28domaines et196coûts réduits :192stricts,
  4diagonaux nuls explicitement raccordés àDL65 par les unions116/117.
- `mutations.py` rejette36corruptions, triangle et diagonale inclus.
- `final_216_217/coefficients.json` et `final_126_129/coefficients.json`
  conservent les listes rationnelles recalculées.

    python3 -B -m experiments.round75_review.check --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round75_review.check --certificate experiments/round75_construct/certificate_126_129.json --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round75_review.exposure --index 126 --index 127 --index 128 --index 129 --index 216 --index 217 --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round75_review.mutations --output OUTPUT_DIRECTORY

Chaque commande a une alarme540s, n'utilise qu'un processus de calcul et
redirige toutes ses sorties de fichiers dans `OUTPUT_DIRECTORY`.
Le checker accepte aussi `--certificate PATH` et des `--case INDEX SIGN`.
Sans `--case`, les4ou8obligations attendues sont inférées depuis la famille
connue et les obligations manquantes sont refusées. Les mutations acceptent
`--certificate PATH` pour216/217 et `--family-certificate PATH` pour126..129.
Les sorties stables `verification.json`, `exposure_verification.json` et
`mutation_verification.json` se comparent après retrait de la clé
supérieure `elapsed_seconds`. `coefficients.json` se compare octet pour
octet. Aucun modèle constructeur75 n'est importé.
