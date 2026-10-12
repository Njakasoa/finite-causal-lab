# Session75 — constructeur de cartes mixtes

Propriété exclusive : experiments/round75_construct/. Aucun fichier historique ni suivi global modifié. Aucun agent enfant, appel externe, installation, push ou publication. Un calcul à la fois pour cette feuille, alarme540s par expérience.

Lectures : AGENTS.md, sections actives README.md/STATE.md/RESEARCH_QUESTION.md et interface/quantificateurs (RQ750–960), preuveMM74, preuveMX72, modèles et vérificateurs74, catalogueSC51/inventaire64, domaine65, représentationsPoly et Bernstein62. Commandes shell ordinaires : échec avant exécution («No such file or directory»), corrigé avec shell/bin/bash,login=false,workdir explicite et require_escalated.

Priorité : cartes216/217 (t=ab,y/X=1), puis126..129. Le diagnostic exact initial lit les domaines complets issus des deux intervalles de masses et populations positives ; 216−:22simplexes,216+:4,217−:4,217+:34,126−:36,126+:2,127−:2,127+:8,128−:74,128+:14,129−:1,129+:27. Ce décompte n’est pas une preuve énergétique.

Le pilote probe.py réutilise les primitives74 pour chercher, sur chaque simplexe, une masse négative à la stationnarité P=−N+cGa+dGb>0, ou une borne d’échelle violée. Les angles restent indépendants. Ses coefficients négatifs et échecs de multipliers ne sont pas des contre-exemples physiques. Un succès reste candidat jusqu’au rejeu et à la contre-revue.

## Jalon candidat216/217

Commandes exactes, racine du dépôt :

    python3 -B -m experiments.round75_construct.probe --index 216 --sign 1 > experiments/round75_construct/probe_216_1.log 2>&1
    python3 -B -m experiments.round75_construct.probe --index 217 --sign -1 > experiments/round75_construct/probe_217_-1.log 2>&1
    python3 -B -m experiments.round75_construct.probe --index 216 --sign -1 > experiments/round75_construct/probe_216_-1.log 2>&1
    python3 -B -m experiments.round75_construct.probe --index 217 --sign 1 > experiments/round75_construct/probe_217_1.log 2>&1
    python3 -B -m experiments.round75_construct.curate > experiments/round75_construct/curate_216_217.log 2>&1
    python3 -B -m experiments.round75_construct.check --output experiments/round75_construct/verification_216_217.json > experiments/round75_construct/check_216_217.log 2>&1

Tous les64simplexes passent directement avec l’un des trois témoins−Nhard_cube010,−Nhard_cube001,−Nhard_line21. Tous les multiplicateurs sont nuls. Les durées exactes sont conservées dans les JSON ; curate6.158s, rejeu9.730s. Certificat explicite190080positions,166320coefficients strictement positifs,134faces nulles exclues. Le vérificateur utilise modèle scalaire72 distinct du modèle matriciel74 et compare toutes les listes rationnelles, puis inverseBernstein. Le certificat216/217 est transmis à reviewer75 et reste stable pendant sa revue. Aucun gel.

Reproduction sans écrire les données :

    python3 -B -m experiments.round75_construct.check --certificate experiments/round75_construct/certificate_216_217.json --output /tmp/mm75_216_217_replay.json

Le parent a reçu le nom exact de la sortie réellement produite verification_216_217.json ; la commande/tmp est l’interface de rejeu proposée. Le reviewer75 annonce indépendamment PASS14.248s sur tous les coefficients/modèles, ses duals et mutations restant en cours.

## Famille126..129 en exploration

Un batch Python séquentiel (alarme540s) appelle probe.run(index,sign,Fraction(10000),None) pour(126,+1),(127,−1),(127,+1),(126,−1), sortie probe_126_127_batch.log et quatre JSON distincts. Résultats :126+2/2cellules,127+8/8 ;126−35/36 (échec cellule23),127−0/2 (échecs cellules0,1). Ces échecs du carré angulaire sur-couvrant ne sont pas des exemples physiques. Aucune archive initiale n’est remplacée. Un second batch128/129 suit séparément. triangle_retry.py prépare une substitution a=u,b=uv sur le domaine physique b≤a ; sa diagonale éventuelle doit rester exclue séparément parMX72/DL65 avant le retrait d’une masse additionnelle.

## Jalon candidat126..129 complet

Le batch128/129, toujours séquentiel et sous540s au total, a testé(129,−1),(128,+1),(129,+1),(128,−1). Tous les116simplexes passent ;128−termine en133.114s. Les trois cellules carrées échouées sont ensuite fermées partriangle_retry pour126−en3.256s et127−en4.126s. Les archives probe_*.json restent intactes et les retries se trouvent dans triangle_*.json/triangle_retry.log.

Commandes terminales du paquet distinct :

    python3 -B -m experiments.round75_construct.family_curate > experiments/round75_construct/curate_126_129.log 2>&1
    python3 -B -m experiments.round75_construct.family_check --output /tmp/mm75_126_129_replay.json > experiments/round75_construct/check_126_129.log 2>&1
    cp /tmp/mm75_126_129_replay.json experiments/round75_construct/verification_126_129.json

Curatage105.259s ; rejeu62.856s. PASS164cellules,869880positions,768703coefficients strictement positifs,237faces nulles exclues. Les listes rationnelles sont explicites danscertificate_126_129.json, formatJSONcompact pour réduire le volume(29Mo). La copie de sortie temporaire est octet-identique à celle produite. Aucune écriture des données de certificat par le vérificateur.

SHA256 certificat216/217 : cab24e0787c314c1dc567d7ef35cc32090520022fefb049c5d304216ae8a6ee8.
SHA256 certificat126..129 : 2d66f61a17da398bf34c31d10cbb52bea86ecaa7edfa769dd8748b89124b91a4.

Le parent demande de stabiliser ce jalon et d’attendre la revue indépendante avant gel. Aucune expérience188..209 n’a été lancée. Le processus du dernier rejeu est terminal ; aucun calcul scientifique75construct encore actif. Les deux certificats et scripts de rejeu restent stables pendant la revue, les documents de statut restent candidats.

## Revue finale favorable et gel explicite

La racine transmet la revue indépendante finale favorable aux six étiquettes :216/217 en13.557s,126..129 en59.744s. L’audit reconstruit28domaines et196coûts réduits, dont192stricts et4diagonaux nuls raccordés explicitement àDL65 par les unions116/117. Les36corruptions ciblées sont rejetées. Les deux familles totalisent228simplexes,1059960positions,935023coefficients strictement positifs et371faces nulles exclues. Aucun défaut mathématique identifié, aucune formalisation compilée, priorité historique ou percée majeure externe revendiquée.

Instruction explicite reçue : mettre à jour uniquement les statuts documentaires dans les preuves,README,dependencies,session, puis régénérerprovenance et geler ; aucun code,certificat ou calcul à modifier. Les présentes modifications respectent exactement cette portée. Les états candidats et revues en cours des anciennes sections et des JSON restent des photographies historiques ; ils ne sont pas réécrits. Aucun rejeu scientifique supplémentaire n’est lancé.

Le contrôle terminal compare toutes les empreintes non documentaires au snapshot précédent, confirme les deux certificats et sorties exactes inchangés, puis régénèreprovenance.json avec les dépendances historiques et les sorties finales de la contre-revue. Ce fichier s’exclut lui-même ; son SHA256 est communiqué à la racine. Après ce gel, aucun fichier du sous-lot ne sera modifié sans nouvelle instruction explicite. Aucun calcul75construct encore actif.
