# Commandes et mesures33

Les expériences sont bornées à470secondes par commande Python ; la
reproduction complète du lot a une alarme590secondes. Bibliothèque standard,
aucune nouvelle classe recherchée après la découverte CI bornée et l'unique
contre-exemple COX ciblé. Les contrôles de circuits ne parcourent aucune
classe arithmétique.

- `python3 -B experiments/round33/discover_intervals.py` : exploration de
  formules T3..8,m3..24,r1..m−1,q1..49 ; sorties discovery.txt, découverte
  seulement, durée observée inférieure à1seconde.
- `python3 -B experiments/round33/build_intervals.py` puis
  `python3 -B experiments/round33/check_intervals.py` : vingt cas,13mutations.
- `python3 -B experiments/round33/check_outer_factors.py` :40coefficients,
  deux facteurs incorrects rejetés.
- Régénération CI dans un répertoire temporaire puis contrôle CI/OV : PASS,
  octets identiques,0,137515508secondes mesurées par monotonic ;15mutations.
- `python3 -B experiments/round33/build_full_circuits.py` : sortie
  full_circuit_discovery.json,115circuits/couche,230total ; terminé code0.
  Pas de durée reconstruite a posteriori.
- Revue Claude : un appel de827,288017504secondes, délai1800secondes,
  processus2476 terminé code0 ; commande, entrées, sortie brute et
  évaluation dans round33_claude. Aucun redémarrage ni transmission élargie.

Les échecs analytiques sont conservés : l'ordre faible global est faux
(COX) ; le comptage103 de Claude est corrigé à115 ; l'affirmation que
«toutes les autres conditions sont linéaires» est écartée. Les conditions
inactives restent quadratiques. Aucune conclusion d'impossibilité ne suit
d'une recherche bornée.


## Contrôles finaux du lot

Reproduction33 PASS en6,786240228secondes :63empreintes, vingt contrôles CI,
40identités OV,230circuits complets ; certificats aux octets identiques.
Le checker de circuits examine19814supports et conserve les24tétraèdres
de parité précédemment omis. Cinquante et une mutations rejetées au total :
13CI,2OV,20COX,16circuits. L'échec initial du harnais de mutations Sol
(remplacement d'une famille par sa valeur existante) est archivé et corrigé ;
il ne s'agissait pas d'un contre-exemple mathématique. Aucun ancien lot
gelé modifié, hormis l'empreinte explicitement maintenue du lanceur global
dans entropy_provenance.json.
