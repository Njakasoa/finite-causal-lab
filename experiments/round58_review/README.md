# Tour58 — contre-revue centrale à cinq tours

Base `9e265da`. Sol6.1Max, fichiers distincts, sans modification historique.
Verdict favorable NS58 : énergie globale704326304/218700093 et constante
IG37197232930000/12668659314119091 pour m23,T5,r10,q≡81mod325. Le potentiel
optimal est unique, rationnel et non scalaire.

Le vérificateur indépendant couvre les108orbites via640patrons de
catégories, avec relèvement uniforme couvrant3887000cellules. Il vérifie
aussi l'obstruction conditionnelle scalaire et le diagnostic rationnel
du sous-espace de reconstruction. Aucun import du constructeur ou du
contrôleur root, aucun solveur flottant.

```bash
python3 -B experiments/round58_review/check.py --output /tmp/ns58-independent.json
```

Entrée par défaut : `experiments/round58_central/certificate.json`, modifiable
par `--certificate`. Sortie par défaut : `verification.json` dans ce dossier.
L'option `--output` préserve les fichiers gelés. Python standard, calcul
rationnel exact, alarme540secondes ; exécution de référence environ0,043s.

Voir `review.md` pour la portée, `capacity_notes.md` pour le raccord SC/CI,
`errors.md` pour les gardes conservées et `manifest.json` pour les empreintes.
Preuve analytique et certificat fini, aucune formalisation compilée,
aucun degré supérieur à six ni priorité historique revendiqués.
