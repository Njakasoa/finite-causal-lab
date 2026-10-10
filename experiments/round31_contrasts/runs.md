# Commandes, échecs et reproduction

Toutes les commandes sont exécutées séquentiellement depuis la racine.
Les scripts de calcul ont une alarme460s. Une seule classe nouvelle,
m22,T3,r8,q29, a été optimisée. Les autres opérations extraient des archives
ou vérifient ce même certificat.

## Préparation en lecture seule

README,STATE,RESEARCH_QUESTION,PB,CM et anciennes archives CT29/CM30/BP25
ont été lus. Une recherche dans les notes et sélections archivées n'a
retrouvé aucun ancien contrôle m22r8q29. Les six contrôles extraits sont
conservés dans `archive_review.json`.

## Découverte unique

```
python3 -B experiments/round31_contrasts/explore.py experiments/round31_contrasts/exploration.json > experiments/round31_contrasts/exploration.log 2> experiments/round31_contrasts/exploration.stderr
```

220itérations,4.549311723s. Encadrement rationnel final, approximativement
[4.2215031063,4.2229892446]. Les écarts apparents x−u≈0.0000346 et
z−w≈0.000578 n'étaient pas certifiés et sont réfutés par la récupération.

## Échec conservé

```
python3 -B experiments/round31_contrasts/recover.py experiments/round31_contrasts/recovered.json > experiments/round31_contrasts/recovered.log 2> experiments/round31_contrasts/recovered.stderr
python3 -B experiments/round31_contrasts/recover.py experiments/round31_contrasts/failed_walls.json > experiments/round31_contrasts/failed_walls.log 2> experiments/round31_contrasts/failed_walls.stderr
```

La première sortie garde le rejet initial. La seconde conserve le diagnostic
exact du même essai y0,x=u : E_candidat=2622782284/598643275, maximum LP
359549618619939572/71674754140545125, donc le test global échoue. Ces valeurs
ne sont PAS des valeurs optimales d'énergie. La récupération n'utilise
pas une nouvelle instance.

## Récupération et contrôle exact

```
python3 -B experiments/round31_contrasts/recover.py experiments/round31_contrasts/recovered_equal.json --equal-high > experiments/round31_contrasts/recovered_equal.log 2> experiments/round31_contrasts/recovered_equal.stderr
python3 -B experiments/round31_contrasts/build.py experiments/round31_contrasts/certificate.json
python3 -B experiments/round31_contrasts/check.py experiments/round31_contrasts/certificate.json experiments/round31_contrasts/verification.json
python3 -B experiments/round31_contrasts/archive_review.py experiments/round31_contrasts/archive_review.json
```

L'hyperplan supplémentaire z=w donne un vrai certificat global, vérifié
sur TOUTES les28orbites. Le checker indépendant calcule aussi les résidus
par couche, les rangs12/15 et les16corruptions rejetées.

## Gel reproductible

```
python3 -B experiments/round31_contrasts/freeze.py
python3 -B experiments/round31_contrasts/reproduce.py
```

Le manifeste inclut les fichiers réservés, la preuve, les dépendances Python
transitives du générateur et les archives gelées effectivement utilisées.
La reproduction ne réexécute pas FW : elle régénère le certificat rationnel,
le contrôle indépendant et l'extraction des archives dans /tmp, un processus
enfant à la fois, puis compare les sorties octet par octet.
