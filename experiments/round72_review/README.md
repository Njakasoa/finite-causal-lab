# Jalon72 — contre-audit catégoriel indépendant

Avis scientifique favorable sur MX72 et CO72, après relecture des versions
finales canoniques et autorisation documentaire de la racine. Le gel est
annoncé séparément avec l'empreinte de manifest.json ; ce dossier devient
alors immuable. Base de travail : 89e7464eefa1509dead0900e7b59a75717d45023.

La reconstruction part des cellules et ordres faibles SC51 figés, puis
résout localement les marges et les deux duals. Aucun modèle nouveau72
racine, analytique ou constructeur n'est importé, même transitivement.
Le conteneur Poly de round62 est seul réutilisé ; ses formules de moments
ne sont pas appelées. Les données racine ne sont comparées qu'après la
reconstruction complète. Python standard et Fraction exclusivement.

| Objet | Résultat exact |
|---|---|
| Inventaire | 42 cartes mixtes, rang6, noyau de dimension1 |
| Contextes | 80 bruts/48 normalisés ; 10 bruts/6 normalisés impossibles par t forcé ; 70 bruts/42 normalisés physiques |
| Stationnarité | 96 cas signés de sur-couverture, dont84 d'ordre physique ; 1 344 numérateurs de masses |
| Identités | 1 152 marges,960 variations d'ancres,480 composantes MX72.5 |
| Raccord canonique | 1 920 empreintes concordantes ; quatre mutations rejetées |
| Exposition | 98 domaines,1 372 coûts réduits hors support ; 6 696 coefficients Bernstein≥0, dont3 682 positifs ; inverse exact |
| Frontière a=b | 28 colonnes supplémentaires, toutes reconnues dans les sept doubles liaisons DL65 |
| CO12 | 115 bornes de paires,176 coefficients≥0 dont87 positifs ; 36 identités CO avec les deux directions de masses |
| Diagnostic borné | 116/140 contextes signés avec marges non négatives et exposition rationnelle ; aucune stationnarité revendiquée |

Les douze cartes exclues sont50,52,53,74,75,76,77,107,108,163,172,173,
pour les deux signes. Dix sont hors H0∪H1. Restent30 cartes mixtes, dont26
hors H0∪H1 et quatre compatibles113,161,164,165. Les seules cartes dont
le circuit force directement l'alignement sont113 et161. Aucune exclusion
générale des36 cartes initialement hors alignement n'est établie.

Contrat : IG/CP/PB, T=3, huit populations entières positives, c=2l−r>0,
h=2r−l>0, hard1000 strict et exactement une paire dure utilisable. Les sept
colonnes sont tendues pour le même dual. Le couplage stationnaire effectivement
considéré doit être contenu dans7 ; le raccord des coûts réduits justifie
ce contenu hors des unions8 traitées explicitement. Les masses nulles et
matrices singulières sont admises. Toujours0<a,b<1,t>0 ; a=b n'est jamais
imposé. Le q=1/r de population ne désigne pas la taille IG.

Les deux preuves canoniques sont proofs/mixed_full_stationarity_reconstruction.md
et proofs/mixed_co_obstructions.md. audit.md donne la contrelecture,
identities.md les conventions, session.md les commandes et errors.md les
échecs conservés. provenance.json et manifest.json portent les empreintes.
Aucune formalisation compilée, réalisation CP nouvelle ou nouveauté primaire
n'est revendiquée. H0∪H1, les supports sans circuit, les populations absentes
et le raccord global restent ouverts. Borne32 et degré maximal certifié6
inchangés.

Les cinq commandes suivantes n'écrivent que le chemin --output demandé.
Exécutées avec -B, elles ne créent pas de cache Python. Chacune impose
signal.alarm(540) ; les expériences de cette feuille ont été séquentielles.

```sh
python3 -B -m experiments.round72_review.inventory --output /tmp/round72_inventory_review.json
python3 -B -m experiments.round72_review.check --root-verification experiments/round72/full_stationarity_verification.json --output /tmp/round72_stationarity_review.json
python3 -B -m experiments.round72_review.exposure_check --output /tmp/round72_exposure_review.json
python3 -B -m experiments.round72_review.co_check --output /tmp/round72_co_review.json
python3 -B -m experiments.round72_review.point_check --population-bound 12 --output /tmp/round72_points_review.json
```

Les résultats sont stables hors elapsed_seconds et, pour check, la chaîne
de chemin du fichier de comparaison. Aucun manifeste d'une autre feuille72
n'a été lu avant ce gel. Aucun suivi racine ni historique≤71 n'a été modifié.
