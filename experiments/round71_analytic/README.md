# Sous-lot analytique71

Reconstruction normale complète de114−,A=1,k2/3, et contre-vérification
indépendante des trois séparateurs qui excluent ces branches. Le contrat
scientifique complet et les limites sont dans les deux preuves PL71.
Masses nulles et matrices singulières admises ; sept colonnes douces
tendues pour un même dual.

- elimination.md : θ=qζ,t=N/D avec D>0, dix masses variables, deux
  compatibilités, échelle et interface model.py.
- certificate_review.md : nécessité des signes sans division par une pente,
  couverture exacte, contre-revue des preuves et portée.
- model.json : coefficients exacts reconstruits, sans exclusion par eux seuls.
- signs_verification.json : trois boîtes,2340coefficients stricts, inverses
  exacts, deux anciens profils CP70 et trois mutations rejetées.
- box_probe.py : outil exploratoire créé mais jamais lancé ; aucune sortie,
  preuve ou conclusion d’échec ne lui est attribuée.

Rejeux depuis la racine, Python standard seulement :

    python3 -B -m experiments.round71_analytic.export_model --output /tmp/round71_model.json
    python3 -B -m experiments.round71_analytic.check_signs --output /tmp/round71_signs.json

Chaque module impose alarm540s. Les sorties sont déterministes, sans durée
variable. Les commandes --output permettent de préserver les sorties gelées.
Aucun réseau, Claude ou nouvel agent n’a été utilisé dans ce sous-lot.

Les sources historiques≤70 sont préservées. Aucun suivi global n’est
modifié ici. La clôture des cartes pures ligne n’est pas la couverture
générale H0∪H1 ; aucune nouvelle revendication de priorité historique.
