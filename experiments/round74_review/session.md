# Session de revue74 — 12 octobre2026

Mission du parent : reconstruire les dix témoins Farkas, la couverture
des profils et la strictesse des obstructions144+/145+, puis144− après
réception de son séparateur. Travail limité à `experiments/round74_review`.
Aucun agent enfant, appel externe, publication ou modification historique.

AGENTS.md et les contextes README.md, STATE.md, RESEARCH_QUESTION.md ont
été consultés, ainsi que les deux preuves CO72/MX72 et les cellules SC51/64.
Les sorties contextuelles volumineuses initiales ont été tronquées ; les
preuves et la section formelle de quantificateurs ont ensuite été lues
séparément. Le premier terminal sans élévation n'a pu créer de processus ;
les lectures et calculs locaux suivants ont utilisé /bin/bash login=false
avec l'autorisation de sandbox disponible.

Le premier replay indépendant passe en22.368s. Il reconstruit90 cellules,
329670 positions,310915 positifs et79 faces nulles physiquement exclues.
Le contenu effectif des supports passe séparément :42 domaines,294 coûts
réduits,0.159s. La seule diagonale qui demande DL65 est109+ union116,
car sa nouvelle colonne a poids−1. Les deux étiquettes144/145 ont paire00/L0.

Le parent a demandé une option de redirection complète avant gel. La
version initiale et le résultat initial sont conservés, avec comparaison
d'empreinte exacte du premier script. Les trois contrôleurs acceptent
désormais `--output DIRECTORY`. Une attaque par mutations et un replay
final sont enregistrés :16 corruptions rejetées en8.734s, replay final
rationnel PASS en22.449s. Les résultats initial et final sont identiques
hors durée et empreinte de l'exécutable modifié pour la redirection.
Toutes les empreintes des dépendances finales concordent. Le contrôle
final des42 domaines de support passe en0.161s. Aucun défaut mathématique
n'a été trouvé. Après communication de l'avis favorable, le parent a
explicitement autorisé le gel du sous-lot. `manifest.json` enregistre
les empreintes de tous les fichiers locaux, sauf lui-même et les caches.
Les sources ne seront plus modifiées après ce gel.

Les mises à jour du registre global, STATE.md et les notes de session
racine sont confiées au parent, conformément à la séparation des fichiers.
