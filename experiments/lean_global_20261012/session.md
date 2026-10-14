# Rattrapage Lean intégral — session du 12 octobre 2026

## Reprise ciblée du 13 octobre 2026 — courbure et majorant q⁻³

La demande de courbure globale, bord compris, et de majorant en q⁻³ est couverte par les preuves D6 du jalon 009, conservées dans 025. Les trois modules concernés ont été recompilés localement sans avertissement, avec audit des 57 déclarations ; les 399 entrées gelées, 261 artefacts certifiés et 4976 fichiers historiques sont vérifiés inchangés. Trois sous-agents ont effectué des revues internes en lecture seule. Cette reprise ne crée aucun théorème ni nouveau jalon ; le registre reste inchangé. La [note détaillée](curvature_upper_validation025_recheck_001/scope_and_session.md) et le [rapport ciblé](curvature_upper_validation025_recheck_001/verification.json) fixent les hypothèses, constantes, commandes et limites de portée. Tout local ; aucun commit ni publication. L’objectif intégral reste inachevé, notamment PB général et la formalisation historique exhaustive. Les paragraphes suivants sont les notes datées des jalons antérieurs.

## Demande et portée conservée

Finir PB global et le raccord asymptotique D6, formaliser intégralement
l'avancement avant de reprendre les recherches, et formaliser en parallèle
avant chaque commit de recherche. Tout reste local. Cette règle est
enregistrée dans AGENTS.md. Le plan complet et les critères de fin sont
dans formal/degree_six/FORMALIZATION_PLAN.md. Le présent jalon ne remplace
pas cet objectif par une cible plus petite.

Base `bc21ff3`, arbre initial propre. Aucun sous-agent, réseau, téléchargement,
appel externe, push, publication, paiement ou nouvelle licence. Dépendances
Lean4.34.1/Mathlib figées, identiques au jalon précédent. Les sources Lean
historiques ne sont pas modifiées ; sept modules sont ajoutés, dont l'audit.

## Progrès formel

- PopulationAggregation : partitions finies quelconques, catégories absentes,
  agrégation exacte, support, marges de chaque couche, dual et minoration
  d'énergie dans EReal.
- PopulationLift : levage uniforme explicite, moyennes sur fibres ; une
  marge nulle et la non-négativité imposent que toute cellule incidente
  soit nulle. Le levage est admissible et s'agrège exactement au témoin
  d'origine, sans hypothèse de population strictement positive partout.
- PopulationEnergy : moments produits et carrés, identité et non-négativité
  de la variance. Toutes les identités sont vérifiées par le noyau.
- PopulationEquivalence : l'objectif du levage est l'objectif agrégé évalué
  aux moyennes, moins deux fois la dispersion. Égalité des énergies EReal,
  y compris infinies, et équivalence constructive des certificats avec
  quantification sur tous les potentiels étiquetés.
- PopulationReplication : comptes des clones, homothétie réversible pour
  tout facteur positif et équivalence des certificats à seuils R/sR pour
  tout nombre entier strictement positif de copies. Pas d'existence de
  minimiseur ni de finitude générale des concurrents supposée.
- PopulationD6 : identité avec l'objectif Laplacien physique, comptes
  canoniques exacts, certificat de populations du candidat et borne
  inférieure contre tous les couplages de catégories au profil canonique.
- PopulationAudit : hypothèses imprimées et axiomes des47nouveaux théorèmes.

La normalisation `u₀+u₁=1` est explicite dans les théorèmes d'énergie et
de réplication. La faisabilité fixe séparément les marges des deux couches.
Le support de catégories peut être quelconque dans ces composants. Aucun
rang, inverse ou support connexe n'est exigé. Les catégories absentes ont
des contributions nulles ; aucune division par zéro n'est utilisée comme
une simplification valide de fractions non nulles.

La réplication porte actuellement sur toutes les bornes finies et leurs
témoins effectifs. Elle ne doit pas être citée comme une identité déjà
formalisée entre deux infima EReal absents de cette interface. Le lien
général entre dual physique centré et dual non restreint reste ouvert ;
le raccord canonique utilise les équations stationnaires déjà compilées.

## Traçabilité et vérification

`compile.py` conserve chaque tentative avec source, commande, code de sortie,
durée, journal et empreintes. Un processus Lean à la fois, deux threads,
plafond540s par commande. Les erreurs de développement sont conservées :
portée des sommes, changements d'ordre, réduction des vecteurs Fin,
facteurs de moments, coercitions Nat/ℝ et API de Lean. Une expansion
excessive de simplification a produit un grand journal puis échoué ; elle
est remplacée par des changements de types explicites et bornés. Ces
échecs d'élaboration ne sont pas des contre-exemples mathématiques.

L'inventaire initial a parcouru les miroirs ignorés, ce qui était inutile.
Le manifeste de conservation définitif est calculé directement sur les
4983blobs suivis du commit de départ. Il inclut toutes les preuves,
expériences, sources Lean et documents historiques ; les miroirs et
exécutables ignorés ne sont pas modifiés par ce travail. Seuls AGENTS.md
et les six documents/registre usuels sont autorisés à évoluer.

Commandes du rejeu complet :

```bash
python3 -B experiments/lean_global_20261012/generate_audit.py --check
python3 -B experiments/lean_global_20261012/verify.py
```

Le rejeu recompile aussi les29modules antérieurs, vérifie les neuf
dépendances, les neuf générateurs et les quatre audits. Il refuse un
module Lean ajouté sans être enregistré. Les sources sont copiées et
hachées avant compilation puis recontrôlées après. Il vérifie les
262affirmations et toutes les entrées historiques du registre.

## Obligations encore ouvertes

PB global n'est pas encore prouvé : dual physique général non restreint,
symétrie des modes, itération rationnelle terminante, effacement des
dénominateurs, réalisation des populations entières, équilibrage des
blocs du clone et identification du quotient au profil canonique.

La norme tensorielle et son domaine entier, le majorant préalable, la
courbure, la stabilité, les extractions, Taylor pour les tenseurs effectifs
et la récupération entière restent à formaliser. La limite
`q³(M_q−λ_q)→C`, la réduction causale et les conséquences arithmétiques
ne sont pas déclarées formalisées. Les autres résultats historiques
ne sont pas couverts par le seul noyau D6.

Prochaine obligation concrète : identifier les énergies physiques centrées
et les duals non restreints pour les profils généraux, puis symétrie des
modes et équilibrage rationnel terminant. Objectif global actif. Aucun
commit effectué pendant ce jalon avant le rattrapage demandé.

## Résultat du rejeu

Le résultat définitif est consigné dans `validation_001/verification.json`
après terminaison effective du processus. Ne pas déduire sa réussite de
la seule compilation de développement ou de l'existence de ce document.

Rejeu effectivement terminé : **PASS_LEAN_POPULATION_AGGREGATION_LIFT_REPLICATION**, 356.303s. 36modules,261déclarations auditées dont47nouvelles, neuf générateurs vérifiés, neuf dépendances contrôlées. Aucun avertissement,sorry,admit,native_decide ou nouvel axiome ; seuls propext,Classical.choice,Quot.sound. 4976fichiers historiques protégés identiques. Les262affirmations et les trois entrées formelles historiques sont préservées. 25tentatives de développement dont11échecs, maximum48,029s. Objectif global non achevé ; travail local non commité.

## Checkpoint demandé par l'utilisateur après le rejeu

`PopulationCentering` et `PopulationModes` compilent individuellement aux
tentatives027 et029. Les empreintes actuelles correspondent aux sources
compilées. Ils traitent respectivement le dual centré/non restreint et les
permutations/mélanges des modes, avec leurs hypothèses explicites. Ils ne
font pas partie du rejeu validation_001 ni de ses261déclarations auditées.

La tentative030 de `PopulationTermination` a terminé avec code1 en15,351s :
lemme `Coupling.balancing_weight` non résolu et applications d'hypothèses
d'induction à corriger, avec deux avertissements. Source et journal conservés.
Il s'agit d'un échec de compilation, sans contre-exemple mathématique établi.
Ne pas annoncer la terminaison comme formalisée. Étendre le registre des
modules, l'audit et le rejeu avant de valider l'ensemble des nouvelles sources.

Le bilan demandé est enregistré dans `reports/lab_status_20261012.md` et
signalé en tête de STATE.md. Les262affirmations et les quatre entrées
formal_verifications restent inchangées ; aucun nouveau jalon scientifique
ni commit. PB global et la limite tensorielle demeurent ouverts dans Lean.

## Jalon suivant : équilibrages terminants et clones

Le dual centré est relié au dual non restreint pour les charges centrées et marges normalisées. Les transferts entre modes terminent sans borne de recherche et conservent rationalité, non-négativité, effectifs et contraintes linéaires. Un facteur entier positif efface tous les dénominateurs ; des partitions finies réalisent les populations. Sur ces clones, les degrés de chaque bloc sont équilibrés par une chaîne terminante conservant bornes, sommes de degrés et certificat énergétique. La construction composée et les lemmes de comptes à deux niveaux sont compilés.

Le [rejeu intégral](experiments/lean_global_20261012/validation_002/verification.json) passe en 388.496s : 49 modules et 348 déclarations auditées, dont 87 nouvelles (83 théorèmes et quatre constructeurs), sans avertissement, sorry ou nouvel axiome. Les sources des jalons précédents, le manuscrit et le PDF sont conservés. **PB global et la limite tensorielle restent ouverts dans Lean** : il faut spécialiser les comptes à D6, identifier le quotient canonique et raccorder tous les profils CP, puis prouver les estimations asymptotiques. Objectif intégral actif ; tout local, sans commit ni publication. Voir [le plan](formal/degree_six/FORMALIZATION_PLAN.md).

Le registre reçoit une cinquième entrée formelle séparée, sans modifier les262affirmations ni les quatre entrées formelles antérieures. Les échecs de développement, dont la tentative030, restent archivés. Leur correction est vérifiée par le nouveau rejeu ; le checkpoint précédent conserve son statut historique.

Validation locale : [rapport002](validation_002/verification.json). Depuis le
premier rejeu,31tentatives de développement sont conservées, dont16échecs ;
maximum169,846s. Cela inclut une compilation de l'audit tentée avant qu'une
dépendance soit compilée, rejetée pour objet absent ; le rejeu définitif
respecte l'ordre des dépendances. Les83nouveaux théorèmes et quatre
constructeurs sont tous audités. Dix générateurs et neuf dépendances sont
vérifiés. Les4976fichiers historiques protégés et39entrées Lean/configuration
du premier jalon sont identiques. Manuscrit et PDF inchangés.

## Bilan global demandé : état après les essais058–065

Le bilan du laboratoire a été relu et actualisé dans ../../reports/lab_status_20261012.md, STATE.md et le plan de formalisation. Le registre reste inchangé : 262 affirmations et cinq jalons formels. Aucun nouveau rejeu Lean, résultat mathématique, commit ou accès réseau.

Le contrôle status_checkpoint_20261012.json compare les 62 empreintes du dernier rejeu complet (49 modules, 348 déclarations), toutes identiques. Les sources et journaux des derniers essais correspondent également à leurs empreintes ; manuscrit et PDF restent identiques au rapport de compilation WSL. Ce contrôle de conservation ne certifie pas de nouveaux théorèmes.

Quatre modules ultérieurs compilent individuellement : D6BlockArithmetic058, D6Reencoding060, D6PartitionCounts062 et D6CanonicalQuotient064. Ils ne sont pas encore inclus dans un nouvel audit intégral des axiomes. BlockMoments065 échoue sur une réécriture de somme ; PopulationGlobalPB est préparé mais non compilé. PB global reste ouvert, ainsi que CP général, la limite tensorielle, le raccord causal et le rattrapage historique. L'objectif intégral reste actif.

## Jalon PB global D6 terminé et audité

PB D6 compare désormais tous les profils satisfaisant les conditions CP de degrés explicites, contre tous les couplages admissibles, y compris singuliers et d’énergie infinie. Les conditions sont aussi déduites des véritables plans entiers `RealizesProfile`, sans centrage ajouté comme hypothèse. Le profil canonique atteint le minimum global sur les profils réalisés pour tout **q≥97, q≡7 mod45**. Les transferts et clones sont construits ; aucune accessibilité `ProfileMoves` ni recherche bornée de profils n’est supposée.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_003/verification.json) passe en 431.725 s : **61 modules, 416 déclarations auditées dont 68 nouveaux théorèmes**, sans avertissement, sorry ou nouvel axiome. Les 62 entrées du jalon précédent et les 4 976 fichiers historiques protégés sont conservés. Manuscrit et PDF restent inchangés ; priorité historique non établie.

**CP général, la limite tensorielle complète et le rattrapage intégral restent ouverts.** Prochaine étape : définir les véritables domaines tensoriels, leurs maxima et minima, puis démontrer les estimations analytiques du raccord. La construction CP générale, la réduction causale et les conséquences restent dans le périmètre. Voir [le plan](../../formal/degree_six/FORMALIZATION_PLAN.md). Objectif actif ; tout local, sans commit ni publication.

Le registre reçoit une sixième entrée formelle distincte ; les262affirmations, huit audits historiques, deux versions manuscrites, sortie PDF et cinq entrées formelles précédentes sont conservés. Les erreurs de développement sont archivées avec sources, commandes, sorties et empreintes. Depuis l’essai057 : 21tentatives, dont8échecs, maximum 13.648s. Les essais échoués comportant des avertissements ou des placeholders du compilateur ne sont pas des preuves validées ; le rejeu final exige des sources sans trou et des journaux sans avertissement.

Commande du rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_global_pb.py > experiments/lean_global_20261012/global_pb_replay.log 2>&1`. Un processus Lean au rejeu, deux threads ; chaque commande de compilation est bornée à540s. Aucun accès réseau, sous-agent, commit ou publication. Le but intégral reste actif : PB D6 est achevé, le point2 et le rattrapage historique ne le sont pas.

## Bilan demandé après les essais tensoriels079–094

Le bilan reports/lab_status_20261012.md et STATE.md sont actualisés. Le checkpoint status_checkpoint_tensor_objects_20261012.json contrôle les78empreintes du dernier rejeu003, toutes identiques, les sources et journaux des neuf derniers essais tensoriels, le registre et le manuscrit/PDF. Huit nouveaux modules compilent individuellement (75théorèmes) ; TensorReference094 échoue. Aucun nouveau rejeu, audit d'axiomes ou jalon formel n'est annoncé. Registre conservé :262affirmations, six entrées formelles. Le vrai minimum relaxé n'est pas encore identifié à scalarReference ; limite complète et CP général restent ouverts. Aucun calcul scientifique, accès réseau ou commit dans cette demande de bilan.

## Jalon tensoriel : domaines, minima et maximiseur scalaire

La norme multilinéaire ℓ3 porte désormais sur trois vecteurs indépendants ; son maximum est atteint et continu en les4096coefficients. Les véritables domaines entiers de masse16q+10 et leur relaxation conservant les marges entières ont des minima atteints, avec λ_q≤M_q. Les plans CP sont reliés à ces tenseurs. Le maximiseur scalaire est construit, unique et global pour q≥6 ; Lean prouve q(t_q−1)→45/128 sans supposer sa stationnarité. Le tenseur central de référence est admissible et donne λ_q≤q+1.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_004/verification.json) passe en 507.843s : **71modules,500déclarations auditées dont84nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les78entrées du jalon PB et les4976 fichiers historiques protégés restent inchangés. Le registre contient sept jalons formels et toujours262affirmations scientifiques.

**La formule identifiant le vrai minimum relaxé au maximum scalaire reste à démontrer.** CP général, majorant entier en q⁻³, courbure, stabilité, Taylor, récupération, limite complète, raccord causal et rattrapage historique restent ouverts. Prochaine étape : contraction lors de l’équilibrage des marges et réduction de la relaxation aux deux couches. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

La correction TensorReference déplie explicitement referenceTensor, mergedTensor et referenceLayers avant la preuve de positivité de la somme. L’échec094 est conservé ; essai095 réussi. Depuis079 : 18tentatives, dont7échecs ; maximum14.703s. Les sources, commandes, sorties et empreintes sont archivées. Douze générateurs, neuf dépendances figées et les4976fichiers protégés sont vérifiés.

Commande : `timeout 590s python3 -B experiments/lean_global_20261012/verify_tensor_objects.py > experiments/lean_global_20261012/tensor_objects_replay.log 2>&1`. Un processus Lean au rejeu, deux threads, plafond540s par commande. Les262affirmations et toutes les entrées préexistantes du registre sont conservées ; septième jalon formel distinct. Objectif intégral actif, aucun accès réseau, sous-agent, commit ou publication.

## Jalon tensoriel : équilibrage effectif de la relaxation

Les permutations indépendantes des étiquettes préservent la véritable norme multilinéaire ; leurs mélanges convexes la contractent. Chaque transfert entier d’une unité de marge est réalisé par un tenseur réel non négatif conservant la masse et les marges entières. La décroissance stricte des carrés naturels donne une chaîne terminante sans borne de recherche. Les niveaux q/q+1 et les comptes six bas/dix hauts sont déduits des degrés, sans alignement de catégories supposé. **Le vrai minimum relaxé λ_q est atteint par un tel tenseur équilibré pour tout q naturel.**

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_005/verification.json) passe en 509.465s : **75modules,524déclarations auditées dont24nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les93entrées du jalon précédent et les4976fichiers historiques protégés restent inchangés. Le registre contient huit jalons formels et toujours262affirmations scientifiques.

**L’identification de λ_q au maximum scalaire reste ouverte** : il faut encore prouver la minoration par les couches et la norme exacte du tenseur de référence. CP général, majorant entier en q⁻³, courbure, stabilité, Taylor, récupération, limite complète, raccord causal et rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

Les erreurs de développement sont archivées. La preuve des marges permutées reconstruit explicitement les indices et leurs décisions dans les sommes ; aucun linter n’est désactivé. Depuis097 : 9tentatives, dont4échecs ; maximum17.710s. Treize générateurs, neuf dépendances figées et les4976fichiers protégés sont vérifiés.

Commande : `timeout 590s python3 -B experiments/lean_global_20261012/verify_tensor_balancing.py > experiments/lean_global_20261012/tensor_balancing_replay.log 2>&1`. Un processus Lean au rejeu, deux threads, plafond540s par commande. Les262affirmations et toutes les entrées préexistantes du registre sont conservées ; huitième jalon formel distinct. Objectif intégral actif, aucun accès réseau, sous-agent, commit ou publication.

## Jalon : identité scalaire de la véritable relaxation

**Pour tout q≥6, le véritable minimum relaxé λ_q est égal au maximum scalaire et à la norme du tenseur central de référence.** La minoration utilise un vrai test ℓ3 à deux niveaux sur toutes les couches0à3 ; le minimiseur équilibré est construit, sans symétrie ou support central supposés. La majoration découle d’un certificat AM–GM pondéré contre tous les vecteurs indépendants admissibles, y compris au bord. Les marges pondérées stationnaires sont calculées exactement. Lean prouve aussi q+5/8≤λ_q≤q+1 pour q≥6 et λ_q/q→1.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_006/verification.json) passe en 513.589s : **81modules,561déclarations auditées dont37nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les102entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Le registre contient neuf jalons formels et toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaine obligation : construire un majorant entier uniforme d’ordre q⁻³, puis prouver courbure, stabilité, Taylor, extraction et récupération pour conclure la limite complète. CP général, raccord causal et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

Les preuves conservent les4096cellules, les trois vecteurs indépendants et les marges entières. Aucun axiome de formule scalaire, de stationnarité ou de symétrie d’un minimiseur n’est ajouté. Les erreurs de développement sont archivées avec sources, commandes, sorties et empreintes : 9tentatives, dont3échecs ; maximum3.322s. Quatorze générateurs et neuf dépendances figées vérifiés. Commande : `timeout 590s python3 -B experiments/lean_global_20261012/verify_tensor_scalar.py > experiments/lean_global_20261012/tensor_scalar_replay.log 2>&1`. Un processus Lean au rejeu, deux threads, plafond540s par compilation. Les262affirmations et toutes les entrées préexistantes sont conservées ; neuvième jalon formel séparé. Objectif intégral actif, sans accès réseau, sous-agent, commit ou publication.

## Jalon : équivalence CP de tous les profils D6

**Pour tout q naturel tel que q≡7mod45 et tout profil réel δ, les conditions CP explicites sont équivalentes à l’existence d’un véritable plan entier central réalisant δ.** La suffisance ne suppose ni grand q, ni profil canonique, ni degrés strictement positifs, ni symétrie. Les affectations finies et les calendriers à trois modes sont construits avec comptes nuls inclus. Les plans sont raccordés au vrai domaine tensoriel entier et au minimum M_q. Ce résultat porte sur la famille D6, sans assertion CP générale à tout format ou horizon.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_007/verification.json) passe en 542.097s : **87 modules, 583 déclarations auditées dont 22 nouveaux théorèmes**, sans avertissement, sorry ni nouvel axiome. Les 113 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Le registre contient dix jalons formels et toujours 262 affirmations scientifiques.

**Le point2 complet et le rattrapage intégral restent ouverts.** Prochaine étape : réparation entière des marges après arrondi pour tous les q≥7200, puis majorant uniforme en q⁻³, courbure, stabilité, Taylor, extraction et récupération. Le raccord causal et les conséquences restent à formaliser. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

Construction : équivalences finies de fibres, choix du mode unique haut ou bas, raffinement en étiquettes individuelles, conversion en IntegerPlan, complément exact des premiers degrés. Toutes les hypothèses CP sont explicites ; la nécessité et la suffisance sont reliées. Les essais échoués sont conservés : 14tentatives, dont7échecs ; maximum16.207s. Quinze générateurs et neuf dépendances figées vérifiés. Commande : `timeout 590s python3 -B experiments/lean_global_20261012/verify_cp.py > experiments/lean_global_20261012/cp_replay.log 2>&1`. Un processus Lean, deux threads, plafond540s par compilation. Les262affirmations scientifiques restent inchangées ; dixième jalon formel séparé. Objectif intégral actif, sans accès réseau, sous-agent, commit ou publication.

## Jalon : construction entière uniforme

**Pour tout q≥7200, un véritable tenseur entier de masse16q+10 est construit avec marges totales q/q+1 et support central.** Ses cellules de couche sont naturelles, non négatives et au moins q/7200 sur chaque cellule permise. L’erreur de chacune des4096cellules fusionnées au tenseur relaxé de référence et l’erreur de chacun des48degrés de première couche sont strictement inférieures à2880. Le constructeur couvre tous les q≥7200, sans restriction de congruence ni recherche bornée de résidus, avec restes et déficits nuls inclus.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_008/verification.json) valide **95modules,629déclarations auditées dont46nouveaux théorèmes**, en deux lots bornés (444.655s et 110.863s). Les entrées et les objets compilés du premier lot sont contrôlés avant la reprise ; chaque module est effectivement recompilé. Aucun avertissement, sorry ou nouvel axiome. Les125entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Le registre contient onze jalons formels et toujours262affirmations scientifiques.

**Le majorant de norme en q⁻³ n’est pas encore compilé.** Prochaine étape : courbure globale jusqu’au bord, puis gradient résiduel et majorant, avant stabilité, Taylor, extraction et récupération. Le point2 complet, le raccord causal, les conséquences et le rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

Les échecs d’élaboration et leurs sources sont archivés : 15tentatives, dont5échecs ; maximum16.811s. Seize générateurs et neuf dépendances figées vérifiés. Rejeu en deux commandes `timeout 590s python3 -B experiments/lean_global_20261012/verify_rounding.py`, puis la même commande avec `--resume validation_008 295b4fe3652e687a51bdd214ec2fef70ea5a417dba4573c26e1b74fd17a3d644`. Les60premiers modules sont recompilés dans le premier lot, les35derniers dans le second. La reprise exige l’empreinte du checkpoint, les mêmes sources et snapshots, dépendances, journaux et objets compilés du premier lot ; la validation finale contrôle aussi les objets des95modules. Un processus Lean et deux threads. Les262affirmations scientifiques et toutes les entrées antérieures restent inchangées ; onzième jalon formel séparé. Objectif intégral actif, sans réseau, sous-agent, commit ou publication.

## Jalon : courbure globale et majorant de norme

**La courbure globale et le majorant effectif sont compilés.** Pour tout entier q≥7200, sans restriction de congruence, Lean prouve 0≤M_q−λ_q≤C0/q³ pour les véritables minima tensoriels, avec C0=64·1800·16²·48²·47·2880²=26488523603312640000. La courbure porte sur trois vecteurs ℓ3 indépendants et tout leur domaine fermé, coordonnées nulles comprises. Le graphe central, sa coercivité, la tangente exacte et le résidu d’ordre1/q sont démontrés ; les hypothèses de masse, marges, support, positivité q/7200 et erreurs<2880 sont déduites du constructeur entier universel. La constante du manuscrit est conservée.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_009/verification.json) valide **107 modules, 686 déclarations auditées dont 57 nouveaux théorèmes**, en deux lots bornés (437.888s et 147.432s). Chaque module est recompilé ; sources, objets et journaux du premier lot sont contrôlés avant reprise. Aucun avertissement, sorry ou nouvel axiome. Les138entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Douze jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaines obligations : stabilité des maximiseurs, estimations de Taylor, extraction et récupération, puis limite complète. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

Les sources et journaux des essais sont conservés : 28tentatives, dont12échecs ; maximum19.742s. Dix-sept générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_curvature.py`, puis `--resume validation_009 78c5a9f286993c2ccd3b900e57c8870d821e14eb221e3fffbde54deb50073908`. Premier lot60modules, second47modules, avec contrôles des empreintes avant reprise et après chaque lot. Un processus Lean, deux threads. Les262affirmations scientifiques et les onze entrées formelles antérieures restent inchangées. Objectif intégral actif, sans réseau, sous-agent, commit ou publication.

## Jalon : localisation et offsets des marges

**La localisation des maximiseurs et la première étape globale de stabilité sont compilées.** Pour un tenseur central équilibré à cellules ≥κq et profil borné par R, tout maximiseur est à distance O(q⁻²) du test scalaire en coordonnées cubiques, sans intériorité supposée. Une limite centrale strictement positive fournit la minoration uniforme et place finalement tous les maximiseurs dans le même domaine 1/64<p_ti≤1. Lean prouve aussi 0≤λ_q−q−5/8≤2/q pour q≥6 et q(λ_q−q−5/8)→2025/16384.

Pour tout tenseur réel non négatif de masse n>0, chaque mode satisfait Σ_i(d_i−n/16)²≤32n(ν(A)−n/16), marges nulles comprises. Donc, pour tout K≥0, tout entier q≥6 et tout A entier avec ν(A)−λ_q≤K/q³, Σ_i(d_i−q)²≤832(2+K)+25/4. Les tables des offsets de marges totales appartiennent à une famille finie commune, sans support central ou équilibre individuel supposés. Cette famille concerne les marges totales ; les profils de première couche restent à contrôler.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_010/verification.json) valide **116 modules, 725 déclarations auditées dont 39 nouveaux théorèmes**, en deux lots bornés (504.803s et 205.169s). Chaque module est recompilé ; sources, objets et journaux sont contrôlés avant reprise et après chaque lot. Aucun avertissement, sorry ou nouvel axiome. Les155entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Treize jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaines obligations : matrices de lissage finies, exclusion du mélange entre niveaux, centralité et équilibre de tous les tenseurs proches, bornitude des profils de première couche, Taylor, extraction et récupération pour la limite complète. Raccord causal, conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

Sources et journaux conservés : 17tentatives dont7échecs ; maximum15.838s. Dix-huit générateurs et neuf dépendances figées contrôlés. Rejeu en deux commandes bornées : `timeout 590s python3 -B experiments/lean_global_20261012/verify_stability.py`, puis `--resume validation_010 866d5015ada766dd7646f516ce558110f23ff78ad359ab099eef19cccfc51f51`. Premier lot60modules, second56modules. Un processus Lean, deux threads. Les262affirmations scientifiques et les douze entrées formelles antérieures restent inchangées. La minoration par variance utilise un test polynomial explicite à un mode, sans importer la convexité différentiable de x^(3/2) au bord. L’identité scalaire divisée requiert explicitement t≥0 ; les tentatives insuffisamment typées et l’énoncé initial sans cette hypothèse ne sont pas validés et leurs journaux restent archivés. Objectif intégral actif, sans réseau, sous-agent, commit ou publication.

## Jalon : lissage fini, adjoints et défaut cubique

**Le lissage fini effectif est compilé.** Toute trajectoire d’équilibrage de marges naturelles initialement dans [q−N,q+N] comporte au plus24N²pas, avec écarts entre2et2N. Les mots, leurs opérateurs tensoriels et leurs matrices appartiennent à des familles finies indépendantes de q. Pour tout K≥0, une même famille équilibre tous les tenseurs entiers de masse16q+10 avec ν(A)−λ_q≤K/q³, pour tous les q≥6. Le tenseur lissé conserve masse, non-négativité et marges entières ; sa norme diminue et ses six marges q et dix marges q+1 par mode sont déduites.

L’adjoint exact, dans l’ordre de composition correct, est compilé. Ses matrices sont bistochastiques ; tous leurs coefficients positifs ont une minoration positive commune. Les sommes des cubes des trois modes diminuent sur tout profil non négatif, coordonnées nulles incluses. Lean prouve les identités polynomiales de variance et de défaut cubique pondéré, et le défaut quantitatif d’une ligne mélangeant deux coordonnées séparées. Le test scalaire du tenseur équilibré est ramené au tenseur original, avec le véritable λ_q dans l’inégalité.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_011/verification.json) valide **128 modules et790déclarations auditées, dont64nouveaux théorèmes et une instance de finitude**, en deux lots bornés (494.952s et 273.661s). Aucun avertissement, sorry, admit ou nouvel axiome. Les169entrées du jalon précédent et les4976fichiers historiques protégés sont inchangés. Quatorze jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Il faut encore exclure les mélanges entre niveaux pour q assez grand, puis prouver centralité et équilibre individuel de tous les tenseurs proches, borner les profils de première couche et achever Taylor, extraction et récupération. Raccord causal, conséquences et rattrapage historique restent ouverts. Courbure au bord et majorant C0/q³ demeurent validés. Manuscrit/PDF inchangés ; priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

Tentatives conservées :20, dont5échecs, maximum46.387s. Les avertissements et erreurs intermédiaires sont archivés ; aucune suppression ni désactivation des linters. Dix-neuf générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_smoothing.py`, puis `--resume validation_011 40055b187cedf143022081a4e8dfcbef487899ec34e1248c8e1809d5bd08740d`. Premier lot55modules, second73modules ; un processus Lean, deux threads. Le total des deux lots dépasse10minutes, chaque commande reste sous590s. La revue de construction locale est celle de l’auteur, sans contre-revue indépendante revendiquée. Les262affirmations scientifiques et les treize entrées formelles antérieures sont conservées. Aucun nouveau commit, réseau, sous-agent ou publication ; objectif intégral toujours actif.

## Jalon : séparation et centralité dérivée

**La séparation des niveaux et la centralité globale dans les groupes dérivés sont compilées.** Pour tout K≥0, au-delà d’un seuil commun à tous les q et tenseurs entiers de masse 16q+10 avec ν(A)−λ_q≤K/q³, les opérateurs de lissage construits ne mélangent aucun niveau bas et haut. Les labels du tenseur initial sont répartis en six bas et dix hauts par mode, avec sommes exactes de degrés 6q et 10(q+1). Toute cellule des couches zéro ou trois est nulle. Le résultat couvre simultanément tous les vrais minimiseurs entiers.

La normalisation de trois profils indépendants, y compris un mode nul, est compilée. Pour q≥40, l’écart scalaire bas/haut vaut au moins 45/(1024q). La finitude des matrices fournit un seuil uniforme excluant les mélanges ; leurs actions transposées sur les marges sont prouvées. Une cellule extérieure de masse au moins un force une perte de norme ≥(45/1024)²/(4q²), incompatible avec K/q³ à grand q. Les groupes, leur comptage, leurs moments de degrés et la centralité sont des conclusions du constructeur, sans équilibre individuel ou support central supposés.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_012/verification.json) valide **142 modules et 852 déclarations auditées, dont 62 nouveaux théorèmes**, en deux lots bornés (402.716 s et 280.615 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 186 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Quinze jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Il faut encore aligner les groupes dérivés sur les labels canoniques, prouver l’équilibre individuel des degrés et borner les profils de première couche, puis achever Taylor, extraction et récupération. La centralité démontrée porte sur les groupes construits ; l’équilibre central complet n’est pas revendiqué. Raccord causal, conséquences et rattrapage historique restent ouverts. Manuscrit et PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

Tentatives archivées : 24, dont 10 échecs ; maximum 17.101 s. Les erreurs et avertissements intermédiaires restent conservés. Vingt générateurs et neuf dépendances figées vérifiés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_centrality.py`, puis `--resume validation_012 af57f1c502421fb3c5d08e70bf1d44a544f0f64e6435e512bc2cba607fc76c5a`. Premier lot de 50 modules, second de 92 ; un processus Lean et deux threads. Chaque commande reste sous 590 s ; la somme des deux lots dépasse dix minutes. Revue locale de l’auteur, sans contre-revue indépendante revendiquée. Les 262 affirmations scientifiques et les quatorze entrées formelles antérieures sont conservées. Aucun réseau, sous-agent, commit ou publication ; objectif intégral toujours actif.

## Jalon : équilibre individuel et finitude des profils

**La stabilité structurelle uniforme des tenseurs proches est compilée.** Pour tout K≥0, au-delà d’un seuil commun, tous les tenseurs entiers de masse 16q+10 avec ν(A)−λ_q≤K/q³ ont exactement les degrés q et q+1 dans leurs groupes dérivés six/dix. Des permutations indépendantes construites les alignent sur les labels canoniques, en conservant masse, norme et marges. Le support canonique central et les deux couches effectives sont déduits, sans équilibre ou positivité des cellules supposés.

Le test polynomial à un mode donne un gain ≥sV/2. Ses résidus vérifient ρ_i²≤131072K/q² ; tout degré entier incorrect impose |ρ_i|≥1/8 pour q≥48. Après équilibre, l’identité stationnaire donne δ_i²≤33554432K pour chaque coordonnée du profil de première couche. Les tables 45δ sont entières pour tout q ; leurs bornes définissent une même famille finie indépendante de q. Tous les vrais minimiseurs entiers sont couverts. Aucune congruence n’est nécessaire pour cette étape de stabilité.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_013/verification.json) valide **153 modules et 911 déclarations auditées, dont 59 nouveaux théorèmes**, en deux lots bornés (388.658 s et 315.771 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 205 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Seize jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Restent Taylor, hessienne, contrôle des couplages limites singuliers, extraction compacte, faisabilité des profils limites et récupération pour la limite tensorielle complète. La stabilité ne fournit pas une minoration de toutes les cellules des tenseurs proches ; cette hypothèse reste explicite dans la localisation des maximiseurs. Raccord causal, conséquences et rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

Tentatives archivées : 22, dont 9 échecs ; maximum 16.830 s. Erreurs et avertissements intermédiaires conservés avec leurs sources et empreintes. Vingt et un générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_individual_balance.py`, puis `--resume validation_013 d24ed4332f397af5fc1f5d19ad82f026f1664fb7d69039ada655f067f34f1a64`. Premier lot de 50 modules, second de 103 ; un processus Lean au rejeu, au plus deux pendant le développement, deux threads par processus. Chaque commande reste sous 590 s ; leur somme dépasse dix minutes. Revue locale de l’auteur, sans contre-revue indépendante revendiquée. Les 262 affirmations scientifiques et les quinze entrées formelles antérieures sont conservées. Aucun réseau, sous-agent, commit ou publication.


## Reprise ciblée : courbure globale au bord et majorant q⁻³

La demande actuelle porte sur un bloc déjà compilé au jalon009 et inclus
dans le rejeu intégral013. Aucun nouveau théorème n'a été ajouté ni aucune
source de preuve modifiée. Les tentatives255–257 recompilent respectivement
TensorGlobalCurvature, TensorIntegerNormUpper et GlobalCurvatureAudit ;
codes0, aucun avertissement, 21,23099076s cumulées, chaque commande sous540s.
Les57impressions d'axiomes ne contiennent que propext, Classical.choice,
Quot.sound. Les221entrées gelées du013 sont comparées à leurs empreintes
et restent identiques. Le registre conserve son empreinte du jalon013.

Hypothèses de courbure : tenseur réel non négatif, a≥0 et chaque cellule
centrale≥a, 1≤t≤7/6, trois vecteurs indépendants non négatifs de normeℓ3
unitaire. Les coordonnées nulles sont admises ; la stationnarité n'est pas
supposée dans cette courbure générale. La distance est la somme des carrés
des différences de cubes, avec dénominateur14155776, affaibli à83165184
pour conserver la constante du manuscrit.

Le théorème final integer_norm_gap_upper a seulement q:ℕ et7200≤q comme
hypothèses : 0≤M_q−λ_q≤26488523603312640000/q³. M_q minimise sur les
cellules naturelles de masse16q+10 ; λ_q minimise sur les cellules réelles
non négatives de même masse conservant les marges entières. Toutes les
propriétés de support, de degrés et de minoration des cellules sont déduites
du constructeur entier. Aucune congruence n'est requise.

Rapport : curvature_upper_recheck_20261012.json, SHA256
f0088486bea8e6ff3f9ebc454454aa694e842af6afd33d59e9158fe20f954b27.
Il s'agit d'une vérification ciblée, pas d'un nouveau rejeu intégral ni d'un
jalon scientifique ; aucune nouvelle entrée au registre n'est nécessaire.
La limite tensorielle fine, l'extraction, la récupération et le raccord
causal restent ouverts ; l'objectif intégral est actif. Aucun réseau,
commit, push ou publication. L'échec initial du lanceur de commandes local
(No such file or directory) est contourné par le lanceur WSL approuvé.

## Jalon : vrais tests inférieurs et clusters singuliers

**Les vrais tests tensoriels et leur limite variationnelle sont compilés.** Une expansion exacte en amplitudes donne les termes linéaire, quadratique et le reste cubique. Le centrage pondéré et trois normalisations indépendantes construisent des tests finalement admissibles. La correction de chaque normalisateur provient de N³U=1, sans dérivée supposée. Pour toute suite centrale équilibrée dont les cellules fusionnées divisées par q et les profils de première couche convergent vers un couplage explicitement faisable C et un profil δ, et tout potentiel centré p, les valeurs des tests multipliées par q³ convergent vers γ·objective(C,δ,p), γ=2025/524288. Les tests sont effectivement dominés par la vraie norme. Tout cluster fini L de q³(ν(A_q)−λ_q) impose energy(C,δ)≤L/γ dans EReal, y compris lorsque C est singulier ou comporte des cellules nulles. Le résultat vaut le long de toute suite naturelle divergente, sous-suites comprises.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_014/verification.json) valide **162 modules et 959 déclarations auditées, dont 48 nouveaux théorèmes**, en deux lots bornés (394.441 s et 345.199 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les221entrées du jalon013 et les4976fichiers historiques protégés sont conservés. Dix-sept jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** La faisabilité du couplage limite est encore une hypothèse explicite du théorème de cluster ; les suites ne sont pas encore extraites des vrais minimiseurs. Restent extraction compacte, faisabilité des couplages et profils limites, majoration asymptotique à limite positive, correspondance hessienne, récupération entière et limite complète sur q≡7mod45. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

Tentatives archivées : 22, dont 10 échecs ; maximum 15.096s. Les erreurs de sommes, fonctions point par point, constantes implicites, nom d’énergie et avertissements intermédiaires sont conservés avec sources et empreintes. Vingt-deux générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_amplitude_tests.py`, puis `--resume validation_014 2bcf4ace99726d37dedc38d596fc7b2f74a35be1f854b148fe4682dc8770c373`. Chaque lot reste sous590s ; la somme des lots dépasse dix minutes. Un processus Lean au rejeu, au plus deux pendant le développement, deux threads par processus. Revue locale de l’auteur, sans revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication. Le tour précédent était un contrôle ciblé d’un bloc déjà acquis ; ce tour ferme les obligations de construction, limite et domination des tests inférieurs.

## Jalon : extraction réelle et minoration globale

**L’extraction depuis les vrais minimiseurs et la minoration asymptotique globale sont compilées.** Pour toute suite naturelle q_n→∞, des minimiseurs effectifs sont choisis et alignés sur les labels canoniques. Une sous-suite conserve exactement un profil δ de la famille finie ; les deux couches divisées par q_n et le vrai écart q_n³(M_qn−λ_qn) convergent simultanément. La faisabilité du couplage limite C est déduite des cellules et des marges, cellules limites nulles incluses. Toutes les conditions CP du profil entier sont démontrées, puis reliées à un plan réalisant δ. Les vrais tests donnent energy(C,δ)≤L/γ, et PB impose γE_*≤L pour q_n≡7mod45 finalement, avec γ=2025/524288 et E_*=pencilEnergy(θ), θ la racine isolée du certificat. En appliquant cette extraction à toute sous-suite qui violerait la borne, Lean prouve : **pour tout ε>0, il existe Q tel que pour tout q≥Q avec q≡7mod45, q³(M_q−λ_q)>γE_*−ε**. Ce dernier énoncé ne suppose ni profil, ni centralité, ni couplage faisable, ni convergence de minimiseurs.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_015/verification.json) valide **171 modules et 983 déclarations auditées, dont 24 nouveaux théorèmes**, en deux lots bornés (399.049 s et 373.206 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 236 entrées du jalon 014 et les 4976 fichiers historiques protégés sont conservés. Dix-huit jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Restent la majoration asymptotique à limite centrale positive, le contrôle supérieur des amplitudes des maximiseurs et la correspondance hessienne, la récupération entière au profil exact et la limite complète. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Courbure globale au bord et majorant C0/q³ restent validés. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

Tentatives archivées : 11, dont 2 échecs ; maximum 15.225s. Les échecs sont conservés avec sources et empreintes. Vingt-trois générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_minimizer_extraction.py`, puis `--resume validation_015 70309091ad71311cddb2119fa45305e5d245edb8abfed5ff39b144b2d8c66efd`. Chaque lot reste sous 590s ; la somme dépasse dix minutes. Un processus Lean au rejeu et deux threads par processus. Revue locale de l’auteur, sans revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication. Les 24 nouveaux théorèmes ferment extraction, faisabilité limite, CP des profils réels et minoration globale ; ils ne ferment pas la majoration ni la récupération.

Validation engagée le 12 octobre et achevée le 13 octobre 2026 (Indian/Antananarivo). Horodatage UTC : 2026-10-12T21:10:44.078036+00:00. Le finaliseur gelé conserve son identifiant de session 20261012 ; le script `complete_minimizer_extraction_20261013.py` enregistre la date d’achèvement et actualise les lignes de compacité et de limite du plan. Les sources Lean, scripts gelés et rapports précédents ne changent pas.

## Jalon : vraie limite de norme centrale positive

**La majoration et l’égalité de limite pour les vrais tenseurs à limite centrale positive sont compilées.** Pour toute suite naturelle q_n→∞ et toute suite de couches réelles ou entières finalement non négatives, centrales et de marges totales q_n+highIndicator, si leurs cellules divisées par q_n convergent vers C et leurs erreurs de première couche vers δ, et si chaque cellule centrale fusionnée de C est strictement positive, alors **q_n³(ν(A_n)−λ_qn)→γ·energy(C,δ)**, avec γ=2025/524288. La faisabilité de C, la minoration commune des cellules, la borne des profils, la compacité des amplitudes des vrais maximiseurs, leur centrage limite et la finitude de l’énergie sont démontrées. L’identité exacte des amplitudes et des trois contraintes de cubes contrôle le reste cubique ; aucune limite de Taylor, intériorité initiale, inversion ou symétrie des maximiseurs n’est supposée. Une extraction appliquée à chaque sous-suite qui violerait la borne ferme la majoration de toute la suite. La borne inférieure reste valable sur les faces singulières ; l’égalité de limite de ce jalon requiert explicitement la positivité centrale de C.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_016/verification.json) valide **180 modules et 1014 déclarations auditées, dont 31 nouveaux théorèmes**, en deux lots bornés (393.871 s et 394.245 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 250 entrées du jalon 015 et les 4976 fichiers historiques protégés sont conservés. Dix-neuf jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** La minoration asymptotique globale des vrais minima est compilée, mais leur majoration vers la constante précise requiert encore l’approximation positive rationnelle du candidat et une récupération entière au profil exact. L’identité explicite de dérivées/hessienne dans les coordonnées cubiques reste distincte de la voie polynomiale exacte utilisée ici. Limite complète des minima, raccord causal, conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

Tentatives archivées : 18, dont 8 échecs ; maximum 14.785s. Tous les échecs et avertissements intermédiaires sont conservés avec sources et empreintes, y compris deux compilations lancées avant validation de leur dépendance. Vingt-quatre générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_positive_limit.py`, puis `--resume validation_016 86c43297c48f8d933be6288e2062128751fc735e07e91d2eb468b0d280f7db1f`. Chaque lot reste sous 590s ; la somme dépasse dix minutes. Un processus Lean au rejeu et deux threads par processus. Revue locale de l’auteur, sans revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

## Jalon : récupération entière et vraie limite de degré six

**La vraie limite des minima tensoriels sur toute la classe q≡7mod45 est compilée.** Pour θ dans l’intervalle isolant et thetaPoly(θ)=0, Lean prouve **q³(M_q−λ_q)→(2025/524288)·pencilEnergy(θ)**, et le polynôme minimal de cette limite sur ℚ a exactement le degré six. Pour tout ε>0, un seuil commun couvre tous les q naturels de cette classe ; toute suite naturelle divergente finalement dans la classe a la même limite. L’énoncé final ne suppose ni choix de minimiseurs, ni profil, ni couplage, ni positivité des cellules, ni cluster ou limite de Taylor.

La majoration utilise des paramètres rationnels dans l’intervalle isolant et une régularisation rationnelle positive dont la borne énergétique approche celle du candidat. Un entier D=45m>0 efface tous les dénominateurs. La graine canonique d’indice k%m, augmentée de (k/m) incréments naturels, donne un vrai tenseur entier au paramètre97+45k avec masse16q+10, support central, marges totales q/q+1 et profil exactement charge. Un numérateur dépendant d’un résidu fini divisé par q tend vers zéro : les cellules convergent sur toute la suite. La majoration positive et la minoration globale PB ferment ensuite la limite effective.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_017/verification.json) valide **188 modules et 1056 déclarations auditées, dont 42 nouveaux théorèmes**, en deux lots bornés (393.406 s et 419.243 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les265entrées du jalon016 et les4976fichiers historiques protégés sont conservés. Vingt jalons formels ; toujours262affirmations scientifiques.

**L’objectif intégral reste actif.** PB global et la limite des vrais minima D6 sont clos ; restent la correspondance explicite des dérivées/hessienne dans les coordonnées cubiques, le raccord opérationnel causal, les conséquences arithmétiques et de rigidité, et le rattrapage exhaustif des affirmations historiques. La preuve de limite suit une voie polynomiale exacte, sans revendiquer la formalisation de dérivées non encore énoncées. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

Tentatives archivées : 14, dont5échecs ; maximum16.504s. Les sources, journaux, paramètres, empreintes et erreurs intermédiaires sont conservés, y compris la distinction corrigée entre quotient/reste naturels et division réelle, et un avertissement de tactique supprimé. Vingt-cinq générateurs et neuf dépendances figées contrôlés. Commandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_integer_minimum_limit.py`, puis `--resume validation_017 9241e2393ba32b2ac9869b88b6bfe1f3a7dde68832e402f2aad65cdaced43aa4`. Chaque lot reste sous590s ; la somme dépasse dix minutes. Un processus Lean au rejeu, deux threads. Le premier processus de rejeu a été arrêté explicitement (code143) après une erreur de syntaxe du finaliseur documentaire ; avant la création du dossier de validation ; le rapport integer_minimum_limit_replay_interruption.json conserve la commande et les erreurs. Aucun résultat PASS n’a été attribué à ce lancement. Aucune compilation dépendante lancée avant validation de sa dépendance. Revue de l’auteur, sans revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

## Reprise ciblée — courbure au bord et majorant q⁻³, 13 octobre 2026

Les deux blocs demandés étaient déjà clos. Recompilation ciblée de TensorGlobalCurvature, TensorIntegerNormUpper et GlobalCurvatureAudit : tentatives333–335, toutes de code0, sans avertissement ;57déclarations auditées, aucun axiome supplémentaire. Temps cumulé20,699s, un seul Lean à la fois, deux threads, timeout540s par commande. Rapport :curvature_upper_recheck_20261013.json ; hypothèses détaillées :curvature_upper_scope_20261013.md. Les278entrées gelées017,4976fichiers protégés,262affirmations scientifiques,20jalons formels, manuscrit/PDF et HEAD sont conservés. Aucune nouvelle preuve ou déclaration ajoutée ; pas de nouveau rejeu intégral. La limite effective D6 déjà compilée017 reste acquise. Le raccord causal, les dérivées/hessienne explicites et la couverture historique complète restent ouverts ; objectif intégral actif. Aucun réseau, commit, publication ou sous-agent.

## Rattrapage des renvois historiques pendant le rejeu018

Les onze renvois précédemment non contrôlés sont résolus dans historical_selector_resolution_20261013.json : neuf sections Markdown et deux sélecteurs sur cases[i].name, correspondant à six cas JSON. Toutes les références originales et les empreintes de leurs cibles sont conservées. Ce contrôle localise des preuves et contre-exemples sans valider leur contenu ni leur couverture Lean. Les inventaires historiques restent inchangés. Le plan causal_policy_reduction_design_20261013.md détaille la loi produit sur tables déterministes, l’identité de transcript et le traitement des graines privées indépendantes ; il est explicitement une préparation non compilée. Aucun nouveau résultat scientifique annoncé.

## Jalon : limites inverses cubiques et fondations causales

**Les conséquences tensorielles inverses cubiques et les fondations du contrat causal sont compilées.** Les vrais minima M_q et λ_q sont strictement positifs pour tout q naturel, y compris0, et M_q/q→1 sur tous les q. Avec C=γ·pencilEnergy(θ), γ=2025/524288, Lean prouve **q⁴(1−M_q⁻³/λ_q⁻³)→3C** et **q⁷(λ_q⁻³−M_q⁻³)→3C** sur toute la classe q≡7mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun contrôle les deux expressions ; toute suite naturelle divergente finalement dans la classe est couverte. Les factorisations et non-annulations sont démontrées.

Le modèle causal définit de vraies lois finies normalisées du transcript complet : trois tours, action avant observation, encodeur lisant le label une seule fois, noyaux recevant seulement temps externe, état et action, seize états comptant toute mémoire persistante, tirages privés frais et politiques comportementales adaptatives indépendantes. Le minimax est défini par infimum sur une machine commune puis supremum sur labels et politiques. Ses bornes0≤ε≤1, l’identité TV=1−probabilité du transcript idéal sous politique déterministe et la borne pour tout mélange de préparations sont prouvées.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_018/verification.json) valide **195 modules et1091déclarations auditées, dont35nouveaux théorèmes**, en deux lots bornés (387.392 s et 436.563 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les278entrées du jalon017 et les4976fichiers historiques protégés sont conservés. Vingt et un jalons formels ; toujours262affirmations scientifiques.

**Le raccord opérationnel reste ouvert.** Les deux limites précédentes sont des expressions tensorielles ; aucune égalité du succès causal avec M_q⁻³ n’est supposée ou conclue. Restent réduction des testeurs à graine indépendante persistante aux politiques comportementales, forme normale causale, formule spectrale et transport des actions, dérivées/hessienne explicites et autres conséquences arithmétiques/de rigidité, ainsi que le rattrapage exhaustif des affirmations historiques. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

Tentatives archivées :13, dont4échecs ; maximum15.323s. Sources et journaux des erreurs conservés : tactique après fermeture du but, simplification de1+1+1, identification de fonctions quotients, triangle pour valeurs absolues, nom de champ réservé initialize et instances de section inutilisées. Les placeholders d’élaboration mentionnés dans un journal de compilation échouée ne sont pas des preuves acceptées ; le rejeu final est sans sorry ni avertissement. Vingt-six générateurs et neuf dépendances figées contrôlés. Commandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_inverse_cube_causal.py`, puis `--resume validation_018 fc3a598155129f9a12974407bab3fadec8c50f141b3d8a9ac5ef22c9cb239683`. Chaque lot reste sous590s ; la somme dépasse dix minutes. Un processus Lean à la fois, deux threads, timeout540s par compilation. Aucune compilation dépendante lancée avant validation de sa dépendance dans ce jalon. Revue de l’auteur ; aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

## Jalon : réduction exacte des testeurs indépendants

**La réduction exacte des testeurs est compilée.** Pour toute politique comportementale à trois tours, Lean construit une loi sur les tables déterministes, dépendant seulement de cette politique. Pour toute machine et tout label, le transcript complet est exactement le mélange de ses transcripts déterministes selon cette même loi. Les tables incluent tous les historiques, même ceux de probabilité nulle.

Une exécution explicite conserve la graine privée finie dans la mémoire du testeur, avec indépendance vis-à-vis de l’initialisation et des tirages de la machine. Tout espace probabilisé de graine, même infini, est également couvert pour un programme vers les tables dont toutes les fibres sont mesurables : la loi projetée et l’identité intégrale des probabilités de transcript sont démontrées. La machine reçoit toujours seulement temps, état et action.

Pour tout q naturel, y compris 0, et toute machine D6 à seize états, **sup comportemental = maximum déterministe = sup des programmes à graine indépendante**, pour tout espace probabilisé fixé. Un label et une table déterministe atteignent la valeur ; une graine constante les réalise. Il s’agit d’une égalité des erreurs maximales, sans construction revendiquée d’une politique comportementale équivalente à chaque mélange fixé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_019/verification.json) valide **204 modules et 1125 déclarations auditées, dont 34 nouveaux théorèmes**, en deux lots bornés (375.578 s et 459.418 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 292 entrées du jalon018 et les 4976 fichiers historiques protégés sont conservés. Vingt-deux jalons formels ; toujours 262 affirmations scientifiques.

**La réduction spectrale opérationnelle reste ouverte.** Restent forme normale causale, optimalité spectrale avec composantes et zéros, transport des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. Courbure au bord, majorant universel q⁻³, PB global D6 et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

Tentatives archivées : 22, dont 10 échecs ; maximum 147.706s. Sources et journaux des erreurs conservés : orientation des égalités de Dirac, inférence des produits finis, instances DecidableEq incompatibles, buts alpha équivalents, réécritures dépendantes et ancienne notation dépréciée de somme d’intégrales. La tentative357 a été interrompue après147,706s pour diagnostiquer une inférence de sous-type ; le profil358 a permis d’ajouter l’annotation explicite requise. Les placeholders d’élaboration dans les journaux échoués ne sont pas des preuves acceptées. Une compilation dépendante a été lancée prématurément : tentative342 de CausalTableExecution, échouée sur un objet absent. L’incident et ses empreintes sont conservés dans policy_mixture_dependency_order_issue.json. Les dépendances ont ensuite été compilées proprement avant le rejeu intégral séquentiel. Vingt-sept générateurs et neuf dépendances figées contrôlés. Commandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_policy_mixture.py`, puis `--resume validation_019 f594deec79adb69fc7bd704acf759c032ca4d6d8b585dacdd6ed2bbc675062b2`. Chaque lot reste sous 590s ; leur somme peut dépasser dix minutes. Un processus Lean à la fois, deux threads, timeout540s par compilation. Revue de l’auteur ; aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

## Jalon : forme normale causale et réalisation des calendriers

**La forme normale causale aux actions constantes est compilée.** Lean relie d’abord la probabilité du transcript original à la somme exacte des chemins d’états cachés. Pour toute machine sur des alphabets finis et un type d’état fini non vide, un encodeur déterministe et des redirections après émission donnent une même machine calendaire qui améliore simultanément les succès de tous les labels. Le succès calendaire est le produit exact de trois poids d’incidence.

L’élagage déplace les émissions hors bloc vers un représentant du bloc occupé, sans division. Il conserve la normalisation, augmente tous les poids utiles et couvre les blocs de masse initiale nulle. Les blocs vides gardent une ligne arbitraire normalisée. Aucune mémoire ni lecture du label n’est ajoutée aux transitions.

Pour tout q naturel, y compris 0, toute machine D6 admet un calendrier supporté dont les erreurs aux actions nulles sont label par label inférieures ou égales aux siennes. Tous les succès calendaires sont au moins 1−son erreur maximale originale. Le calendrier donne un vrai tenseur naturel de masse16q+10 ; réciproquement tout tenseur de ce domaine est réalisé par une bijection entre labels et cellules avec leurs multiplicités.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_020/verification.json) valide **213 modules et 1157 déclarations auditées, dont 32 nouveaux théorèmes**, en deux lots bornés (375.425 s et 485.603 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 307 entrées du jalon019 et les 4976 fichiers historiques protégés sont conservés. Vingt-trois jalons formels ; toujours 262 affirmations scientifiques.

**La formule spectrale et le transport contrôlé restent ouverts.** La domination prouvée ici concerne les actions constantes, en particulier nulles ; elle n’affirme pas encore une domination pour toutes les politiques. Restent atteinte spectrale sur supports singuliers, transport causal des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

Tentatives archivées : 18, dont 6 échecs ; maximum 13.552s. Sources et journaux des échecs conservés : orientation des égalités de transcript, ordre de sommation des observations et états, instances de section inutilisées, tactique après fermeture du but et lemme conditionnel déprécié. Aucun lancement dépendant avant validation propre de sa dépendance dans ce jalon. Les placeholders éventuels d’un journal échoué ne sont pas des preuves acceptées. Vingt-huit générateurs et neuf dépendances figées contrôlés. Un processus Lean à la fois, deux threads, timeout540s par compilation ; chaque lot sous590s, durée cumulée supérieure possible à dix minutes. Revue de l’auteur, aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

Commandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_causal_normal_form.py`, puis `--resume validation_020 3db4e435958ca78815ac15fe66397fa96425c5faa3ccc19bfa8beec2fd400ff7`.

## Jalon : optimalité spectrale des calendriers et minoration causale

**La valeur spectrale des calendriers est compilée, supports singuliers inclus.** Pour tout ensemble fini non vide de labels et trois fonctions de blocs dans Fin16, A compte exactement leurs intersections avec multiplicité. Une même famille de vraies lois normalisées, supportées sur chaque bloc occupé, garantit à chaque label un produit de poids au moins ν(A)⁻³. Toute autre famille normalisée a au moins un label dont le produit est au plus ν(A)⁻³. La norme est le vrai maximum sur trois profils indépendants non négatifs de somme des cubes1, coordonnées nulles comprises.

La borne nécessaire utilise une identité AM–GM cubique et la normalisation des lignes, sans hypothèse de support. Pour l’atteinte, une variation additive et sa normalisation cubique donnent une condition nécessaire valable au bord. La positivité et les équations de stationnarité de chaque vrai maximiseur d’un tenseur strictement positif sont démontrées. Les poids d’incidence proposés sont complétés en lois sans diminuer les poids utiles. La régularisation positive rationnelle, la compacité des lignes et la continuité de la vraie norme traitent ensuite cellules nulles, supports disjoints, blocs vides et arêtes parallèles. Aucun label ni état supplémentaire n’est introduit.

Tout tenseur entier D6 est ainsi réalisé spectralement, pour tout q naturel, y compris0. Depuis les vrais transcripts aux actions nulles, Lean prouve également **1−M_q⁻³≤d6WorstCaseError(q,M)** pour toute machine, puis **1−M_q⁻³≤ε_q** pour le minimax original. Ce sont des minorations opérationnelles ; l’égalité n’est pas encore conclue.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_021/verification.json) valide **225 modules et1214déclarations auditées, dont57nouveaux théorèmes**, en deux lots bornés (384.542 s et 521.319 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les322entrées du jalon020 et les4976fichiers historiques protégés sont conservés. Vingt-quatre jalons formels ; toujours262affirmations scientifiques.

**Restent le transport contrôlé des actions et l’inégalité opérationnelle opposée**, nécessaires à ε_q=1−M_q⁻³ et à l’interprétation causale des limites inverses cubiques. Dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques restent également ouverts. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

Tentatives archivées : 23, dont 8 échecs ; maximum 14.960s. Les instantanés, commandes, paramètres et journaux des échecs sont conservés : inférence des exposants et fonctions de somme, sélection conditionnelle des cellules, orientation des facteurs et des limites, hypothèses de section inutiles, lemmes dépréciés et tactiques après fermeture. Les dépendances n’ont été utilisées qu’après compilation propre. Les objets des tentatives échouées ou avec avertissement ne sont pas acceptés comme jalons. Vingt-neuf générateurs et neuf dépendances figées contrôlés. Un processus Lean à la fois, deux threads, timeout540s par compilation ; chaque lot de rejeu sous590s. Revue de l’auteur uniquement, aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

Commandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_causal_spectral.py`, puis `--resume validation_021 78e9e1189dbab4f195072b446272835ac70645360911dc797e84d21ab1f6bc1c`.

## Jalon : minimax causal D6 atteint et limites opérationnelles

**Le minimax causal original est identifié et atteint pour tout q naturel, y compris 0 : ε_q=1−M_q⁻³.** Une machine commune est construite à partir d’un vrai minimiseur entier et d’un calendrier spectral optimal. L’encodeur lit le label une fois ; les trois noyaux reçoivent seulement temps externe, état courant et action. Ils tirent une proposition z, émettent z+a modulo 16q+10, puis mettent à jour l’état à partir de z. Toute mémoire persistante reste dans Fin16.

L’identité du transcript complet est compilée sous chaque table déterministe adaptative : l’injectivité de la réponse impose trois propositions égales au label pour le transcript idéal, dont la probabilité est exactement le produit des poids d’incidence. La réduction des testeurs déjà compilée donne la majoration du vrai supremum comportemental. Elle rejoint la minoration du jalon021 ; un choix de machine optimale, indépendant des préparations et testeurs, atteint l’infimum.

Le supremum sur toutes les préparations mélangées et son minimax sont égaux aux versions ponctuelles originales. Une même machine optimale garantit la borne pour toutes les politiques comportementales, tous les espaces de graine privés indépendants finis ou probabilisés à fibres de tables mesurables, et tous les mélanges de préparations. Aucune graine partagée avec le simulateur n’est introduite.

Le succès s_q est défini par 1−ε_q, puis prouvé égal à M_q⁻³. Il est strictement positif et q³s_q→1 sur tous les q. Les déficits relatif q⁴(1−s_q/λ_q⁻³) et absolu q⁷(λ_q⁻³−s_q) tendent vers 3γ·pencilEnergy(θ) sur toute la classe q≡7 mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun et toutes les suites divergentes finalement dans la classe sont couverts. λ_q⁻³ reste une référence tensorielle ; aucun modèle causal relaxé distinct n’est affirmé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_022/verification.json) valide **233 modules et 1252 déclarations auditées, dont 38 nouveaux théorèmes**, en deux lots bornés (382.808 s et 545.030 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 341 entrées du jalon021 et les 4976 fichiers historiques protégés sont conservés. Vingt-cinq jalons formels ; toujours 262 affirmations scientifiques.

**L’objectif intégral reste actif.** Le raccord causal D6 est clos ; restent dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et formalisation exhaustive des affirmations historiques, notamment formats IG généraux, autres nombres de tours/états, exigences pondérées et anciennes conjectures réfutées. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite de degré six restent compilés. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

Tentatives archivées : 11, dont 2 échecs ; maximum 3.172s. Les instantanés, commandes, paramètres et journaux des échecs sont conservés : inférence du type dépendant dans Fin.snoc et fermeture définitionnelle de la loi de transcript, avec nettoyage des simp non utilisés. Les dépendances n’ont été utilisées qu’après compilation propre. Les objets des tentatives échouées ou avec avertissement ne sont pas acceptés comme jalons. Trente générateurs et neuf dépendances figées contrôlés. Un processus Lean à la fois, deux threads, timeout540s par compilation ; chaque lot de rejeu sous590s. Revue de l’auteur uniquement, aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.

Commandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_causal_transport.py`, puis `--resume validation_022 591dedc0bba54f9a7c764a45038641c70d4ddf30972a503010f44a160700ddde`.

## Lean : vraies dérivées, hessienne et limite du Laplacien — 13 octobre 2026

**Les vraies dérivées de Fréchet d’ordres un, deux et trois du fonctionnel probabiliste sont compilées sur l’ouvert positif.** Le raccord p=x³ identifie exactement son maximum sur trois simplexes fermés à la vraie norme tensorielle, coordonnées nulles incluses. Les tableaux dérivés sont identifiés aux itérées réelles de fderiv par égalités locales, pas seulement définis par leurs coefficients attendus.

Le monôme d’exposants 1/3 possède la formule hessienne négative en trois différences et les coefficients troisièmes 10/27, −2/27 et 1/27. Pour A≥0, a>0 et a≤p_ri≤1, les normes opératorielles sont majorées par **2·masse(A)/a²** et **10·masse(A)/a³** ; pour la masse 16q+10, les bornes sont explicites en q. Aucun support connexe ni cellule strictement positive n’est requis. Les identités de dérivation elles-mêmes admettent des tenseurs réels signés.

La hessienne normalisée converge en norme opératorielle sous convergence cellulaire de A/q et convergence du point probabiliste vers1/16. Au point uniforme, sa forme bilinéaire vaut **−16/9·bilinear(B,z,w)=−16/9·dot(laplace B z,w)**. Le point scalaire de référence effectivement construit converge vers l’uniforme et reste dans [1/32,1] pour q≥6. Le raccord vaut le long de tout paramètre naturel divergent et de toute limite de couches, singulière comprise, sans positivité des cellules limites.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_023/verification.json) valide **244 modules et 1335 déclarations auditées, dont 83 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente et un générateurs, neuf dépendances épinglées, 372 entrées gelées ; les 356 entrées022 et 4976 fichiers historiques sont conservés. Vingt-six jalons formels ; toujours 262 affirmations scientifiques.

**Restent le gradient résiduel en coordonnées, les coefficients matriciels détaillés et le reste de Taylor sur les segments réellement admissibles**, puis les conséquences arithmétiques/de rigidité et le rattrapage historique intégral, notamment les formats généraux hors D6. La courbure au bord reste prouvée par AM–GM ; aucune dérivabilité aux coordonnées nulles n’est affirmée. Objectif intégral actif ; nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

Tentatives archivées :22, dont10échecs, maximum219.970s. Sources, commandes et journaux conservés, notamment types de projections, profondeur des espaces de dérivées, sommes d’opérateurs, fusion de couches et évaluation des limites. Revue de l’auteur uniquement. Aucun réseau, sous-agent, commit ou publication.

## Lean : gradient résiduel et matrice hessienne en coordonnées — 13 octobre 2026

**Le gradient résiduel et la matrice de la vraie hessienne sont compilés dans les 48 coordonnées probabilistes.** La base, son expansion et le raccord du vrai gradient aux marges pondérées sont démontrés pour tout tenseur réel et toute amplitude strictement positive. Sous support central, marges totales q+highIndicator, t≥1 et stationnarité scalaire explicites, le gradient est la somme de scalarQuotient(q,t)/3 et du résidu (1−t)t^(1−3σ)δ/3 ; l’exposant est entier et peut valoir −2. Au point scalaire construit pour q≥6, cette constante vaut λ_q/3. La constante s’annule sur toute direction centrée séparément dans chaque mode.

Les dérivées d’une cellule jusqu’à l’ordre trois s’annulent dès qu’une coordonnée différentiée en est absente. Les formules premières et secondes sont explicites ; deux coordonnées distinctes d’un même mode donnent un coefficient hessien nul sur tout l’ouvert positif. Au point uniforme, la diagonale vaut −32/9 fois la marge totale, les coefficients entre modes valent 16/9 fois la marge des deux sommets, et la diagonale d’un couplage faisable vaut −32/9. Les identités acceptent des poids réels signés.

Les coefficients hessiens normalisés convergent au point de référence construit le long de tout paramètre naturel divergent sous convergence cellulaire normalisée, limites singulières comprises. Sous support central et marges éventuellement exacts et convergence des erreurs de première couche vers δ, le vrai gradient résiduel multiplié par q converge vers **−15δ/128**. Ces hypothèses sont distinctes de celles des seules limites hessiennes.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_024/verification.json) valide **250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-deux générateurs, neuf dépendances épinglées et 383 entrées gelées ; les 372 entrées du jalon023 et 4976 fichiers historiques sont conservés. Vingt-sept jalons formels ; toujours 262 affirmations scientifiques.

**Taylor sur les segments réellement admissibles reste ouvert**, ainsi que les conséquences arithmétiques/de rigidité et le rattrapage historique intégral hors D6. Les dérivées sont prises dans l’ouvert positif ; la courbure globale au bord conserve sa preuve AM–GM. Objectif intégral actif, nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

Tentatives archivées : 24, dont 16 échecs, maximum 23.565 s. Sources, commandes et journaux conservés, notamment types de projections, profondeur des espaces de dérivées, sommes d’opérateurs, fusion de couches et évaluation des limites. Revue de l’auteur uniquement. Aucun réseau, sous-agent, commit ou publication.

## Lean : Taylor sur les segments admissibles et raccord énergétique réel — 13 octobre 2026

**Taylor est compilé pour le vrai fonctionnel probabiliste sur les segments réellement admissibles.** La régularité de tout ordre sur l’ouvert positif, les trois dérivées scalaires et le reste de Lagrange avec facteur 1/6 sont démontrés. Pour A≥0, a>0 et deux extrémités dans [a,1], le vrai reste d’ordre deux satisfait |R|≤5·masse(A)·‖d‖³/(3a³). Les trois normalisations et les bornes coordonnées sont conservées sur tout le segment.

Les essais p*+q⁻²h, h fixe centré par mode, appartiennent finalement aux simplexes avec coordonnées dans [1/64,1] ; leur distance exacte est q⁻²‖h‖. Sous couches non négatives centrales, marges totales exactes q+highIndicator, erreurs de première couche bornées par R≥0 et minorant κq sur chaque cellule centrale, κ>0 fixé, les vrais maximiseurs entrent finalement dans le même intérieur et leur distance à p* est majorée par √K/q². Le seuil est déduit de la localisation globale ; aucune intériorité du maximiseur n’est supposée.

Sous masse 16q+10, intérieur commun et déplacement O(q⁻²), **q³R→0** le long de tout paramètre naturel divergent. Les vrais maximiseurs et les essais ont chacun leur corollaire. Pour les essais, sous couches éventuellement non négatives et centrales, marges exactes, convergence des erreurs vers δ et des cellules normalisées vers C, le gain du vrai fonctionnel multiplié par q³ tend vers **−15·dot(δ,h)/128−8·quadratic(C,h)/9**. Pour h=−135u/2048, u centré par mode, cette limite est **γ·objective(C,δ,u)**, γ=2025/524288. Les limites singulières ou non connexes sont admises ; le minorant strict des cellules centrales appartient uniquement au résultat de localisation des maximiseurs.

La [validation gelée](../../experiments/lean_global_20261012/validation_025/verification.json) couvre **261 modules et 1417 déclarations auditées, dont 46 nouveaux théorèmes**. Les 250modules du certificat 024 sont conservés avec leurs sources, journaux et empreintes d’artefacts ; les 11 nouveaux modules sont recompilés dans le rejeu de cette extension. Les artefacts compilés des 261 modules sont archivés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-trois générateurs, neuf dépendances épinglées,399 entrées gelées ;383 entrées antérieures et 4976 fichiers historiques conservés. Vingt-huit jalons formels ; 262 affirmations scientifiques inchangées.

**Les douze obligations D6 de calcul différentiel de la liste sont désormais compilées.** L’objectif intégral reste actif : les formats IG généraux, autres nombres de tours/états, exigences pondérées, conversion des anciennes normalisations, conséquences arithmétiques/de rigidité et contre-exemples historiques restent à formaliser dans leurs signatures complètes. Aucune dérivée aux coordonnées probabilistes nulles n’est affirmée ; la courbure globale au bord conserve sa preuve AM–GM. Nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

Tentatives archivées : 21, dont 7 échecs ; maximum 377.170 s. Les essais avec avertissement sont aussi conservés. Revue de l’auteur uniquement. Aucun réseau, sous-agent, commit ou publication.

## Lean : fondations PB générales et premières conséquences arithmétiques — 13 octobre 2026

**Les fondations PB sont compilées pour des types finis arbitraires de modes, labels, catégories et couches.** Les vrais suprema/infima EReal, la convexité, l’homogénéité, les mélanges effectifs, la descente entière terminante, les invariants, la dilation, la réplication, la réalisation des populations et le quotient des blocs sont démontrés. L’égalité des énergies de populations et étiquetées inclut +∞ et les catégories absentes. Le raccord aux potentiels centrés exige explicitement des modes/labels non vides, des charges centrées, des marges totales unitaires et horizon≥cardMode. Le minimum est atteint sous modes non vides et faisabilité non vide ; sa finitude n’est pas supposée. Comptes canoniques, somme quadratique et pentes IG sont dérivés avec leurs cas dégénérés.

**PB général complet reste ouvert.** Il faut encore assembler le retour au profil canonique et sa réalisation CP éventuelle pour tous m,T,r. Les 19 premières conséquences arithmétiques compilées établissent l’irrationalité de la valeur de degré six, le degré des corps qu’elle engendre et la séparation du vrai écart normalisé à tout rationnel fixé. Les divisibilités des corps contenant la valeur supposent explicitement son appartenance et la dimension finie ; l’appartenance depuis les cellules d’un couplage optimal, la borne uniforme de hauteur et les conséquences Presburger restent ouvertes.

Le [certificat](../../experiments/lean_global_20261012/validation_026/verification.json) couvre **289 modules et 1688 déclarations auditées, dont 271 nouveaux théorèmes**. Les 261 modules de025 sont conservés avec sources, journaux et objets certifiés ; les 28 nouveaux modules sont fraîchement recompilés. Aucun avertissement, sorry, admit ou nouvel axiome. Neuf dépendances épinglées, 34 générateurs et 433 entrées gelées ; 399 entrées antérieures et 4976 fichiers historiques protégés sont conservés. Le registre garde 262 affirmations scientifiques et atteint 29 jalons formels. Trois contributeurs internes ont construit/relu des fichiers distincts.

Le manuscrit **0.3-local** et son PDF WSL de 23 pages présentent la carte formelle jusqu’à026 et les obligations encore analytiques. La version0.2 est conservée. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

Préférence utilisateur pour les prochains sous-agents : Sol, effort Max. La restauration du compilateur WSL et de ses ressources publiques est distincte du rejeu Lean intégralement hors ligne ; aucun manuscrit n’a été transmis à un service externe.

## Lean : minimum PB général et réalisabilité CP — 13 octobre 2026

**Le minimum PB général sur chaque classe CP admissible non vide est maintenant formalisé et compilé.** Pour m,T≥2 et 0<r<m, tout profil éventuellement CP est réalisé à un indice assez grand, q≥2mT. Le retour construit une population rationnelle équilibrée, efface ses dénominateurs, équilibre les blocs du même clone et revient exactement aux m labels. Le quotient est identifié au même profil canonique dans toute la classe ; sa réalisabilité CP éventuelle, son minimum global et la somme quadratique historique N0 sont déduits. Les périodes sont positives, les résidus valides et les produits pente×période entiers ; une vraie graine CP assez grande témoigne de la non-vacuité de la classe. Aucun classement des optima à petit q n'est affirmé.

Le support IG, ses marges et leur invariance par permutation sont explicites. Les charges centrées et la normalisation sont démontrées pour les profils concernés ; le raccord au dual physique utilise horizon=T. Un vrai couplage faisable et minimisant est construit. Les comparaisons concernent les vrais infima/suprema EReal, y compris +∞ ; aucune unicité ni finitude générale du minimum n'est ajoutée. La dilation est uniquement une comparaison mathématique, sans mémoire opérationnelle supplémentaire. FCL-140 reçoit cette correspondance compilée ; les résultats spectraux/opérationnels généraux hors D6, les conséquences NP53 complètes et le rattrapage historique restent ouverts.

Le [certificat](validation_028/verification.json) couvre **310 modules et 1864 déclarations auditées, dont 176 nouveaux théorèmes**. Les 289 modules de026 et ses 433 entrées sont conservés ; 21 nouveaux modules sont fraîchement recompilés, avec 35 générateurs, 9 dépendances épinglées et 466 entrées gelées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome. Les 4976 fichiers historiques protégés et les manuscrits0.2/0.3 sont conservés. Rejeu local hors ligne : 73.506s. Sous-agents Sol, effort Max.

Le manuscrit **0.4-local**, PDF WSL de 24 pages, synchronise la nouvelle carte des preuves. Les tentatives CP initiales sans snapshot source sont signalées explicitement ; leurs journaux sont conservés, sans empreinte source reconstituée. Les versions finales sont archivées et fraîchement rejouées. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : corps des optima, noyau spectral général et contre-exemples — 13 octobre 2026

**Les corps des couplages optimaux D6 sont désormais raccordés dans Lean à leur énergie de degré six.** Pour tout profil éventuellement CP sur une classe résiduelle non vide et tout couplage physiquement faisable dont la vraie énergie est E*, Lean extrait une graine CP assez grande, dérive la rationalité et le centrage des charges, puis une solution stationnaire même si le Laplacien est singulier. Le corps des 4096 cellules spatiales contient ℚ(E*), au moins une cellule est irrationnelle et, si toutes sont algébriques, son degré est divisible par 6. L’égalité énergétique optimale est explicite ; ni appartenance au corps, ni inversibilité ou symétrie ne sont supposées. Le dernier wrapper utilise l’algébricité des cellules spatiales, exactement comme le manuscrit. Le degré minimal du corps du témoin particulier reste ouvert.

Le vrai supremum tensoriel à m états et T modes indépendants, ses faces et le changement probabilités/amplitudes sont compilés. Un candidat réel GH est construit à partir de tenseurs naturels CP et sa norme est identifiée sous stationnarité positive explicite. Existence de cette racine, réduction du minimum général, FCL-071/072 et raccord opérationnel général restent ouverts. PB général reste clos dans la portée précise de G028 : même canonique éventuellement CP, minimum sur toute classe admissible non vide, sans classification à petit q.

Deux contre-exemples historiques sont compilés : FCL-083, variance globalement minimale 4/25 mais équation propre perdue et vraie énergie EReal strictement supérieure au test de Rayleigh ; FCL-135, témoin équilibré éventuellement CP sur q≡29mod42 dont l’orbitope complet exclut tout profil CP de norme N0. Pour 083, la comparaison avant/après échange demeure distincte du noyau compilé. Des lemmes de rigidité déduisent une orientation fixe depuis un vrai rayon affine proche ; une séparation uniforme de E* en den(x)^−6 est prouvée. Le liminf strict des incréments fixes, la borne de hauteur des vraies énergies, la constante explicite et Presburger restent ouverts : FCL-220 n’est que partiellement formalisé, FCL-221 reste ouvert.

Le [certificat](validation_029/verification.json) couvre **322modules et2020déclarations publiques auditées, dont156nouveaux théorèmes**. Les 310 objets et 466 entrées de G028 sont conservés ; les12nouveaux modules sont fraîchement recompilés en83.043s, avec 36 générateurs et 9 dépendances épinglées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les versions 0.2/0.3/0.4 sont préservés ; 109 tentatives de développement, échecs inclus, ont sources, journaux et métadonnées exacts. Le générateur dynamique historique est vérifié sur son instantané G028. Quatre contre-revues, sous-agents Sol Max sans Ultra.

Le manuscrit **0.5-local** et son PDF WSL de 25 pages synchronisent cette frontière. Le registre garde 262 affirmations scientifiques et atteint 31 jalons formels. Aucune nouvelle source primaire extérieure n’a été auditée ; antériorité non établie. Objectif intégral encore inachevé ; tout local, sans commit ni publication.

## Lean : valeur exacte du minimum GH général à tout q positif — 13 octobre 2026

**La valeur du vrai minimum relaxé GH est maintenant compilée pour tous m,T≥2, q≥1 et 0<r<m.** Le domaine contient tous les tenseurs réels non négatifs de masse n=mq+r dont les marges à un indice sont naturelles. Le minimum de la vraie norme multilinéaire sur T profils indépendants non négatifs de norme lT unitaire, bords inclus, est égal au supremum sur z>0 du quotient (a z^k+b z^(k+1))/((m−r)+r z^T). Les paramètres sont exacts : H=r(q+1), k=⌊TH/n⌋, b=TH modulo n, a=n−b. Le cas b=0 et les indices k=0,T−1 sont inclus. La racine z>1 est construite à partir de F(1)=T(m−r)r>0 ; son existence n’est pas une prémisse du théorème final. L’unicité du maximiseur scalaire est aussi compilée, après dérivation réelle de la condition stationnaire.

Un vrai candidat est produit par réalisation CP naturelle puis division par une échelle positive. Ses marges sont exactement q/q+1 et sa norme égale le quotient. La borne inférieure compare tous les concurrents réels à marges entières, sans supposer équilibre, support, symétrie ou connexité : elle choisit r marges de somme≥r(q+1) séparément dans chaque mode puis applique la sécante entière. La compacité du domaine, la continuité de la vraie norme, l’atteinte du vrai infimum, les permutations indépendantes, les mélanges contractants et une descente finie vers un minimiseur équilibré sont aussi compilés.

**FCL-061 reste partiellement formalisé** : la valeur exacte et l’atteinte sont établies ; la nécessité de toutes les conditions de couche pour TOUS les minimiseurs reste ouverte. Existence d’un minimiseur équilibré ne signifie pas équilibre de chaque minimiseur. GH.5 entier, FCL-071/072, limites IG et raccord causal généraux, exigences pondérées et anciennes normalisations restent dans l’objectif. PB général conserve sa portée G028 ; NP53.1 et les contre-exemples du jalon G029 sont préservés. Incréments fixes, hauteur et Presburger complets restent ouverts.

Le [certificat](validation_030/verification.json) couvre **331 modules et 2105 déclarations publiques auditées**, dont 85 nouveaux théorèmes. Les 322 objets et 496 entrées G029 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 37 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.5 sont préservés ; les sources, journaux et paramètres de chaque essai, y compris les échecs, sont archivés. Les sous-agents utilisent Sol, effort Max, jamais Ultra.

Le manuscrit **0.6-local**, PDF WSL de 25 pages, actualise la carte de couverture sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre reste à 262 affirmations et atteint 32 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : classification de tous les minimiseurs GH généraux — 13 octobre 2026

**Tous les minimiseurs de la relaxation GH générale sont maintenant caractérisés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, un tenseur réel non négatif de masse n=mq+r à marges naturelles minimise la vraie norme multilinéaire si et seulement s'il possède le profil GH à deux couches. Les groupes hauts, de cardinal r, sont indépendants dans chaque mode. Toutes les marges individuelles valent q/q+1 ; le support est dans les couches k et k+1, de masses a et b ; leurs quatre degrés sont constants et égaux à (T−k)a/(T(m−r)), (T−k−1)b/(T(m−r)), ka/(Tr) et (k+1)b/(Tr). Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Les cas b=0, k=0 et k=T−1 sont inclus.

La nécessité part d'un minimiseur arbitraire du vrai domaine. La sélection des groupes hauts et l'égalité de la sécante entière imposent leurs sommes exactes et le support ; un test strictement positif atteint alors la vraie norme. La stationnarité des mT coordonnées indépendantes, démontrée par variation normalisée, les bornes q<λ<q+1 et l'intégralité des marges imposent l'équilibre individuel. Le double comptage ferme les quatre formules de degrés. La réciproque donne une vraie minimalité globale. Aucun équilibre, support, symétrie, connexité ou stationnarité n'est supposé au départ ; des cellules nulles sont admises. Aucune stationnarité d'un maximiseur arbitraire situé au bord n'est revendiquée.

**FCL-061 est formalisé dans son domaine tensoriel précis**, avec valeur et unique maximum scalaire G030 puis classification complète G031. Le domaine des cellules entières est distinct : FCL-062/GH.5, FCL-071/072, les limites IG et le raccord causal généraux restent ouverts. PB/FCL-140 demeure clos dans la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. NP53.1 et les contre-exemples G029 sont préservés ; rayons entiers complets, hauteur, Presburger, corps minimal du témoin et correspondance historique exhaustive restent dans l'objectif.

Le [certificat](validation_031/verification.json) couvre **340 modules et 2162 déclarations publiques auditées**, dont 57 nouvelles. Les 331 objets et 526 entrées G030 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 38 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.6 sont préservés ; les 33 essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 43.307s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.7-local**, PDF WSL de 26 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 33 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : critère entier GH.5 et écart strict — 13 octobre 2026

**Le critère entier GH.5 et l'écart strict sont maintenant compilés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, le vrai minimum sur tous les tenseurs naturels de masse n=mq+r égale le minimum relaxé λ si et seulement si T*r divise k*a et T*(m−r) divise (T−k)*a. Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Quand une condition échoue, le vrai minimum entier est strictement supérieur à λ. Les cas b=0, k=0 et k=T−1 sont inclus ; aucune balance, symétrie, connexité ou restriction de support n'est imposée au domaine entier initial.

La nécessité applique la classification G031 au cast réel d'un tenseur naturel qui atteint λ, puis utilise l'intégralité des degrés de la couche k. La suffisance transforme les deux divisibilités en données de degrés entiers et réalise de vraies couches naturelles CP avec leurs masses, supports et marges exacts. Le tenseur somme satisfait le profil GH et atteint donc λ. Le domaine naturel complet est fini et non vide ; son vrai minimum est atteint. Cette finitude et la non-atteinte de λ donnent l'écart strict, sans grille ni solveur flottant. La norme reste le vrai supremum sur T vecteurs indépendants non négatifs de norme lT unitaire, bords inclus.

Les conditions de la couche supérieure sont déduites des deux premières. Pour m=2,r=1, Lean prouve aussi l'équivalence avec T divisant n*k*(k+1), sur les vrais paramètres finis et tout q≥1.

**FCL-062 reste partiellement formalisé** : le critère tensoriel GH.5, la réalisation naturelle et l'écart strict sont compilés ; le transducteur général et le succès robuste λ^(−T) restent ouverts. FCL-061 demeure clos dans sa portée G030/G031. PB/FCL-140 conserve la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. FCL-071/072, les limites IG et le raccord causal généraux, les rayons entiers complets, la hauteur, Presburger, le corps minimal du témoin et la correspondance historique exhaustive restent dans l'objectif.

Le [certificat](validation_032/verification.json) couvre **345 modules et 2181 déclarations publiques auditées**, dont 19 nouvelles. Les 340 objets et 554 entrées G031 sont conservés ; 5 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 39 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.7 sont préservés ; tous les essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 44.393s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.8-local**, PDF WSL de 27 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 34 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.
