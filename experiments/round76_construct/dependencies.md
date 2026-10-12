# Dépendances et interfaces du constructeur76

Paquet gelé sur instruction explicite de la racine après revue finale favorable, corrections documentaires et vérification des empreintes. Les lots historiques≤75 sont gelés et consultés en lecture seule. Les trois sous-familles sont g188 (188±,189+), g190 (190±,191+,192±,193+) et g206 (206±,207+,208±,209+), soit quinze obligations signées ouvertes dans la frontière75 puis exclues sous le contrat. Le vérificateur impose cette liste complète, sans recompter les signes déjà exclus marginalement.

## Interfaces exactes

    python3 -B -m experiments.round76_construct.probe --index INDEX --sign SIGN --bound 10000
    python3 -B -m experiments.round76_construct.probe --index INDEX --sign SIGN --angle-map 'a=uv,b=v' --dual-audit experiments/round76_review/dual_target/exposure_verification.json
    python3 -B -m experiments.round76_construct.triangle_retry --index 190 --sign -1 --dual-audit experiments/round76_review/dual_target/exposure_verification.json
    python3 -B -m experiments.round76_construct.curate --group g188 --output experiments/round76_construct/certificate_g188.json
    python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_g188.json --output /tmp/mm76_g188_replay.json

Le second changement de variables autorisé est 'a=u,b=uv'. Il correspond uniquement aux cartes206..209 ; 'a=uv,b=v' correspond uniquement à190..193. identity sur-couvre le carré libre. Toute adaptation exige l’audit indépendant du dual, dont chemin et SHA sont conservés dans l’archive puis le certificat. Les polynômes Ga/Gb originaux sont substitués, jamais redérivés dans les nouvelles coordonnées.

probe accepte aussi --limit N pour un diagnostic partiel, non admis comme preuve. Son effet d’écriture est probe_INDEX_SIGN.json dans le répertoire76 ; triangle_retry écrit triangle_INDEX_SIGN.json, sans remplacer le pilote. Chaque tentative de séparation échouée, chaque paramètre et chaque multiplicateur initial est conservé. curate écrit seulement --output (ou certificate_GROUP.json par défaut), après avoir exigé une découverte complète et un témoin pour chaque cellule.

check exige les deux arguments --certificate et --output ; aucune sortie implicite. Il écrit seulement le chemin demandé après vérification complète. Les sorties temporaires sont ensuite copiées byte pour byte vers verification_g188.json, verification_g190.json et verification_g206.json, chemins canoniques demandés par la racine. Le seul effet secondaire des imports historiques est leur lecture ; python -B empêche les caches Python. Aucun sous-processus, réseau, solveur flottant, inverse énergétique ou bibliothèque hors standard n’est utilisé. Chaque appel installe une alarme540s ; un seul processus scientifique propre est lancé à la fois.

## Dépendances lues pour le rejeu

- experiments/round75/remaining_after.json : obligations exactes de chaque groupe.
- experiments/round75_construct/check.py : projected_rows et sources, reconstruits depuis le modèle scalaire72.
- experiments/round74_construct/check.py : reconstruction exacte des sommets/facettes/triangulation, expansion affine, conversion et inversion Bernstein, faces strictes et empreintes.
- experiments/round72/full_stationarity.py : reconstruction énergétique scalaire, distincte du modèle matriciel74 de découverte.
- experiments/round64_double/model.py : cell_sum utilisé par le modèle72.
- experiments/round62_pure_cube/universal_polynomial.py : représentation Poly rationnelle et variables indépendantes.
- experiments/round51/soft_orders.json et experiments/round64_review/inventory.json : catalogue des cellules et contextes.

Le module common.py propre76 contient aussi les contrats de groupe et les substitutions, puis réexporte des helpers de curate75 ; celui-ci importe transitivement les outils de découverte74/62/65. Le rejoueur appelle uniquement obligations et transform de common.py, et n’appelle aucun curateur, modèle matriciel ou écrivain historique. Cette dépendance transitive est conservée dans la provenance ; elle ne prétend à aucune indépendance supplémentaire. Les primitives de domaine et de conversion sont communes aux vérifications historiques.

## Dépendances de découverte et curatage

- experiments/round75_construct/curate.py : source_polynomials et réexportation des helpers rationnels, réutilisés explicitement en lecture seule.
- experiments/round74_construct/model.py : reconstruction matricielleMX72 et marges dures/douces.
- experiments/round74_construct/mass_probe.py : faces strictes et empreintes.
- experiments/round74_construct/separator_probe.py : séparation polygonale rationnelle à deux multiplicateurs bornés.
- experiments/round74_construct/curate.py : coefficients et simplification des multiplicateurs, gardée seulement si les faces restent strictes.
- experiments/round65_separator/domain.py et outils de profils/transformation62 : domaine exact, rang et conversion rationnelle.

Le script probe76 dérive du probe75 gelé, et triangle_retry76 adapte l’idée triangulaire75 aux deux ordres audités. Aucun fichier75 n’est réécrit. Les commandes complètes, durées et résultats sont dans session.md et les journaux.

## Dépendances analytiques et revue

proofs/mixed_full_stationarity_reconstruction.md fournit MX72 : positivitéB, contenu du support, reconstruction des masses et stationnarité complète, y compris masses nulles et matrices singulières. proofs/double_link_integer_obstruction.md fournit DL65 pour les unions196/197 ; tous les circuits restent présents pour le même dual. Les ordres physiques, coûts manquants et colonnes diagonales sont reconstruits indépendamment dans experiments/round76_review/dual_target/exposure_verification.json :44domaines,308colonnes,300strictes,8ajouts diagonaux. L’ordre contraire possède un coût manquant strictement négatif, jamais interprété comme un exemple physique.

Le relecteur reconstruit ses propres huit catégories, domaines, gradients et listes sans importer76construct. Les trois rejeux indépendants passent en8,278s,30,641s et82,377s. Les49 mutations finales sont rejetées en38,471s ; les campagnes provisoires sont conservées. Les compteurs globaux concordent :232 simplexes,1104510 positions,915195 coefficients positifs,366 faces exclues. Aucune formalisation compilée, priorité externe ni portée globaleH0/H1 n’est établie par ces sorties.

La preuve finale emploie un argument cellule par cellule. Histogrammes indépendamment confirmés :190−25Ga et2 masses directes ;190+2Ga ;191+2Ga et1 masse directe. Globalement39Ga et45Gb directs,34 masses directes,114 masses+gradients. Les premières descriptions générales ont été corrigées sans changer les codes, certificats, calculs, listes ou sorties. freeze_integrity.json vérifie leurs53 empreintes avant le manifeste final provenance.json ; les statuts candidats des JSON restent des photographies historiques.

Les audits renforcés du relecteur vérifient dans chaque couche rang des14 incidences=rang des7 tendues=6, donc invariance des slacks manquants aux prix libres. initial_final_dual_agreement.json compare exactement les80 lignes des audits initiaux et renforcés, avec coûts/domaines/unions identiques. La provenance76 conserve les références initiales, les fichiers de calcul JSON et le code de revue stable ; elle exclut les notes et manifestes de revue dont le seul statut documentaire peut changer lors du gel, évitant une dépendance à l’ordre des gels.
