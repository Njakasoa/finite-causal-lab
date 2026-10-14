# Synchronisation locale du manuscrit 0.16 avec G039

Le mode `prepare.py --draft` conserve un brouillon non certifié dans ce dossier.
Les modes finaux exigent le certificat G039 accepté et un `root_release.json`
reproduisant le signal PASS explicite du parent avec l’empreinte du certificat.
Après ce signal : `python3 -B experiments/manuscript_general_class_limit_sync_20261014/prepare.py validation_039`, puis `compile_wsl.py validation_039`.
Après revue visuelle root et Luna documentée : `verify.py validation_039` installe une seule fois le PDF et son certificat local.
Aucune publication ; toutes versions et vérifications antérieures sont immuables.
