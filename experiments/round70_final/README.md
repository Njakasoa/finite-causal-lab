# Correction du raccord70 après gel

Le premier raccord gelé dans round70 est conservé intégralement. Son
rejeu global a passé les contrôles0à8, puis a échoué : point_review.py
ignore --output et écrit à son chemin fixe. Le fichier point_review.json
a été réécrit avec des octets identiques. Les3332empreintes du premier
inventaire ont toutes été revérifiées inchangées ; aucun résultat
scientifique ni source gelée n'a été modifié.

point_replay.py importe le module gelé et appelle son main inchangé.
Il remplace temporairement sa seule liaison locale Path par une sous-classe
dont write_text exige la destination point_review.json exacte et redirige
cette unique écriture vers --output. Il vérifie une écriture, l'égalité
octet pour octet du résultat et l'absence de modification de l'archive.
Il n'altère ni le code source ni une expression de calcul scientifique.

Le raccord corrigé rejoue les13contrôles dans un dossier temporaire,
compare toutes les sorties aux archives, puis vérifie l'inventaire étendu.
La preuve canonique et les trois manifestes de feuilles restent inchangés.
Le premier défaut de raccord et ses empreintes sont dans initial_failure.json.

```bash
python3 -B -m experiments.round70_final.reproduce
```

La nouvelle affectation réelle du lanceur global est vérifiée par
experiments.round70_final.validate. Les résultats restent PL70/FCL-244,
114−ouvert, NR70préparatoire et diagnostics bornés. Aucun résultat
Claude ni percée majeure n'est ajouté par cette correction.
