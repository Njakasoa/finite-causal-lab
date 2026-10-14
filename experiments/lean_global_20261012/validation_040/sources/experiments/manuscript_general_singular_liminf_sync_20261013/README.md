# Préparation locale du manuscrit 0.12

Ce dossier prépare une version **strictement dérivée de** `manuscripts/degree_six/main_v0_11.tex` (SHA256 `e91e26d1bd9a1ae8ab5759f16af38e6ac11aaf297752ed712e25e3fad40b651a`). Le fichier `draft_main_v0_12.tex` est un brouillon documentaire ; il signale explicitement que le certificat global G036 est en attente et ne remplace pas `main_v0_12.tex`. Aucun compteur G036 inconnu n'est prérempli.

Le mécanisme est prêt pour le **signal explicite du root constatant l'acceptation de `validation_036/verification.json`**. Seulement alors, sous WSL2 et dans ce dépôt local, lancer dans cet ordre :

```text
python3 -B experiments/manuscript_general_singular_liminf_sync_20261013/prepare.py validation_036
python3 -B experiments/manuscript_general_singular_liminf_sync_20261013/compile_wsl.py validation_036
```

Après lecture du PDF et ajout de l'attestation de revue finale dans `internal_review.md`, lancer :

```text
python3 -B experiments/manuscript_general_singular_liminf_sync_20261013/verify.py validation_036
```

`prepare.py` vérifie le certificat Lean et le gel des 20 fichiers manuscrit 0.2–0.11, des 25 artefacts du certificat 0.11 et des 33 artefacts hérités du certificat 0.10. Il reproduit les 14 énoncés, 13 preuves et 15 références littéralement, ainsi que les 104 anciens identifiants Lean, puis ajoute dix noms publics précis. `compile_wsl.py` utilise uniquement le Tectonic WSL2 épinglé `0.17.0` à l'empreinte `a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da`, avec `--untrusted --only-cached`, sans réseau, installation, shell escape ni publication. Chaque essai est conservé avec source, journaux, PDF et métadonnées ; le timeout est 540 secondes. `verify.py` exige le contrôle documentaire et PDF final avant d'installer le nouveau PDF et son certificat. Aucun script ne modifie les anciens manuscrits, le registre ou `STATE.md`.

La version 0.11 compte 30 pages ; l'essai Tectonic 003 de 0.12 en compte 31. La revue finale de cet essai est consignée dans `internal_review.md`.
