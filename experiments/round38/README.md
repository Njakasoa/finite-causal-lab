# Tour38 — contre-exemples centraux exacts

Résultat validé : proofs/strict_central_order_counterexample.md, FCL-191.
Les deux fichiers *central_counterexample.json sont reconstruits par
build_central_counterexample.py et vérifiés sans import du constructeur
par check_central_counterexample.py. Deux points-selles globaux CP/PB,
56 inégalités de transport, potentiels uniques et32 mutations rejetées.
Aucun optimum irrationnel ; le critère CM du type dominant reste compatible.

Commande locale de reprise finale :

    python3 -B experiments/round38/reproduce.py

La reprise ne contacte aucun service et ne relance aucun scan. Les fichiers
common*, discovery*, recovery*, family* et les anciennes versions *.txt
conservent les paramètres, résultats et erreurs de découverte. Ils ne servent
pas de prémisses universelles. central_common_model.py est une relaxation
agrégée invalidée pour le problème complet ; voir notes.md.

Un seul ClaudeOpus5.5High, délai1800s, et un agent Sol6.1Max. Les calculs
locaux restent bornés à moins de600s par processus, au plus quatre simultanés.
Pas de publication, push ni formalisation compilée. Nouveauté historique et
percée majeure externe non établies ; objectif majeur toujours actif.
