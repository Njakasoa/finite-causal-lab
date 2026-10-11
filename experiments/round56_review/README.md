# Revue56 — CR55 et circuit strictement exposé EF56

Base `6258af201f00124ce2ad4c756fbb76cedb98fd76`. Travaux du relecteur
limités à ce dossier. Aucun fichier historique modifié.

Le sens du dual invalide l'exclusion proposée : CS utilise un MINORANT
linéaire du coût carré. Un témoin rationnel non nul serre les sept colonnes
CR55 et31orbites sur34, même dans l'espace utile du profil CP positif.
L'argument des cinq milieux fonctionne seulement pour un MAJORANT.

Une obstruction plus précise reste vraie : un minorant ne peut avoir
EXACTEMENT ces sept orbites serrées. Leur paire c0,c1 force une huitième
orbite serrée et l'égalité des deux potentiels bas du groupeB.
La compression du moment au sous-espace ainsi contraint a rang3.
Cela n'exclut pas un couplage optimal dont les sept masses seules seraient
positives ; aucune stationnarité énergétique n'est prouvée ici.

Voir [la revue analytique](review.md). Vérification exacte autonome :

    python3 -B experiments/round56_review/check.py --output /tmp/round56-review.json

Le contrôleur reconstruit34orbites sans balayage, vérifie les identités
de milieux, les rangs et les certificats rationnels. Sans `--output`, il
écrit `verification.json` dans ce dossier. Aucun solveur flottant ni
formalisme compilé n'est utilisé. La provenance est consignée séparément.

Un NOUVEAU circuit, différent de CR55, franchit les trois conditions
géométriques : variation de rang5, sept masses CP positives, et exactement
sept orbites serrées sous un minorant quadratique. Sa revue indépendante
est [strict_review.md](strict_review.md). Contrôle autonome dans Q(t) :

    python3 -B experiments/round56_review/strict_check.py --output /tmp/round56-strict-review.json

Les27slacks extérieurs ont une borne rationnelle strictement positive.
La projection physique dans W conserve tous les slacks. Ce certificat
de transport ne démontre pas la stationnarité ni l'optimalité globale IG.
