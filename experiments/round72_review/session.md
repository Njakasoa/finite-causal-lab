# Session de contre-audit72

Base déclarée : 89e7464eefa1509dead0900e7b59a75717d45023.
Propriété exclusive : experiments/round72_review/. Configuration héritée
Sol6.1Max. Langue française, Python standard et Fraction ; un calcul à la
fois, signal.alarm(540) sur chaque expérience. Aucun réseau, aucun Claude,
aucun nouvel agent, aucun push ni modification des suivis racine. Le prompt68
externe demeure en attente d'accord précis ; aucune transmission effectuée.

README.md,STATE.md,RESEARCH_QUESTION.md,AGENTS.md et la prochaine piste71
ont été lus avant la construction. Ces suivis mutables ne sont pas figés
comme dépendances. Les sources scientifiques et preuves effectivement
requises sont énumérées dans provenance.json/manifest.json. Aucun manifeste
d'une autre feuille72 n'a été lu avant GEL72.

Les commandes de calcul ont été exécutées séquentiellement depuis la racine
du dépôt. Les modules acceptent tous --output ; les premiers appels sans
cet argument ont produit leurs archives dans ce dossier seulement.

```sh
python3 -B -m experiments.round72_review.inventory
python3 -B -m experiments.round72_review.check > experiments/round72_review/check.log 2>&1
python3 -B -m experiments.round72_review.exposure_check > experiments/round72_review/exposure_check.log 2>&1
python3 -B -m experiments.round72_review.point_check > experiments/round72_review/point_check.log 2>&1
python3 -B -m experiments.round72_review.co_check > experiments/round72_review/co_check.log 2>&1
```

L'assertion initiale d'inventaire a échoué ; sources et cause sont archivées.
Les appels check et co_check ont été rejoués après ajout du raccord canonique
et de l'audit explicite des diagonales ; les octets antérieurs sont conservés
avec préfixe before_canonical_. L'inventaire a été rejoué uniquement pour
actualiser l'empreinte de model.py après ajout du projecteur de marges ;
son premier résultat est before_metadata_inventory.json.

Résultats finaux : inventaire PASS ; check PASS24,339s ; exposition
PASS0,849s ; CO PASS5,619s ; points bornés PASS0,391s. Ces durées sont les
métadonnées des replays archivés, non des bornes de complexité. Les cinq
interfaces --output temporaires sont données dans README.md ; elles écrivent
uniquement dans le chemin demandé et ne changent pas les archives avec -B.

L'inventaire SC51 et les marges/énergies ont été reconstruits avant comparaison
au catalogue64 et aux données racine72. Les nouveaux fichiers root/analytic72
n'ont été lus qu'après avis de disponibilité. Ils ne sont jamais importés
par les contrôles. Les preuves primaires SP51,SC51,CK51,DL65 et CO.1–2 ont
été relues localement, sans contenu supposé d'une source inaccessible.
Aucun audit bibliographique externe nouveau72 n'est revendiqué.

La racine a contre-lu favorablement exposure_check.py,co_check.py, les
reconstructions catégorielles, les résultats et le raccord DL65. Cette feuille
a contre-lu favorablement les deux textes MX72/CO72, puis les ultimes changements
de portée/statut : MX72 vise le couplage stationnaire effectivement considéré,
CO72 garde les deux signes et la fermeture a=b. La racine a déclaré les deux
textes stables et autorisé le GEL après documentation/dépendances.

Le gel final porte sur les fichiers de cette feuille et leurs dépendances
scientifiques stables. Les six suivis mutables README.md,STATE.md,
RESEARCH_QUESTION.md,reports/claims.json,reproduce.py et
experiments/round4/entropy_provenance.json sont exclus. Les données de
comparaison racine sont figées par empreinte, sans importer leur code.
Après l'annonce GEL72 scientifique favorable, aucun fichier de ce dossier
ne doit être modifié. Les futurs raccords doivent employer --output temporaire.
