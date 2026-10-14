# finite-causal-lab — règles du labo

Lire README.md, STATE.md et RESEARCH_QUESTION.md avant de poursuivre.
Langue des comptes rendus : français. Code et identifiants : anglais.

- Préserver les travaux préexistants et rester dans ce dépôt local.
- Dépôt distant public autorisé le 14 octobre 2026 : https://github.com/Njakasoa/finite-causal-lab (branche `main`). Pas de nouveau push, changement de visibilité, publication, soumission, contact, paiement ou licence nouvelle sans autorisation.
- Python standard, probabilités rationnelles exactes pour certificats. Au plus 4 processus de calcul ; chaque expérience <= 10 minutes.
- Définir interface, ordre action/observation, préparations, quantificateurs et toutes les mémoires.
- Distinguer preuve analytique, découverte numérique, vérification exacte et formalisation compilée.
- Toute nouveauté reste non établie sans audit précis des textes primaires proches.
- Sources inaccessibles : non vérifiées, aucun contenu supposé.
- Recherche bornée != impossibilité générale ; grille != tous noyaux ; solveur flottant != preuve.
- Conserver contre-exemples, échecs, paramètres, commandes et empreintes.
- Sous-agents autorisés pour antériorité, construction, contre-exemples et revue avec fichiers distincts.
- Actualiser registre des affirmations, STATE.md et notes de session à chaque jalon.
- À partir du 12 octobre 2026, formaliser en Lean les nouvelles avancées de recherche en parallèle et vérifier leur compilation avant chaque commit de recherche. Achever d'abord PB global et le raccord asymptotique D6; une preuve analytique ou un contrôle exact ne remplace pas une formalisation compilée. Garder explicitement ouvertes les obligations non encore formalisées.
- Délégation demandée le 13 octobre 2026 : Claude Opus 5.5, effort High, via WSL pour les difficultés majeures ; Sol Max pour les tâches intermédiaires ; Luna Max pour les vérifications. Les consultations Claude transmettent seulement le problème nécessaire, avec outils désactivés, paramètres/résultats archivés localement et validation Lean indépendante. Aucun sous-agent ne modifie le goal partagé.
- Exception explicitement demandée le 13 octobre 2026 : les consultations Claude peuvent durer 45 minutes (timeout 2700 secondes). La borne générale de dix minutes reste applicable aux autres expériences. Conserver chaque essai expiré ; ne jamais relancer un processus encore vivant.
- Consultation Claude FCL-071/072 autorisée le 13 octobre 2026 : plafond de sortie augmenté à128000tokens, effortHigh et timeout2700secondes ; archiver séparément chaque appel et valider indépendamment dans Lean toute avancée retenue.

- Choix confirmé le 13 octobre 2026 : conserver Claude Code CLI via WSL et 45 minutes strictes. Opus 5.5 High est déjà au plafond modèle de 128000 tokens par tour ; ne pas annoncer un plafond CLI supérieur. Pour les futurs appels, utiliser `experiments/claude_cli_policy_20261013/run.py` et sa politique : `--max-turns 1`, timeout 2700 s, un problème ciblé, pas de continuation ou relance automatique. Archiver toute troncature et l’usage réel. L’option API Batch à 300000 tokens est vérifiée mais non retenue ; ne pas changer de transport ni baisser l’effort sans nouvelle instruction.
