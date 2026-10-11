# Sous-lot analytique74

Dix branches mixtes signées sont exclues uniformément par les marges :
49−,51−,109+,145−,165−,189−,191−,193−,207−,209−. Leur certificat de
Farkas utilise des coefficients entiers non négatifs sur14 masses et deux
covecteurs sur8 catégories. La diagonale109+ requiert explicitement DL65
pour l'union116 ; les cinq autres lignes additionnelles ont un coefficient0.
Masses nulles et matrices singulières restent admises ; a,b indépendants.

Statut : preuves analytiques et vérifications exactes PASS, contrelectures
indépendantes favorables ; GEL scientifique74 favorable sur instruction
explicite de la racine. Aucune étiquette complète n'est fermée
par ces seules dix branches :30 étiquettes restent,60 obligations signées
deviennent50. Voir margin_obstructions.md pour le contrat et la provenance.

Un témoin exact48− explique la limite des quatre bornes extrémales CO
traitées séparément. Il ne construit aucune masse commune ni aucun optimum.
Voir companion_relaxation_limit.md et companion_witness_verification.json.

Depuis la racine du dépôt, Python standard et Fraction uniquement :

```sh
python3 -B -m experiments.round74_analytic.check_margin_certificate
python3 -B -m experiments.round74_analytic.check_companion_witness
```

Chaque contrôleur accepte --output pour un rejeu sans modifier les sorties
candidates, et impose alarm540s. Le premier ne charge aucun constructeur,
module historique exécutable ou modèle énergétique. Il vérifie directement
140 coefficients de cellules,50 coefficients de marges et5 mutations.
Le second vérifie un seul point précis, sans scan, en reconstruisant les
catégories physiques et les compagnons.

build_margin_certificate.py conserve la découverte FME et ses paramètres ;
margin_probe.py conserve la première projection exploratoire et son échec
d'arithmétique initial. Aucune absence dans les50 autres signes n'est une
preuve d'impossibilité ou d'existence. Tous les fichiers de ce lot sont
dans experiments/round74_analytic ; les historiques et suivis globaux
restent à la responsabilité de la racine.

Gel final : manifest.json recense les empreintes de tous les fichiers. Les
versions candidates des textes sont conservées ; les JSON scientifiques et
les échecs ne sont pas réécrits. integrity_before_freeze.json vérifie leurs
empreintes existantes sans rejouer des calculs inchangés. Après ce gel, aucun
fichier du sous-lot ne sera modifié.
