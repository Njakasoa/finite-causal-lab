# Environnement et limites d'exécution

Audit du 10 octobre 2026, début à 12:01:28 UTC+3. Date client et hôte concordantes.
Projet : `/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab`.
Le dossier était vide. Son parent était un dépôt Git contenant de nombreux
changements étrangers ; aucun n'a été modifié, ajouté à l'index ou commité.
Un dépôt indépendant a été initialisé ici sur `codex/first-milestone`.

- Python 3.12.3, Git et ripgrep disponibles.
- Linux WSL2, 16 processeurs logiques annoncés, environ 43 Go mémoire totale,
  31 Go libres à l'audit. Usage retenu : un processus de calcul par commande,
  expériences et validations séquentielles, plafonnées à dix minutes.
- Lean, lake et uv absents du PATH vérifié ; aucune formalisation prétendue.
- Aucun paquet installé, aucun environnement global modifié. Le labo n'utilise
  que la bibliothèque standard. `pypdf` déjà disponible a servi uniquement à
  lire les articles pendant l'audit ; il n'est pas requis pour reproduire.
- Navigation publique, téléchargements publics bornés, sous-agents et outils
  de fichiers effectivement disponibles. Aucun accès à un dépôt privé ajouté,
  aucun service payant, aucun push, aucun message externe.
- Trois sous-agents internes : antériorité, noyau exact, contre-exemples/preuves.
  Puis relectures croisées sur les preuves et les certificats. Ce sont des
  contrôles distincts dans la même session, pas une expertise externe.

Le lancement du terminal isolé a échoué pour plusieurs commandes avec
`Failed to create unified exec process: No such file or directory`. L'exécution
hôte autorisée des commandes explicites, avec `/bin/bash` et `login=false`, a
fonctionné. Les actions sont restées limitées au périmètre demandé. Le premier
essai Node n'a pas pu lire le chemin Linux ; il n'a produit aucun fichier.
`pdftotext` était indisponible ; la lecture des PDF a utilisé `pypdf` existant.
Ces échecs n'ont été présentés comme aucune lecture ou validation réussie.

Les consignes locales et la continuité principale ont été lues. Les informations
personnelles et les détails des projets étrangers ne sont pas recopiés dans
ce dépôt scientifique. Aucun bootstrap ou fichier de continuité étranger
n'a été modifié.
