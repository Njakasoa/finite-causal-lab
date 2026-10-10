# Commandes, durées et conservation

Basee7e0e24, dépôt propre au départ. Lecture préalable de README,STATE,
RESEARCH_QUESTION,SA,VF, puis des helpers exacts gelés des lots21,29,31.
Une seule classe nouvelle, aucun sous-agent, aucun fichier antérieur modifié.
Les scripts de calcul portent une alarme460s ; un calcul à la fois.

## Découverte conservée

```
python3 -B experiments/round32_interior/explore.py experiments/round32_interior/exploration.json > experiments/round32_interior/exploration.log 2> experiments/round32_interior/exploration.stderr
```

Durée totale9.4657149919949s. Deux régions de la MÊME classe, séquentiellement :
polytope complet et V,240itérations maximum par région. Les encadrements
rationnels finaux valent approximativement

    complet [2.5624997182881626,2.56250015458038],
    V       [2.562499985273131,2.5625000000000178].

Les écarts entre contrastes de l'ordre10^-6 ne sont pas des contre-exemples.
Le potentiel scalaire a été deviné, puis soumis aux équations exactes.

## Certificat et extension symbolique

```
python3 -B experiments/round32_interior/build.py experiments/round32_interior/certificate.json > experiments/round32_interior/build.log 2> experiments/round32_interior/build.stderr
python3 -B experiments/round32_interior/build.py experiments/round32_interior/certificate.json > experiments/round32_interior/build_family.log 2> experiments/round32_interior/build_family.stderr
python3 -B experiments/round32_interior/build.py experiments/round32_interior/certificate.json > experiments/round32_interior/build_explicit_dual.log 2> experiments/round32_interior/build_explicit_dual.stderr
python3 -B experiments/round32_interior/check.py experiments/round32_interior/certificate.json experiments/round32_interior/verification.json > experiments/round32_interior/check.log 2> experiments/round32_interior/check.stderr
```

Les trois générations sont les étapes du même témoin : initial, ajout de
la direction de masses explicite, puis dual fermé γ²(M−1)(M−2). Toutes
réussissent ; les sorties et stderr vides sont conservés. Aucune recherche
numérique ou autre classe n'a été ajoutée après la découverte initiale.
Le checker rejette20corruptions et confirme les statistiques de RESULTS.

## Gel et reproduction déterministe

```
python3 -B experiments/round32_interior/freeze.py
python3 -B experiments/round32_interior/reproduce.py
```

La reproduction vérifie les empreintes, régénère les sorties exactes dans
un dossier temporaire et compare leurs octets. Elle ne relance pas FW.
Elle conserve un seul processus de calcul enfant à la fois et borne
chaque commande à460s. Aucun résultat flottant n'est une prémisse.
