# SG77 / IC76 — raccord des supports indépendants sans hypothèse PD ajoutée

Le théorème analytique et toutes ses hypothèses figurent dans
`classification.md`, sections1–5. Cette note fixe la portée du raccord.
Les huit populations sont entières positives, le profil est canonique
A2/S1 avec s=±1, les deux couches ont c,h>0 et leurs marges séparées IG.
Une classe CP est fixée avant la limite. Un transport effectif est requis ;
l'inventaire158/154 ne garantit aucune faisabilité pour un profil donné.

Fixer un support doux indépendant, ses masses non négatives compatibles,
un motif dur authentique SP51 et l'intervalle fermé I de ses masses.
Les masses douces sont rationnelles ; le rang5 conserve sa condition de
compatibilité et son paramètre dual. Ce prix ζ appartient au support
DÉCLARÉ ENTIÈREMENT EXPOSÉ par le même dual, jamais au seul sous-support de
masses positives ; aucune égalité déclarée n'est retirée si une masse est
nulle. La PD SG77 ne demande, elle, aucune exposition. SG77 impose
Mhat(θ)>0 pour TOUT θ∈I,
y compris les extrémités et I singleton. Les masses nulles et contraintes
forçant une masse à0 sont gardées. L'hypothèse supplémentaire de connexion
ou d'utilisabilité simultanée des sept colonnes, requise conditionnellement
dans IC76, est donc levée pour ces transports effectifs.

Trois cas restent distincts :

- I vide : aucun transport pour ces données, sans conclusion sur d'autres
  profils ni sur l'étiquette abstraite.
- I singleton ou stationnarité à une extrémité : θ est rationnel et le
  potentiel complètement stationnaire est rationnel par inversion PD.
  Aucun argument d'Euler intérieur n'ajoute la quadrique au bord. Si toutes
  les six colonnes du circuit sont tendues pour le même dual, leur égalité
  de circuit impose la quadrique, même au bord ; sinon on conserve seulement
  les coûts réduits réellement justifiés.
- I non dégénéré, candidat intérieur : les six masses dont dH≠0 sont
  strictement positives ; la complémentarité et le circuit donnent v'Dv=0.
  Le rang4 impose un numérateur critique de degré≤6 ; la convexité stricte
  dans x>0 donne au plus une racine. Les duals et la branche doivent encore
  passer les inégalités complètes IC76.

Quand un candidat intérieur satisfait toutes les conditions, θ, v, les
masses dures, les potentiels physiques et des prix duaux peuvent se choisir
dans Q(θ), de degré≤6. Le prix libre rang5 appartient au même corps par un
point de son intervalle de formes linéaires ; les masses douces sont dansQ.
Aux faces rationnelles le témoin est rationnel. Cela ne prouve ni que tout
θ est rationnel, ni qu'un support indépendant admet un candidat, ni une
optimalité globale sur toutes les strates. LO76 reste rejeté par x−z<0.
Les bornes globale32 et degré maximal certifié6 restent inchangées.

Le bridge exact lit seulement `experiments/round51/soft_orders.json` et
`experiments/round76_independent/cp_search.json`, sans importer leurs modèles
Python. Il reconstruit les153pinceaux archivés/113étiquettes et leurs masses,
vérifie les deux congruences CP pour la classe et la graine, puis les306
matrices de bord. Chaque graphe total est connecté, chaque matrice brute8
est de rang7, et chaque matrice physique5 passe cinq mineurs de Sylvester.
Toutes les masses nulles sont restituées. Les1071évaluations exactes du
numérateur critique concordent avec les archives. Les potentiels rationnels
de bord sont enregistrés sans revendication de branche ou de dual valide.
Ce lot est un raccord fini au calcul historique, distinct de la preuve
universelle SG77 et de toute exclusion des154supports.

Reproduction, stdlib/Fraction et plafond540s :

    python3 -B -m experiments.round77_singular.check_reduction_bridge --output FILE_OR_DIRECTORY

Sortie canonique `reduction_bridge_verification.json` ; seules les durées
peuvent être neutralisées pour comparer un rejeu. Toutes les écritures sont
redirigées par --output ; SHA code et SHA des deux sources sont inclus.
