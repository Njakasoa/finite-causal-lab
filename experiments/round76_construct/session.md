# Session76 — cartes mixtes à t>1

Écriture exclusive experiments/round76_construct/. Tous les lots≤75 sont gelés et consultés en lecture seule. Aucun code global, registre, suivi général, réseau, appelClaude, installation, sous-agent supplémentaire ou gel sans instruction explicite. Un processus de calcul propre à la fois, alarme540s par appel, Pythonstandard/Fraction.

Lectures actualisées : AGENTS.md et sections actives README.md/STATE.md/RESEARCH_QUESTION.md après75, frontièreexperiments/round75/remaining_after.json et dépendances/outils75. La frontière a35obligations signées ; la famille188,189,190,191,192,193,206,207,208,209 en contient15encore ouvertes. Les signes négatifs189,191,193,207,209 sont déjà exclus marginalement et ne seront pas recomptés comme découvertes.

Le pilote local76 dérive explicitement deprobe75 et importe source_polynomials de75curate en lecture seule ; modèleMX74 et primitives rationnelles historiques réutilisés. Tout carré angulaire(0,1)² est d’abord sur-couvert. Aucun changement vers un triangle physique n’est effectué sans audit du dual. Recherches bornées de−N+cGa+dGb, avecc,d∈[−10000,10000]² ; un échec de coefficients ne constitue aucun contre-exemple physique. Masses nulles et matrices singulières restent admises.

Premiers pilotes :188−,190−,192−, chacun sous540s, séquentiellement. Chaque cellule et tentative est archivée dansprobe_INDEX_SIGN.json et son journal. Les certificats éventuels seront séparés par sous-familles, avec rejoueur--certificate/--output sans écriture des données.

Résultats des trois pilotes carrés :188− passe22/22 en25,823435s, avec13 masses doucescube001 directes et9 combinaisons line21+gradients ;190− échoue0/27 en86,306256s ;192− passe30/30 en36,997983s, avec8 témoinsGa directs et22 combinaisons de plusieurs masses avec les gradients. L’échec190− est uniquement celui de l’ansatz carré, entièrement archivé ; aucune réalisation physique n’en est déduite.

Audit indépendant du dual reçu du relecteur76 : experiments/round76_review/dual_target/exposure_verification.json, PASS44domaines/308colonnes manquantes,300coûts stricts et8colonnes diagonales ajoutées.188/189 : carré complet, aucune colonne additionnelle diagonale.190..193 :a<b physique, ordre opposé impossible ;206..209 :b<a physique, ordre opposé impossible. Sur a=b,190/191 ajoutentline10,192/193line11,206/207line01,208/209line20. Les huit colonnes de l’union196pour indice pair ou197pour indice impair sont tendues pour le même dual ; DL65 exclut ces unions sous le contrat conservé. Aucun transport avec masse supplémentaire n’est supprimé.

Après cet audit seulement, triangle_retry.py reprend190− par a=uv,b=v (u,v∈(0,1)), combine lesGa/Gboriginaux puis substitue et conserve chemin/SHAde l’audit. Résultat27/27 en31,707500s :25 témoinsGa directs et2 masses doucescube001 directes. Le choix des deux masses ne prouve pas ici Ga>0 sur leurs cellules. La diagonaleu=1 reste traitée séparément parDL65. Le pilote carré est intact.

Commandes déjà exécutées, chacune séquentielle avec alarme540s :

    python3 -B -m experiments.round76_construct.probe --index 188 --sign -1 > experiments/round76_construct/probe_188_-1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 190 --sign -1 > experiments/round76_construct/probe_190_-1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 192 --sign -1 > experiments/round76_construct/probe_192_-1.log 2>&1
    python3 -B -m experiments.round76_construct.triangle_retry --index 190 --sign -1 --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/triangle_190_-1.log 2>&1

Interface : curate --group g188/g190/g206 --output PATH ; check --certificate PATH --output PATH. Obligations tirées en lecture seule de la frontière75 : g188 trois signes188±,189+ ; g190 six signes190±,191+,192±,193+ ; g206 six signes206±,207+,208±,209+. Les certificats incluent physical_angle_order et union diagonale ; le rejoueur impose la liste exacte des obligations et les cartes autorisées pour chaque triangle.

Sous-lot g188 complet :188−22/22,188+2/2 en2,095960s,189+3/3 en3,626855s. Curatage8,080260s :27simplexes,107580positions,86075coefficients positifs,51faces exclues. Rejeu scalaire local PASS5,157724s, sortie /tmp/mm76_g188_replay.json ; copies byte pour byte replay_g188.json puis verification_g188.json, ce dernier chemin canonique demandé par la racine. Contre-revue indépendante favorable8,278s, mêmes compteurs et listes ; mutations encore en cours. Le certificat est stable pour audit, non gelé.

    python3 -B -m experiments.round76_construct.probe --index 188 --sign 1 > experiments/round76_construct/probe_188_1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 189 --sign 1 > experiments/round76_construct/probe_189_1.log 2>&1
    python3 -B -m experiments.round76_construct.curate --group g188 --output experiments/round76_construct/certificate_g188.json > experiments/round76_construct/curate_g188.log 2>&1
    python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_g188.json --output /tmp/mm76_g188_replay.json > experiments/round76_construct/check_g188.log 2>&1
    cp /tmp/mm76_g188_replay.json experiments/round76_construct/replay_g188.json
    cp /tmp/mm76_g188_replay.json experiments/round76_construct/verification_g188.json

Les autres signes ont désormais droit aux triangles après audit explicite, enregistré avec SHA. Le scriptprobe.py accepte --angle-map et --dual-audit ; son mode identity garde l’algorithme initial, avec métadonnées de carte angulaire additionnelles.190+ passe2/2 en3,778311s sura=uv,b=v, sourceGa directe. Cette adaptation ne remplace aucune archive de pilote antérieur.

    python3 -B -m experiments.round76_construct.probe --index 190 --sign 1 --angle-map 'a=uv,b=v' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_190_1.log 2>&1

Sous-lot g190 complet :190−27 cellules reprises,190+2,191+3 (5,274346s),192−30 carrées,192+5 (6,553648s),193+8 (11,933841s), soit75 simplexes. Les45 cellules autres que192− utilisent a=uv,b=v. Curatage41,588704s :317130 positions,237352 coefficients positifs,147 faces exclues. Rejeu scalaire PASS21,541206s, sortie /tmp/mm76_g190_replay.json copiée byte pour byte vers verification_g190.json. Contre-revue indépendante favorable30,641s, mêmes listes/inverses et tous les ordres/unions validés ; mutations provisoires41 rejets32,354s. Aucun défaut identifié, aucun gel.

    python3 -B -m experiments.round76_construct.probe --index 191 --sign 1 --angle-map 'a=uv,b=v' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_191_1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 192 --sign 1 --angle-map 'a=uv,b=v' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_192_1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 193 --sign 1 --angle-map 'a=uv,b=v' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_193_1.log 2>&1
    python3 -B -m experiments.round76_construct.curate --group g190 --output experiments/round76_construct/certificate_g190.json > experiments/round76_construct/curate_g190.log 2>&1
    python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_g190.json --output /tmp/mm76_g190_replay.json > experiments/round76_construct/check_g190.log 2>&1
    cp /tmp/mm76_g190_replay.json experiments/round76_construct/verification_g190.json

Renforcement du dual : dans chaque couche, rang des14 incidences=rang des7 colonnes tendues=6. Les slacks manquants sont invariants aux prix libres, donc l’ordre opposé est exclu même sans unicité des prix. Le relecteur conserve dual_target/ et dual_other/ initiaux ; les audits renforcés sont dans final_auxiliary/exposure_target et exposure_other. initial_final_dual_agreement.json vérifie exactement les80 lignes (44 cible +36 autres) : domaines, coefficients, coûts, témoins d’ordre et unions inchangés. Seuls rang/jauge et métadonnées sont ajoutés ou actualisés. Les références SHA initiales des certificats restent intactes.

Découverte g206 sur a=u,b=uv après cet audit :206−31/31 en44,968732s ;206+2/2 en3,989259s ;207+3/3 en4,911088s ;208−58/58 en98,507259s ;208+14/14 en18,884816s.209+ en cours. Les grands rationnels initiaux sont conservés et le curateur peut les simplifier seulement si tous les coefficients et faces strictes passent encore.

    python3 -B -m experiments.round76_construct.probe --index 206 --sign -1 --angle-map 'a=u,b=uv' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_206_-1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 206 --sign 1 --angle-map 'a=u,b=uv' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_206_1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 207 --sign 1 --angle-map 'a=u,b=uv' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_207_1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 208 --sign -1 --angle-map 'a=u,b=uv' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_208_-1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 208 --sign 1 --angle-map 'a=u,b=uv' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_208_1.log 2>&1
    python3 -B -m experiments.round76_construct.probe --index 209 --sign 1 --angle-map 'a=u,b=uv' --dual-audit experiments/round76_review/dual_target/exposure_verification.json > experiments/round76_construct/probe_209_1.log 2>&1

Sur demande de la racine, les trois sorties canoniques sont verification_g188.json / verification_g190.json / verification_g206.json. Le manifeste feuille sera provenance.json, généré par manifest.py en statut candidat par défaut et seulement gelé après nouvelle instruction explicite. summarize.py produira execution_summary.json à partir des archives : commandes exactes, paramètres, durées, échecs, cartes angulaires et compteurs.

Dernier pilote209+ :22/22 en35,919988s. g206 totalise130 cellules toutes sur a=u,b=uv ; curatage104,628035s,679800 positions,591768 coefficients positifs,168 faces exclues. Rejeu scalaire PASS78,255633s, sortie /tmp/mm76_g206_replay.json copiée byte pour byte vers verification_g206.json. Contre-revue indépendante favorable82,377s, mêmes listes, inverses, modèle et raccord.

    python3 -B -m experiments.round76_construct.curate --group g206 --output experiments/round76_construct/certificate_g206.json > experiments/round76_construct/curate_g206.log 2>&1
    python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_g206.json --output /tmp/mm76_g206_replay.json > experiments/round76_construct/check_g206.log 2>&1
    cp /tmp/mm76_g206_replay.json experiments/round76_construct/verification_g206.json
    python3 -B -m experiments.round76_construct.summarize --output experiments/round76_construct/execution_summary.json

Résumé exact :232 simplexes,1104510 positions,915195 coefficients positifs,366 faces exclues.22 appels scientifiques,680,530839s cumulées, maximum104,628035s, tous séquentiels sous540s. execution_summary.json conserve toutes les commandes, paramètres, cartes, durées, sources et échecs. La revue du texte analytique est favorable au contrat, contenu effectif, rang/jauge, huit colonnes du même dual, gradients originaux et bases ouvertes ; elle n’est pas un audit de nouveauté externe.

Correction documentaire finale : les premières descriptions de témoins dans les messages étaient trop abrégées et parfois incorrectes ; elles ont été corrigées auprès de la racine et du relecteur après lecture de toutes les listes. Les archives et calculs n’ont jamais changé.190− possède25Ga et2cube001 directs ;190+2Ga ;191+2Ga et1cube001 direct. La preuve ne revendique donc pas Ga>0 uniforme sur190−/191+. Au total, les certificats retiennent84 gradients directs (39Ga,45Gb),34 masses directes et114 masses+gradients. L’argument valide est uniforme cellule par cellule, avec un choix de source pouvant varier. Le relecteur confirme indépendamment ces histogrammes dans witness_histograms.json à partir de ses propres sorties.

Revue finale favorable :49 mutations combinées rejetées en38,471s, aucun défaut mathématique. La racine autorise explicitement le gel après les présentes corrections documentaires et contrôle des empreintes. Les53 fichiers de calcul/code/journaux ont été empreintés avant correction dans freeze_integrity.json ; leurs octets doivent rester identiques. Les statuts candidats des JSON et indicateurs de revue dans les sorties historiques sont conservés comme photographies de leur génération, sans réécriture de calcul.

    python3 -B -m experiments.round76_construct.manifest --output experiments/round76_construct/provenance.json --frozen-after-root-instruction

Le paquet est gelé sur cette instruction, après vérification des empreintes et production du manifeste final. Aucun autre calcul scientifique, modification historique, réseau, publication ou contact. Les écritures cessent après provenance.json.
