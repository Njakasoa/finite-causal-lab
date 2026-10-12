# Session PB75 — analyse locale sans contact

Base reçue : HEAD64ac3fb. Périmètre d'écriture : experiments/round75_pb/*.
Un calcul propre à la fois, Python standard/Fraction, plafond540s par calcul.
Aucun sous-agent, envoi Claude, push, publication ou contact externe.

Documents lus : AGENTS.md ; README.md, STATE.md et RESEARCH_QUESTION.md
(instructions, jalons en tête et interface) ; preuves locales PB28, CO31,
MX72 ; notes et checker de jauge74 ; prompt74 préparé sans envoi ;
catalogue remaining_cards et remaining_after ; reconstructions72 distinctes.

Hypothèses critiques signalées à la racine : charges fixes par catégorie,
permutation des modes à fL/fH inchangés, deux couches et toutes leurs marges,
dual inférieur du carré PHYSIQUE, stationnarité complète du même transport,
quatorze masses non négatives, contenu du support justifié séparément,
a,b indépendants et raccord DL65 préservé.

Piste retenue : identité de permutation avec résidu stationnaire explicite.
Elle montre la redondance de PB au point-selle complet et une borne
strictement positive pour 0<b<1 avec huit populations positives. Aucun
nouveau contexte exclu. La réduction polynomiale est vérifiée sans présumer
Ga=Gb=0 et garde les quatorze numérateurs de masses.

Accès terminal : le shell par défaut a échoué CreateProcess No such file
or directory, sans lecture ni écriture. Les lectures locales fonctionnent
avec workdir absolu, shell=/bin/bash, login=false et require_escalated avec
justification locale explicite. Aucun rejet automatique de politique.

Échec initial du code : Fraction traitée comme Poly dans le noyau constant
RREF. Source initiale et motif conservés. Réparation limitée au type du
noyau ; aucune formule mathématique corrigée pour faire passer un test.

Commandes effectivement lancées :

- python3 -B -m experiments.round75_pb.check_swap_decomposition --index 48 --output experiments/round75_pb/pilot48.json
  Premier lancement : échec de type avant identité PB. Rejeu corrigé : PASS,
  2contextes signés, 15.78367458601133s.
- python3 -B -m experiments.round75_pb.check_swap_decomposition --output experiments/round75_pb/pb_swap_verification.json
  PASS_EXACT_PB_SWAP_DECOMPOSITION_NO_NEW_EXCLUSION :47contextes signés,
  28labels,450.29784511899925s ; aucune expiration540s.
- python3 -B -m experiments.round75_pb.check_primary_subgradient --output experiments/round75_pb/primary_subgradient_verification.json
  PASS_DIRECT_PRIMARY_PB_SUBGRADIENT :47contextes,1316représentations
  orbitales,8.718863036978291s.
- python3 -B -m experiments.round75_pb.check_swap_slice --start 0 --stop 1 --output experiments/round75_pb/interface_pilot
  PASS_EXACT_PB_SWAP_SELECTED_PART_NO_NEW_EXCLUSION :1contexte,
  7.886191115976544s ; sortie dossier effectivement redirigée.

Rédaction : pb_swap_decomposition.md. Checker : check_swap_decomposition.py.
Ne pas figer ce sous-lot avant instruction explicite de la racine.

Contrelecture racine favorable à (5),(11),(12),(13), chargesfixes et
représentant8μ explicite, avant mise àjour du statut. Deux interfaces
finales : check_swap_slice --start0 --stop24 et --start24 --stop47 ;
le même check_context est importé, sans mutation du calcul47validé.
Chaque tranche compare ses records au segment canonique, avec empreinte du
code principal. La racine rejouera réellement les24+23cas dans son
validateurglobal ; aucune répétition des450s n'a été lancée ici.

Résultat retenu PB75 : nécessité et signe de PB dérivés de PB.3/CO31 dans
la jauge physique ; résidu complet explicite ; version coercive strictement
positive sous huit populations positives et b<1. PB est auxiliaire et
redondante au point-selle complet ; aucune nouvelle exclusion. La voie158
est seulement décrite, sans calcul ni rationalité déduite du rang doux.
Tous les calculs propres de ce sous-lot sont terminés. Attente de la
validation globale et de l'instruction explicite de gel75.

Gel PB75 explicitement autorisé par la racine après contrelecture favorable,
contrôle47PASS et compagnonprimaire1316PASS. Cette dernière mise àjour
porte uniquement sur la présente session et le statut/empreinte de session
du manifeste. Code, preuve et certificats vérifiés ne sont pas modifiés.
Les deux replays globaux0:24 et24:47 restent à effectuer par la racine ;
ce gel de revue n'en présume pas les résultats. Aucune écriture propre
supplémentaire après l'annonce de l'empreinte finale du manifeste.
