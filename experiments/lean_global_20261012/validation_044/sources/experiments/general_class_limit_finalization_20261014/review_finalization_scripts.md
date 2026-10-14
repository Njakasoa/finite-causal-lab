# Revue statique des scripts de finalisation G039

Les quatre scripts ont été lus sans exécution mutative. Leur séquence prévue est
cohérente : intégrer d’abord le jalon formel au registre, synchroniser les
résumés d’état ensuite, intégrer le manuscrit 0.16 après son certificat et sa
revue indépendante, puis produire `final_integrity.json` en dernier.

- `finalize_registry.py` vérifie l’empreinte du certificat, son statut et ses
  compteurs, le scope vrai/faux, les empreintes des sources et le registre de
  départ. Il limite la modification de revendication à FCL-075 et conserve les
  40 vérifications antérieures. L’échec d’une ancienne phrase de statut exacte
  bloque volontairement l’intégration au lieu de la remplacer approximativement.
- `update_state.py` exige l’empreinte du registre intégré et garde le goal
  incomplet. Il insère une même section G039 dans les quatre documents d’état,
  en séparant le résultat par classe des obligations encore ouvertes.
- `finalize_manuscript.py` attend le certificat de synchronisation WSL 0.16,
  vérifie son lien au certificat Lean et ses artefacts, et exige la revue
  indépendante du manuscrit. Il préserve les autres champs du registre et vérifie
  le paragraphe d’état attendu avant remplacement.
- `verify_final.py` recoupe les sources, snapshots, binaires compilés, journaux,
  dépendances, artefacts historiques, registre, revue globale, revue manuscrit,
  état du goal et consultation archivée. Il écrit `final_integrity.json` à la
  fin ; ce fichier est déclaré immuable et le script échoue s’il existe déjà.

Aucun défaut bloquant n’apparaît à la lecture statique. Les assertions supposent
les entrées et textes exacts du snapshot G039 ; elles doivent donc être utilisées
dans l’ordre prévu, après réception et revue visuelle du PDF/image 0.16. En
particulier, ne pas exécuter `finalize_manuscript.py` avant disponibilité du
certificat WSL et de `manuscript_independent_review.md`, ni `verify_final.py`
avant la fin de toutes les intégrations, car le dernier écrit son rapport
d’intégrité immuable.
