# Périmètre — synchronisation manuscrit 0.17

Le certificat mathématique G040 accepté est
`experiments/lean_global_20261012/validation_040/verification.json`, SHA256
`f84c236b3d838ea05422b41bc6f2bb3d060dfe414c9ded944270cdb032f0afef`.
Il couvre 446 modules, 2830 déclarations auditées, dont 69 nouvelles,
12 modules fraîchement compilés, 47 générateurs et 1603 entrées gelées.
La source draft et son préflight mathématique sont des entrées G040 immuables.

La source finale 0.17 est préparée depuis ce draft épinglé, avec mise à jour
documentaire du statut G040 accepté et disposition des nouvelles formules
sur plusieurs lignes. Les 14 énoncés, 13 preuves, 15 références et 154 noms
Lean anciens restent littéralement préservés. Les 18 nouveaux noms sont
vérifiés dans le véritable audit G040, soit 172 noms au total. La seule
existence d'un nom dans une source Lean ne suffit pas à ce contrôle.

Les 30 fichiers de manuscrits antérieurs et les 201 artefacts de vérification
antérieurs sont vérifiés par leurs empreintes avant et après le traitement.
Les anciens certificats et scripts ne sont pas exécutés ni modifiés.
Aucun registre, README, STATE, question de recherche ou goal n'est modifié
par ce pipeline. Les entrées de registre proposées dans le futur certificat
documentaire restent des données à disposition de l'orchestration root.

`root_release.json` lie l'autorisation explicite de préparation et de rendu
au certificat G040 réel. Aucune source finale ni commande Tectonic ne peut
passer les portes du pipeline sans cette liaison. Le rendu emploie le
Tectonic WSL2 déjà installé et épinglé, version 0.17.0, SHA256 exécutable
`a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da`,
avec `--untrusted --only-cached`, timeout 540 secondes et archivage séparé
de chaque tentative, réussie, échouée ou expirée. Aucun téléchargement ni
installation de logiciel n'est implémenté.

Le PDF candidat reste dans son dossier `attemptNNN` avant les revues visuelles
root et Luna. `verify.py` exige un `internal_review.md` contenant les trois
marqueurs suivants et les SHA256 de la source, du candidat PDF et de G040 :

- `REVUE_FINALE_G040_MANUSCRIT_ACHEVEE` ;
- `REVUE_VISUELLE_ROOT_G040_MANUSCRIT_ACHEVEE` ;
- `REVUE_VISUELLE_LUNA_G040_MANUSCRIT_ACHEVEE`.

L'installation locale sous `manuscripts/degree_six/main_v0_17.pdf` et la
création du certificat final ne sont autorisées qu'après ces deux revues
et le signal root correspondant. Le statut attendu est
`PASS_WSL_MANUSCRIPT_V0_17_GENERAL_CLASS_POSITIVITY_SYNC`.

Le manuscrit documente le noyau centré complet du vrai tenseur, la
pseudo-inverse construite et ses quatre équations de Penrose, la dichotomie
d'énergie finie/infinie, les classifications zéro/positif de classe, la
récupération de l'égalité exacte éventuelle et les trois limites sous un
même choix de D, famille finie et période. Le raccord causal général,
les correspondances D6/générales/opérationnelles complètes, les obligations
historiques restantes et l'antériorité ne sont pas fermés. Aucun nouveau
texte primaire n'est ajouté, aucune nouveauté historique n'est revendiquée,
et aucun document n'est publié ou transmis à un service extérieur.
