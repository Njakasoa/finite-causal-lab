# finite-causal-lab

## Profils D6 : CP canonique et composants PB/asymptotiques — 12 octobre 2026

Le [compagnon Lean 0.3](formal/degree_six/README.md) relie le certificat de degré six à une réalisation entière du même profil pour **tout q≥97, q≡7mod45**, par graine et incrément exacts. Les comparaisons par mélanges/permutations, la convexité des populations, leur dilation, la borne F≥‖δ‖²/3, la régularisation des faces singulières, la normalisation Γ et le raccord scalaire sont compilés. Le raccord de Taylor et l’union des soixante résidus ont des théorèmes aux hypothèses explicites.

Le [rejeu complet](experiments/lean_profiles_20261012/validation_001/verification.json) passe en328,351s :29modules,214déclarations auditées dont84nouvelles, sans avertissement,sorry ni axiome ajouté.

**Jalon partiel : PB global, CP pour tout profil et la limite des normes spectrales ne sont pas encore formalisés.** Il reste à prouver l’agrégation, la réplication et le retour des clones à seize étiquettes, puis les estimations et extractions analytiques. Les nouvelles preuves n’assument pas ces conclusions sous forme d’axiomes. Voir [portée et suite précise](experiments/lean_profiles_20261012/session.md). Manuscrit et PDF inchangés; tout reste local, priorité historique non établie.

## Couplage D6 : faisabilité et optimalité formalisées — 12 octobre 2026

Le [compagnon Lean](formal/degree_six/README.md) prouve maintenant la positivité des quatorze masses, les 96 marges étiquetées, le centrage du potentiel, la stationnarité et le minimum atteint de l’énergie, de degré six, **à profil D6 fixé**. La comparaison quantifie sur tous les couplages admissibles, sans symétrie ni inversibilité supposée, avec valeurs étendues pour les faces singulières. Hypothèses et frontière sont explicites. Le [rejeu intégral](experiments/lean_coupling_20261012/validation_001/verification.json) passe en 269,699 s : 17 modules recompilés, 130 déclarations auditées, sans avertissement, `sorry` ni axiome ajouté. PB entre profils, CP, IG et raccord asymptotique restent à formaliser. Sources Lean algébriques, manuscrit et PDF historiques préservés. Tout reste local; priorité historique non établie.

## Certificat algébrique D6 formalisé dans Lean — 12 octobre 2026

Le [projet Lean local](formal/degree_six/README.md) vérifie désormais l’existence et l’unicité de la racine réelle isolée, l’irréductibilité sur ℚ des polynômes de θ et de E, le raccord exact à E=bᵀP(θ)⁻¹b et les degrés six de θ, E et C=2025E/524288. Les hypothèses et la frontière de la formalisation sont explicites. Lean 4.34.1 et Mathlib sont figés; le [rejeu intégral](experiments/lean_degree_six_20261012/validation_001/verification.json) passe en 130,837 s, neuf modules, 63 déclarations auditées, sans `sorry` ni axiome ajouté. Optimalité du couplage et raccord asymptotique IG/CP/PB restent à formaliser. Priorité historique non établie. Tout reste local.


## PDF du manuscrit généré sous WSL — 12 octobre 2026

Le [PDF local du manuscrit D6](manuscripts/degree_six/main.pdf), version0.2, est disponible: **20 pages**, compilées avec Tectonic0.17.0 sous WSL2. Les seules corrections du source sont typographiques; références résolues, aucun caractère manquant. Journaux, paramètres et empreintes: [compilation WSL](experiments/manuscript_pdf_wsl_20261012/). Le prochain jalon reste la relecture indépendante et l’approfondissement bibliographique. Aucune publication ni formalisation logique ajoutée.

## Manuscrit D6 version 0.2 — preuves détaillées, 12 octobre 2026

Le [manuscrit local](manuscripts/degree_six/README.md) intègre maintenant les preuves de stabilité et de courbure: asymptotique scalaire, estimation globale jusqu’au bord des simplexes, construction entière donnant le majorant en q⁻³, structure de tous les tenseurs proches et identification variationnelle, avec traitement des faces singulières. La [revue de chaîne analytique](manuscripts/degree_six/proof_review.md) précise chaque obligation et ses limites. Ces preuves se lisent dans le manuscrit sans consulter les notes locales.

Les constantes et la construction entière sont contrôlées exactement sur les 2 700 résidus d’une période. Les données D6 et les artefacts historiques restent conservés; aucune nouvelle affirmation mathématique n’est ajoutée. L’audit ciblé de quinze textes, ses huit lacunes et la priorité historique non établie restent inchangés. Prochain jalon: relecture scientifique indépendante de l’ensemble et approfondissement bibliographique. Compilation PDF toujours indisponible dans cet environnement. Tout reste local.

## Premier manuscrit local — 12 octobre 2026

La priorité choisie est désormais le [manuscrit de degré six](manuscripts/degree_six/README.md), version 0.1 : résultat D6, certificat explicite, limite IG/CP/PB et conséquences arithmétiques NP53. L’[audit primaire](manuscripts/degree_six/prior_art_audit.md) compare quinze textes sur des passages ciblés; huit dossiers partiels ou non vérifiés restent signalés. Priorité historique non établie. Les replays exacts D6 et NP53 passent. Le PDF ne peut pas encore être compilé dans l’environnement actuel; le source LaTeX est conservé.

Prochain jalon : développer et relire les estimations de stabilité et de courbure, aujourd’hui condensées dans le manuscrit, puis approfondir les lacunes d’antériorité. Les pistes164/165 et les136supports ouverts restent conservées; elles ne conditionnent pas D6. Tout reste local, sans publication.


## Historique de reprise avant le choix du manuscrit

Reprise du 12 octobre : round79 validé et contrôlé de nouveau. Prochain
objectif proposé et critères : [suite80](reports/round80_next_steps.md).

## Jalon79 — degré local≤6 et rattrapage Claude

R79/FCL-262 borne à6 le degré d’un corps réel commun aux contrastes,
potentiel physique, masses et énergie d’une selle complète à profilCP fixé
sur les quatre cartes douces113/161/164/165. Les duaux complets peuvent
être choisis dans ce corps. Le circuit doux réduit la stationnarité de5à4
dimensions ; sa composante normale reconstruit la masse douce sans division
par zéro. Le cas plat est exclu sous hard1000strict. Quatre identités, six
motifs durs et24compressions passent en Fraction ; contre-revue favorable.
Les bords et singletons sont conservés. Aucune nouvelle selle ni exclusion,
aucun alignement ajouté à164/165, aucune borne universelle6 annoncés.

L’audit des consultations retrouve seulement deux autorisations manquées,
68 et74, désormais reçues explicitement.74 a terminé en502.310s ; sa
contre-revue corrige deux erreurs, sur l’implication PB déjà démontrée75
et sur les bornes de contraste saturées.68 a terminé en1042.535s sans prouver sa cible ;
les deux modèles servis sont confirmés et seuls les prompts historiques
autorisés ont été transmis. Aucun autre accord précis manqué identifié. L’ancien échec56
portait sur une exposition déjà résolue parEF56 ; aucune relance obsolète.
ClaudeOpus5.5HighviaWSL,timeout3600s ; agentsSol6.1Max.

Borne universelle32 et degré maximal d’instance certifié6 inchangés ;
136supports indépendants restent non fermés. Priorité historique,
formalisation compilée et percée majeure externe non établies. Objectif
majeur actif. Rejeu79 terminé PASS : trois contrôles hors ligne.
Reprise du 12 octobre confirmée ; voir experiments/round79/session_terminal.md.
Voir reports/round79_review.md et reports/round79_claude_recovery.md.


## Jalon78 — dix-huit supports indépendants exclus et raccord D6→113+

IC78/FCL-261 exclut18supports doux indépendants :
16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151.
Toutes leurs phases physiques SC51 et les deux signes sont couverts sous
IG/CP/PB,T3,k1,huit populations positives,c,h>0,hard1000strict et exposition
des supports entiers, même à masse nulle. Restent136des154supports.
Les plafonds l,r<3K sont prouvés par des identités Farkas rationnelles ;
51domaines entiers finis sont donc exhaustifs.159pinceaux et275points de bord
sont contrôlés exactement,43singletons conservés.16/17 ont aussi une preuve
analytique par les seules marges douces.214sur664obligations sont exclues.

FCL-259 corrige le suivi récent : D6/52 réalise déjà113+ avec14masses positives,
14égalités et14écarts stricts. Le degré6 était établi au tour52 ; ce tour
raccorde son indice et prouve l’obstruction à une selle en corps de degré≤2.
Son complément a soft161 mais hard1110 : il ne réalise pas161/hard1000.
Les cartes113,161,164,165 restent non exclues ; parmi leurs7obligations
signées,113+ est réalisée et optimale,6n’ont pas ce raccord connu.
Compatibilité avec H0∪H1 ne signifie pas alignement forcé, notamment164/165.
Les formulations historiques77 plus fortes sont rectifiées ici ; leurs
artefacts gelés restent conservés.

SG78/FCL-260 prouve la connexion avec des populations nulles sur les seules
catégories présentes, sansCP sur cette frontière. La dimension physique est
N−3 ; aucune matrice5 positive n’est annoncée siN<8.80motifs et1840coupures
sont reconstruits indépendamment. Combiné avecSG77, ce résultat couvre la
régularité de la branche canoniqueCP non négative pourc,h>0 ; les phases de
frontière et le raccord causal global demandent encore leurs preuves.

Deux consultations publiques Claude Opus5.5High terminées en346,318s et
261,864s, timeout3600s chacune. AgentsCodex de recherche Sol6.1Max.
L’audit corrige des sur-affirmations sur les racines intérieures et les
familles singulières ; aucun algorithme complet ni famille entièreIG importé.
Deux textes primaires proches confirment que le mécanisme géométriqueED6
est classique. La priorité du résultat causal n’est pas établie.

Borne universelle32 et degré maximal certifié6 inchangés. Aucune formalisation
compilée ou percée majeure externe établie ; objectif majeur actif.
Voir reports/round78_review.md et reports/round78_validation.json.


## Jalon77 — toutes les cartes mixtes restantes sont compatibles avec H0∪H1

MM77/FCL-256 exclut48,49,51,109,110,111,112,162 : treize obligations signées,
190 simplexes, 1173150 positions Bernstein,
955785 coefficients positifs, 342 faces nulles non physiques.
Le contrat conserve IG/CP/PB,T=3,huit populations positives,c,h>0,hard1000
strict,une paire dure et sept colonnes douces tendues pour le même dual.
Masses nulles, singularités et deux angles restent admis ; les diagonales
supplémentaires sont raccordées à DL65 sur59/116/117/167.
Restent113,161,164,165 et sept obligations signées ; aucune hors H0∪H1
dans ce catalogue. Leur réalisation et leur optimalité restent ouvertes.

SG77/FCL-257 prouve la connexion du graphe catégoriel des deux couches sous
CP et huit populations positives. Les4140partitions sont classées ; les
huit découpages possibles sont éliminés analytiquement. Le bloc énergétique
invariant projeté5 est défini positif même aux masses nulles. Le raccord
indépendant par127coupures et les contre-exemples hors contrat sont conservés.
La condition PD de IC76 est automatique sur un transport réellement admissible
sous ce contrat ; les154supports indépendants restent non fermés.

FCL-258 conserve des outils rationnels de faisceaux et de quadriques, avec
preuves analytiques et dix groupes exacts illustratifs. Deux revues publiques
Claude Opus5.5High terminées en287,789s et249,896s, chacune avec timeout3600s.
Un facteur2 erroné de Taylor est corrigé ; aucune donnée interne74 transmise.
Trois agents Sol6.1Max pour construction, noyaux et contre-revue. Les sources
primaires Chung et Boyd–Vandenberghe sont lues de façon ciblée, sans audit
global de priorité. Les outils génériques ne sont pas des théorèmes causaux.

Populations absentes et raccord global restent ouverts. Borne universelle32
et degré maximal certifié6 inchangés. Aucune formalisation compilée, priorité
historique ou percée majeure externe établie ; objectif majeur actif.
Voir reports/round77_review.md et reports/round77_validation.json.


Validation77 finale PASS : quatorze contrôles réellement rejoués depuis les
quatre nouvelles affectations du lanceur global en 259.427s ;
parties de 19.303, 131.125, 66.450, 42.550s, chacune sous540s. Les4010fichiers historiques
hors six suivis et255affirmations antérieures sont conservés ; registre258,
inventaire4198empreintes. Les75corruptions de certificats sont rejetées.
Le premier gel et son rejeu partiel, interrompu pour corriger le sens de la
paramétrisation P:R5→H5⊂R8 dans le rapport, sont archivés ; la preuve SG gelée
était correcte. Correction relue favorablement, puis14contrôles réexécutés.
Deux consultations Claude publiques terminées, timeout3600s ; aucun processus77
actif. Borne universelle32 inchangée ; objectif majeur actif, non atteint.


## Jalon 76 — dix cartes mixtes exclues et réduction des supports indépendants

MM76/FCL-253 ferme 188–193 et 206–209 sous IG/CP/PB, T=3, huit populations
entières positives, c,h>0, hard1000 strict, une paire dure et sept colonnes
douces tendues pour le même dual. Quinze nouvelles obligations signées sont
vérifiées ; cinq signes négatifs utilisent MM74. Deux reconstructions exactes
concordent sur 232 simplexes et 1104510 positions Bernstein,
dont 915195 positives ; 366 faces nulles sont non physiques.
Les deux angles, masses nulles et singularités sont conservés. Les huit
colonnes diagonales supplémentaires sont raccordées par DL65 aux unions196/197.
Audit : 44 domaines, 308 coûts manquants, 49 corruptions rejetées.

FCL-254 reconstruit les 158 supports sans circuit : 55 de rang5, 103 de rang6.
Quatre incompatibilités de marges imposent une population nulle ; 154 supports
restent non fermés. À profil rationnel fixé, la branche définie positive se
réduit à une unique éventuelle racine de degré au plus6. Le prix dual libre
de rang5 est conservé ; l'inventaire ne garantit pas la positivité définie.
Les cas singuliers et intervalles dégénérés restent ouverts.

FCL-255 conserve des exemples SDP classiques exacts : irrationalité malgré
Slater et unicité ; défaut de complémentarité stricte et droite KKT complexe
malgré un unique optimum réel PSD. Le primaire NRS est lu de façon ciblée ;
aucun degré générique n'est transféré au labo. Claude Opus 5.5 High a terminé
normalement en389,519s avec timeout3600s ; un facteur2 erroné est corrigé et
vérifié. Trois agents Sol 6.1 Max pour la recherche locale. Le seul prompt
Claude76 est public ; aucune donnée interne74 transmise.

Restent 12 étiquettes mixtes, 8 hors H0∪H1 et 20 obligations signées, 13 hors
H0∪H1. Les quatre compatibles113,161,164,165 n'ont toujours pas de réalisation
ou optimalité démontrée. Populations absentes et raccord global restent ouverts.
Borne universelle32 et degré maximal certifié6 inchangés ; aucune formalisation
compilée, priorité historique ou percée majeure établie. Objectif majeur actif.
Voir reports/round76_review.md et le rejeu borné reports/round76_validation.json.


Validation76 finale PASS : quinze contrôles réellement rejoués depuis les
quatre nouvelles affectations du lanceur global en 269.014s ;
parties de 13.999, 52.997, 155.015, 47.004s, chacune sous540s. Les3813fichiers historiques
hors sixsuivis et252affirmations antérieures sont conservés ; registre255,
inventaire4002empreintes. Le premier échec d'interface de statut est archivé ;
le diagnostic borné conserve son statut et tous ses champs scientifiques.
La correction reçoit une revue indépendante favorable. Tous les processus76
sont terminés. Les415tests historiques inchangés et Claude ne sont pas
relancés. Voir reports/round76_validation.json et
experiments/round76/session_terminal.md. Objectif majeur actif.

## Jalon 75 — six cartes exclues et identité structurelle PB

MM75/FCL-250 exclut126,127,128,129,216,217 pour les deux signes sous
IG/CP/PB, T=3, huit populations entières positives, c,h>0, hard1000 strict,
une paire dure utilisable et sept colonnes douces tendues pour un même dual.
Les masses nulles, singularités et deux contrastes indépendants sont conservés.
Deux reconstructions exactes concordent sur228simplexes et1059960positions
Bernstein, dont935023positives ;371faces nulles sont non physiques.
Les diagonales126..129 utilisent DL65 sur les unions116/117 ; aucune masse
supplémentaire n'est retirée sans ce raccord.196coûts réduits sont audités,
36corruptions rejetées. Voir proofs/mixed_mass_obstructions_75.md.

FCL-251 décompose PB en sommes non négatives, avec défaut de stationnarité
explicite et borne coercive. Sous stationnarité complète, masses admissibles
et tous les coûts réduits valides, PB est déjà une conséquence des autres
conditions.47contextes et1316représentations de prix sont vérifiés exactement ;
aucune exclusion supplémentaire n'en est déduite.

FCL-252 documente une limite classique des certificats Bernstein, source
primaire Sloth2017 lue et inférences locales distinguées. Claude Opus5.5High
a terminé normalement la revue publique en482,392s avec timeout3600s.
Les identités retenues sont vérifiées exactement ; aucun contenu interne74
transmis. Son prompt privé reste en attente de l'accord précis déjà demandé
après rejet automatique. Trois agents Sol6.1Max pour la recherche locale.

Restent22étiquettes mixtes,18horsH0∪H1 et35obligations signées,28horsH0∪H1.
Les quatre compatibles113,161,164,165 n'ont pas de réalisation ou optimalité
démontrée.158supports sans circuit, populations absentes et raccord global
restent ouverts. Borne32 et degré maximal certifié6 inchangés ; aucune
formalisation compilée, priorité historique ou percée majeure établie.
Objectif majeur actif. Rejeu borné en trois parties et conservation historique
consignés dans reports/round75_validation.json ; bilan scientifique dans
reports/round75_review.md.


Validation75 finale PASS : onze contrôles réellement rejoués depuis les
trois nouvelles affectations du lanceur global, en 612.827s
agrégées ; parties de167,311s,235,109s et210,407s, chacune sous540s.
Les tranchesPB24/23 couvrent exactement les47contextes canoniques.
Les3683fichiers historiques hors sixsuivis et249affirmations antérieures
sont préservés ; registre252, inventaire3806empreintes. Tous les calculs75
et revues sont terminés. Les415tests historiques inchangés ne sont pas
relancés. Voir reports/round75_validation.json et
experiments/round75/session_terminal.md. Objectif majeur actif.

## Jalon 74 — deux cartes mixtes supplémentaires exclues

MM74 ferme les cartes 144 et 145 pour les deux signes, sous IG/CP/PB, T=3,
huit populations entières positives, c,h>0, hard1000 strict, une paire dure
utilisable et sept colonnes douces tendues pour le même dual. Les masses
nulles, singularités et deux contrastes indépendants sont conservés.

FCL-248 rend explicites dix obstructions signées de marges par covecteurs
Farkas exacts. FCL-249 ferme 144−/144+/145+ par la masse douce ligne00 et
les deux gradients, puis utilise 145− de FCL-248. Le certificat et sa
reconstruction indépendante couvrent 90 simplexes, 329 670 positions de
coefficients Bernstein, 310 915 positifs et 79 faces nulles non physiques.
La frontière a=b n’ajoute aucune colonne pour 144/145 ; 109+ utilise DL65
sur sa diagonale, sans supprimer silencieusement une masse additionnelle.

Restent 28 étiquettes mixtes, 24 hors H0∪H1, et 47 contextes signés après les
obstructions 74. Les quatre compatibles 113, 161, 164, 165 n’ont pas pour autant
une réalisation ou optimalité démontrée. Les 158 supports sans circuit,
populations absentes et raccord global restent ouverts. Borne universelle 32
et degré maximal certifié 6 inchangés. Pas de formalisation compilée,
priorité externe nouvelle ou percée majeure établie. Objectif majeur actif.

Trois agents Sol 6.1 Max ont assuré construction et contre-vérifications.
Le contrôle de jauges PB vérifie 60 identités de contextes signés, sans
nouvelle exclusion. Claude Opus 5.5 High est prévu avec un timeout d’une heure pour
ce problème approfondi, mais le contrôle automatique a rejeté l’envoi du
nouveau payload interne 74 avant création du processus ; autorisation
spécifique demandée et en attente. Aucun contenu 74 transmis à Claude.
Voir proofs/mixed_mass_obstructions.md et reports/round74_review.md.

Validation74 finale PASS : huit contrôles réellement rejoués depuis le
raccord global en 60.706 s. Les 3 581 fichiers historiques hors
six fichiers de suivi et les 247 affirmations antérieures sont préservés ;
registre 249, inventaire 3 679 empreintes. Les trois agents74 ont terminé.
Les 415 tests historiques inchangés ne sont pas relancés. Voir
reports/round74_validation.json et experiments/round74/session_terminal.md.

## Jalon 73 — complément d’audit public OpenAI math

Deux agents Luna Max ont examiné la mémoire finie (famille 140), le transport
Monge/Coulomb 373, Brenier 374 et des certificats 087, au commit public
fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb. Ce complément préserve l’audit
antérieur. Sources primaires et passages de preuve ciblés lus ; aucun
théorème externe global certifié ni compilation Lean.

FCL-247 conserve trois contre-exemples rationnels classiques : marginales
identiques sans lois signal-message identiques ; succès uniforme après
moyenne sur les graines sans graine fixe universelle ; impossibilité de partage
par carte déterministe malgré un noyau stochastique réalisable. La borne
sur l’état terminal de la famille 140 ne borne pas notre transcript complet. Un test
de capacité de branches demanderait un support local certifié ; les coupes
ordinaires sont déjà des conséquences de nos marges.

Claude Opus 5.5 High a terminé une contrelecture favorable des deux
lemmes publics sous leurs hypothèses. La revue souligne l’indépendance
conjointe, les lois de paires et le prior conditionnel ; fixer une graine
préserve un succès moyen, sans fournir une graine universelle pour chaque
signal. Aucun théorème gaussien global n’est certifié par cette revue.
Le seul prompt envoyé à Claude contient des extraits publics ; outils
désactivés, timeout de 3 600 s. L’échec initial par plafond de sortie est archivé et
une unique relance du même payload a augmenté le plafond de sortie.
Aucun envoi du prompt interne 68. Aucun code tiers exécuté ni installation.
Pour les prochaines tâches approfondies, préférence utilisateur : Claude
Opus 5.5 High avec timeout de 3 600 s ; agents Codex de recherche Sol 6.1
Max. Luna Max reste réservé ici à l’audit documentaire demandé.

Les résultats72 restent inchangés : 30 mixtes ouvertes, 26 hors H0∪H1,
158 sans circuit, populations absentes et raccord global ouverts ; borne 32
et degré maximal certifié 6 inchangés. Aucune priorité historique nouvelle
ou percée majeure établie. Objectif majeur actif. Voir
reports/round73_openai_math_audit.md et experiments/round73/session.md.

Validation73 finale PASS : trois contre-exemples rejoués depuis le
raccord global en 1.937 s ; 10 410 empreintes publiques vérifiées,
3 535 fichiers historiques hors suivi et 246 affirmations préservés.
Registre247, inventaire3577. Le comptage ne vaut pas audit exhaustif des
sources. Voir reports/round73_validation.json et
experiments/round73/session_terminal.md. Tous les agents73 ont terminé.

## Jalon 72 — douze cartes mixtes exclues uniformément

CO72/FCL-246 exclut les cartes 50, 52, 53, 74, 75, 76, 77, 107, 108,
163, 172 et 173 pour les deux signes, sous IG/CP/PB, T=3, huit populations
entières positives, c>0, h>0, hard1000 strict, exactement une paire dure
utilisable et sept colonnes douces tendues pour le même dual. Les masses
nulles et matrices singulières restent admises. Les moyennes conditionnelles
imposent t≥1/2 et une borne contradictoire propre à chaque groupe.

L'audit indépendant vérifie 115 bornes de compagnons, 176 coefficients
Bernstein et 36 identités CO avec les deux directions libres. Les diagonales
a=b sont traitées directement. Le raccord du support contrôle 1 372 coûts
réduits sur 98 domaines ; les 28 colonnes supplémentaires possibles se
raccordent exactement aux doubles liaisons déjà exclues par DL65.

MX72 reconstruit les quatorze masses, sans inverser la matrice énergétique :
96 contextes signés de sur-couverture, dont 84 d'ordre physique, et 2 208
identités exactes. Les contrastes a=z/X et b=u/X restent indépendants.
Neuf racines issues d'un pilote borné sont certifiées dans des boîtes
rationnelles et rejetées ; ce diagnostic ne ferme aucune autre carte.

Restent 30 cartes mixtes, dont 26 hors H0∪H1 ; les quatre compatibles
113, 161, 164, 165 ne sont pas pour autant réalisées ou optimales.
Les 158 supports sans circuit, populations absentes et raccord global
restent ouverts. Borne universelle 32 et degré maximal certifié 6 inchangés.
Aucune formalisation compilée, priorité historique nouvelle ou percée
majeure externe établie. L'objectif majeur reste actif.

Trois revues Sol 6.1 Max favorables. Claude Opus 5.5 High reste prévu avec
un timeout de 3 600 s ; l'accord précis pour le seul prompt68 déjà préparé
reste en attente après rejet automatique. Aucun appel Claude72, push ou
publication. Voir proofs/mixed_co_obstructions.md,
proofs/mixed_full_stationarity_reconstruction.md et reports/round72_review.md.

Validation72 finale PASS : huit contrôles réellement rejoués depuis le
raccord global en 112.846 s. Les 3 434 fichiers
historiques hors six suivis et les 245 affirmations antérieures sont
préservés ; registre246, inventaire3 531 empreintes. Tous les calculs72
sont terminés. Les415 tests historiques inchangés ne sont pas relancés.
Voir reports/round72_validation.json et experiments/round72/session_terminal.md.

## Jalon 71 — les neuf cartes pures ligne sont exclues sous contrat

PL71/FCL-245 exclut uniformément la dernière carte 114−. Avec PL66–PL70,
les neuf étiquettes 54, 55, 56, 57, 114, 115, 166, 194 et 195 sont fermées.
Le contrat requiert IG/CP/PB, T=3, huit populations entières positives,
c=2l−r>0, h=2r−l>0, hard1000 strict, exactement une paire dure utilisable
et les sept colonnes douces tendues pour le même dual. Les masses nulles
et matrices singulières restent admises. Aucun transfert automatique
aux sous-supports dont les colonnes cessent d'être tendues.

La réduction entière k≤4A et 26 cellules donnent 130 130 positions de
coefficients, 67 680 positifs et 126 faces physiquement exclues. Les deux
branches A=1, k=2/3 sont fermées par trois séparateurs de masse et
d'exposition : 2 340 coefficients strictement positifs, listes rationnelles
et empreintes comparées directement au certificat canonique. L'audit
indépendant contrôle couverture, transformations et inverses de base.
NR71 vérifie aussi 46 identités de reconstruction, outil auxiliaire.

Les contre-exemples CP70 à Q<0 et les essais infructueux restent conservés.
Les trois revues Sol 6.1 Max sont favorables. Voir
proofs/pure_line_last_card_obstruction.md,
proofs/pure_line_integer_profile_reduction.md et reports/round71_review.md.

H0∪H1 reste ouvert : 42 cartes mixtes, 158 sans circuit, populations
absentes et raccord global demandent encore leurs propres arguments.
Borne universelle 32 et degré maximal certifié 6 inchangés. Aucune
formalisation compilée, nouvelle priorité historique ou percée majeure
externe établie. L'objectif majeur reste actif.

Claude Opus 5.5 High est prévu avec un timeout de 3 600 s. Le seul prompt68
préparé attend l'accord précis déjà demandé après rejet automatique ;
aucun appel Claude71. Aucun push ou publication.

Validation 71 finale PASS : huit contrôles réellement rejoués depuis le
raccord global en 75,603 s. Les 3 345 fichiers historiques hors six suivis
et les 244 affirmations antérieures sont préservés ; registre 245,
inventaire 3 430 empreintes. Tous les calculs 71 sont terminés.
Les 415 tests historiques inchangés ne sont pas relancés. Voir
reports/round71_validation.json et experiments/round71/session_terminal.md.

## Jalon70 — seule la carte pure ligne114− reste ouverte

PL70/FCL-244 exclut uniformément114+ et115+ par l'identité
E=36*C*(p+q)*Q : cinq cellules,25025positions de coefficients,
18060positifs et19faces physiquement exclues. La reconstruction indépendante
contrôle matrices, domaines, couverture et inverse de base. Masses nulles
et matrices singulières restent admises ; sept colonnes douces tendues
pour le même dual sont requises.

Avec PL66–PL69, seule114−,hard10,t>1,l≠r demeure ouverte parmi les
cartes pures ligne. Sa réduction entière donne a0≥2 ou a0=1,k1..4.
NR70 prouve ∂tNh<0 uniformément pourk2/3 par30coefficients stricts,
minima45 et17919/64 ; cela prépare la reconstruction de t sans exclure114−.
Deux profils relaxés non entiers ont Q<0, même avec a<1. Les échecs
de subdivisions et ces contre-exemples sont conservés.
Deux profilsCPintérieurs ont aussiQ<0 : ajouter CP seul ne suffit pas.

Les7918contrôles sans racine restent bornés. Une bande distincte jusqu'à
l=1000 contient1900profilsCPmarginaux et1479racines, toutes rejetées
par l'exposition. Ce diagnostic n'est pas une exclusion uniforme114−.
Les42cartes mixtes,158sans circuit,populations absentes et raccord global
restent distincts. H0∪H1 ouvert, borne32 et degré maximal certifié6
inchangés ; aucune formalisation compilée, priorité historique ou percée
majeure établie. Objectif majeur actif.

Voir proofs/pure_line_positive_resultant_obstruction.md,
reports/round70_review.md et reports/round70_next_steps.md.
Trois contre-revues Sol6.1Max, aucun Astra. Claude Opus5.5High reste
prévu avec timeout3600s : son prompt68 précis attend l'accord déjà demandé
après rejet automatique ; aucun nouvel envoi. Pas de push ou publication.

Validation70 finale PASS : treize contrôles réellement rejoués depuis le
raccord global corrigé en181,523s. Les3243fichiers historiques hors six
fichiers de suivi et les243affirmations antérieures sont préservés ;
registre244, inventaire3341empreintes. Le premier défaut de chemin de
sortie reste archivé ; un adaptateur contre-relu redirige la seule écriture,
avec calcul et sources gelés inchangés. Tous les calculs70 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon69 — les cartes114/115 se réduisent à trois cas asymétriques

PL69/FCL-243 exclut les 14 contextes signés autres que hard10,t>1
par 290 cellules : 1 133 550 positions de coefficients, 936 124 positifs
et 1 102 faces physiquement exclues. La cellule restante du diagnostic68
est fermée par la somme de deux témoins. Un contrôle indépendant reconstruit
la couverture et les coefficients ; aucune exception arithmétique de face.

Les marges excluent115− dans hard10,t>1. Sur l=r, CP et les marges
éliminent114+ et115+ ; la famille restante114− est exclue uniformément
par un résultant à 35 coefficients Bernstein strictement positifs, minimum
1701/64. Les masses nulles et matrices singulières restent admises.

Restent seulement114−,114+,115+ avec hard10,t>1 et l≠r dans ces deux
cartes, toujours sous sept colonnes douces tendues, IG/CP/PB et huit
populations positives. Les 42 cartes mixtes, 158 sans circuit, populations
absentes et raccord global restent distincts. H0∪H1 demeure ouvert ; borne32
et degré maximal certifié6 inchangés. Pas de formalisation compilée, de
nouvelle priorité historique ou de percée majeure établie. Objectif actif.

Le balayage exact 3≤l,r≤12 et ses 97 résultants sans racine restent bornés.
Les échecs de multiplicateurs et la comparaison CO locale réfutée sont
conservés. Voir proofs/pure_line_asymmetric_reduction_final.md,
reports/round69_review.md et reports/round69_next_steps.md.

Claude Opus5.5 High reste prévu avec timeout3600s. L'envoi du seul prompt68
attend l'accord précis déjà demandé après rejet automatique ; aucun nouvel
appel Claude. Trois contre-revues Sol6.1Max, aucun Astra. Pas de push.

Validation69 finale PASS : sept contrôles scientifiques réellement rejoués
par le raccord global en135,435s. Les3176fichiers historiques hors six
fichiers de suivi et les242affirmations antérieures sont préservés ;
registre243, inventaire3240empreintes. Tous les calculs69 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon68 — cartes54/55 exclues, deux cartes pures ligne restent ouvertes

PL68/FCL-242 exclut54 et55 pour les deux signes sous IG/CP/PB, T3,
huit populations entières positives et hard strict1000. Les sept colonnes
douces sont tendues ; masses nulles et matrices singulières restent admises.
Les66cellules sont vérifiées par deux constructions exactes indépendantes :
217800positions de coefficients,174063positifs,268faces physiquement
exclues, aucune exception arithmétique. Seuls les14signes de masses
interviennent dans les témoins, après réduction de l'intervalle par CO.

Le lot reconstruit aussi uniformément les deux masses sur22contextes signés
54/55/114/115 : covecteur d'échelle à charge positive, deux compatibilités,
308formules de masses et moyennes conditionnelles exactes Shigh/Alow.
Contre-revue Sol6.1Max favorable ; aucune formalisation compilée.

Restent114/115 pures ligne,42mixtes et158sans circuit. Les nouveaux
diagnostics ne clôturent pas114/115. H0∪H1 reste ouvert, borne32 et degré
maximal certifié6 inchangés ; priorité historique et percée majeure non
établies. Objectif majeur actif. Voir proofs/pure_line_54_55_obstruction.md,
reports/round68_review.md, reports/round68_next_steps.md et
reports/round68_validation.json.

Claude Opus5.5High reste préparé avec timeout3600s. L'envoi du seul prompt68
attend l'accord précis demandé après rejet du contrôle automatique ; aucun
processus ni résultat Claude68. Aucun Astra. Pas de push ou publication.

Validation68 finale PASS : trois contrôles scientifiques rejoués par le
raccord global en45,313s. Les3124fichiers historiques hors six fichiers de
suivi et les241affirmations antérieures sont préservés ; registre242,
inventaire3173empreintes. Tous les processus de calcul68 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon67 — deux cartes exclues par la stationnarité complète

PL67/FCL-241 exclut56 et57 pour les deux signes sous IG/CP/PB, T3,
huit populations entières positives et hard strict1000. Les sept colonnes
douces doivent être tendues ; les masses nulles et matrices singulières
restent admises. Le cas57− est raccordé à l'obstruction marginale PL66.

Les cinq équations reconstruisent les deux masses libres. Leurs quatorze
signes et trois contraintes d'échelle donnent un certificat rationnel
uniforme sur80cellules. Deux constructions exactes concordent :396000
positions de coefficients,335447positifs,293faces exclues. Trois faces
sont des profils précis non entier ou nonCP ; aucune face convexe entre
profils nonCP distincts n'est supprimée. Preuve contre-relue favorablement.

Restent54,55,114,115 pures ligne,42mixtes et158sans circuit. H0∪H1
reste ouvert, borne32 inchangée, degré maximal certifié6 ; pas de
formalisation compilée, priorité historique ou percée majeure établie.
Voir proofs/pure_line_full_mass_obstruction.md, reports/round67_review.md,
reports/round67_next_steps.md et reports/round67_validation.json.

Un appel Claude Opus5.5 High terminé en674,593s, timeout3600s demandé
par l'utilisateur, sans résultat mathématique exploitable importé. Le délai
d'une heure remplace l'ancienne consigne sans limite. Sol6.1Max pour la
contre-revue ; aucun Astra. Objectif majeur actif.

Validation67 finale PASS : trois contrôles scientifiques réellement rejoués
par le raccord global en40,349s. Les3070fichiers historiques hors six
fichiers de suivi et les240affirmations antérieures sont préservés ;
registre241, inventaire3121empreintes. Tous les processus67 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon66 — trois supports purs ligne sont exclus

PL66/FCL-240 exclut les cartes166,194,195 pour les deux signes sous
IG/CP/PB, T3, huit populations entières positives et hard strict1000.
Les masses nulles et matrices singulières restent admises. 195− n'a aucun
profil physique ; les cinq autres cas ont Ga+cGt>0 sur133cellules et une
demi-droite entière de t, alors que la stationnarité exige Ga=Gt=0.

Deux contrôles exacts concordent :735570positions de coefficients,
658551positifs et228faces physiquement exclues. Les38modèles signés,
les domaines et couvertures sont contre-vérifiés indépendamment.
En complément, les marges excluent57− et CO donne t≤2a pour les neuf
cartes pures ligne. Les essais sur56±/57+ restent insuffisants et sont conservés.

Restent six étiquettes pures ligne54,55,56,57,114,115,42 mixtes et158sans
circuit. H0∪H1 demeure ouvert, la borne32 inchangée et la percée majeure
non établie. Pas de formalisation compilée. Voir
proofs/pure_line_halfline_obstruction.md, reports/round66_review.md et
reports/round66_next_steps.md. L'audit demandé sur openai/math, mené par
deux agents Luna Max, est consigné dans reports/openai_math_audit.md.

## Jalon65 — les sept doubles liaisons sont exclues

DL65/FCL-239 ferme les14 cas signés58/59/116/117/167/196/197 sous
IG/CP/PB, T3, huit populations entières positives et hard strict1000.
Les masses nulles et matrices singulières restent admises.

Le dernier cas196− exige de conserver l’intégralité des populations :
a0≥2, ou a0=1 avec r−b0=1 ou≥2. Sur ces trois branches,33 cellules
portent des certificats G+cNθ>0, c≤0, incompatibles avec G=0 etNθ≥0.
Les54450 coefficients sont non négatifs, dont36143 positifs ; modèles,
couvertures, transformations et frontières sont contre-vérifiés indépendamment.
Les13 autres cas sont raccordés aux preuves et contrôles64.

Les42 étiquettes mixtes,9 pures ligne et158 sans circuit restent des
obligations distinctes ; aucune exclusion automatique de sous-supports.
H0∪H1 reste ouvert, la borne32 inchangée et la percée majeure non établie.
Trois replays scientifiques PASS en67,761s ;238 affirmations antérieures
préservées, registre239. Pas de formalisation compilée. Voir proofs/double_link_integer_obstruction.md,
reports/round65_review.md et reports/round65_next_steps.md.

## Jalon63 — les quatre cartes strictes pure cube sont exclues

Les cartes78,79,218,219 sont désormais exclues pour les deux signes comme
points-selles énergétiques globaux sous IG/CP/PB. La nouvelle borne ST63
et des polynômes tangentiels strictement positifs ferment les six cas qui
restaient après79. Pour78−, le seul profil possible avec r=3 est non CP ;
le domaine r≥4 est traité uniformément. Masses nulles et matrices singulières
restent incluses.

Le nouveau certificat couvre106simplexes :1033032coefficients rationnels
non négatifs, avec contrôle strict des3286faces et contre-audit indépendant
des transformations et de la couverture géométrique. Les preuves analytiques
sont contre-relues ; aucune formalisation compilée n'est annoncée.

Ce résultat ferme la sous-branche pure cube1000 étudiée, pas toutes les faces
à une paire dure. H0∪H1 reste ouvert, la borne universelle32 inchangée et
la portée majeure non établie. Quatre replays scientifiques sont intégrés
au lanceur global ; registre238,236anciennes affirmations préservées.
Voir reports/round63_validation.json, reports/round63_review.md et
experiments/round63_review/card78_obstruction.md.

## Jalon62 — carte79 exclue uniformément, masses nulles comprises

PC62.79 exclut la carte pure cube79 pour les deux signes. Le signe négatif
contredit les marges ; le signe positif se réduit à trois familles entières.
Un polynôme tangentiel strictement positif contredit la stationnarité,
sans inversion de matrice ni hypothèse de positivité de toutes les masses.
Deux reconstructions exactes concordent :256coefficients Bernstein,
248positifs et8nuls, avec minoration stricte sur chaque famille.

Séparément, le contrôle fini de120profils CP exclut les480cartes archivées :
450par marges impossibles et30par signes exacts. Il ne prouve aucune
exclusion uniforme des trois autres cartes78,218,219. Une inégalité de
marge omise a été corrigée ; le diagnostic erroné reste conservé.

La couverture H0∪H1 reste ouverte, la borne32 inchangée et la portée
majeure non établie. Six contrôles rejoués depuis le lanceur global en
25,966s ;234anciennes affirmations préservées, registre236. Validation
consignée dans reports/round62_validation.json.
Voir experiments/round62_pure_cube/card79_obstruction.md et
experiments/round62_uniform/reconstruction.md.

## Jalon61 — exclusion d’un rayon sans contraste saturé

Pour le rayon positif du potentiel exposant CT29, les équations AL etAH
imposent des intervalles d’échelle disjoints. Seize certificats rationnels
primaux-duaux donnent une séparation des réponses d’au moins281/384.
Aucune échelle positive ne permet la stationnarité, même quand tous les
contrastes restent strictement sous leur borne. Ce résultat concerne une
direction fixe, pas toutes les faces ni tous les optima.

Le scan de20profils à8–10tours reste numérique ; son candidat principal
redevient scalaire après raffinement. La couverture H0∪H1 reste ouverte,
la borne générale32 inchangée et la portée majeure non établie.
Voir experiments/round61/ray_stationarity.md.

## Revue Claude56 — issue terminale après le jalon60

L’appel unique a terminé sur une erreur API de limite de sortie128000tokens,
après5677secondes, sans timeout imposé. Aucune revue mathématique exploitable
n’a été reçue ou intégrée, aucune relance effectuée. Provenance conservée
sous experiments/round60_claude_outcome/. La recherche locale reste active.

## Jalon60 — critère local d’alignement et obstruction stationnaire

Un rectangle de quatre colonnes serrées à contraste strictement positif
force y=0 ouY=0. Quinze occurrences sont vérifiées exactement dans trois
témoins déjà certifiés. L’existence d’un tel rectangle à tout optimum
reste ouverte ; les deux candidats flottants raffinés ne la réfutent pas.

Le potentiel exposant CT29 divisé par8 respecte les bornes des contrastes
mais reste hors des deux plans. Toute complétion de sa face exposée échoue
à la stationnarité : défaut de l’équation AL au moins151/640.

Si un optimum appartient à l’un des deux plans, la borne de degré devient12.
Cette implication est conditionnelle : la borne universelle établie reste32,
le plus grand degré exact certifié reste6, la percée majeure non établie.
Voir experiments/round60/exposure_stationarity.md et
experiments/round60_review/conditional_degree.md.

## Jalon59 — un décalage intergroupe non nul est nécessaire

O59/FCL-232 réfute la suppression universelle de la coordonnée y, même
avec huit catégories présentes. Pour m29T5r23q287mod345, le potentiel
optimal est unique et y=−18375/201452299. Le certificat rationnel contrôle
88orbites, couvrant12775350cellules étiquetées par symétrie.

Une seconde construction complète les marques du témoin NS58 : classe
m23T5r10q229mod325, même énergie, y=−17515/656100279 dans l'ordre des
groupes conservé. Les congruences CP sont vérifiées séparément.

Cette réfutation n'interdit pas une autre réduction, éventuellement sur
plusieurs hyperplans. Le scan de100profils ne prouve aucune couverture
universelle par les deux plans échangés par complément. La borne32 reste
inchangée ; aucun degré>6 ni portée majeure externe établi.
Voir proofs/nonzero_intergroup_offset.md et reports/round59_next_steps.md.

## Jalon58 — un optimum central non scalaire, mais rationnel

NS58/FCL-231 certifie le profil m23T5r10q81mod325 :
E=704326304/218700093 et C_IG=37197232930000/12668659314119091.
Son potentiel optimal est unique et non proportionnel aux charges. Les
deux moyennes de couche599/325et811/325 sont centrales, entre1et4.
La non-scalarité n'implique donc pas une nouvelle irrationalité.

Le certificat rationnel à14orbites contrôle le dual sur108orbites, les
marges et la stationnarité. Le relèvement couvre3887000cellules étiquetées ;
la connexité du témoin prouve l'unicité du potentiel. L'écart exact à la
borne arithmétique vaut134981099/47045597605664.

Preuve analytique et vérifications exactes séparées ; pas de formalisation
compilée, de degré>6 ou de priorité historique. L'objectif majeur reste
actif ; voir proofs/central_nonscalar_five_round.md et reports/round58_next_steps.md.

## Jalon57 — optimum exact à quatre tours et exclusion énergétique EF56

SO57/FCL-229 certifie, pour m9T4r5q6mod40, l'énergie16854/7949 et la
constante IG4494400/558234423. Un témoin rationnel à16orbites satisfait
les marges, la stationnarité et le dual complet sur4400cellules. Le potentiel
optimal est unique ; le couplage ne l'est pas nécessairement.
Toute la face EF56 de ce profil, extrémités comprises et avec n'importe
quelle complétion admissible, reste à distance énergétique au moins
15730400/63186601 de l'optimum.

EE57/FCL-230 exclut plus généralement la saturation énergétique simultanée
des sept orbites EF56 pour les profils à quatre tours, groupes2+2 et huit
catégories non vides. Preuve analytique uniforme, échanges polynomiaux
contrôlés exactement ; les autres circuits ne sont pas exclus.

Contre-revues root/Sol6.1Max favorables, pas de formalisation compilée.
Le balayage de160profils et quatre essais à cinq tours restent numériques.
Aucun degré supérieur à six, priorité historique ou portée majeure externe
établi. Objectif actif ; voir proofs/four_round_scalar_optimum.md,
proofs/energetic_exclusion_ef56.md et reports/round57_next_steps.md.

## Jalon56 — circuit de rang cinq avec marges CP et exposition stricte

EF56 réunit trois conditions : circuit à quatre tours de variation de rang5,
marges CP strictement positives pour m9T4r5q6mod40 et minorant quadratique
dont exactement sept orbites sont serrées. Les27autres slacks sont stricts,
certifiés dans un corps quadratique par deux reconstructions exactes distinctes.

Le premier candidat CR55 ne satisfaisait pas cette exposition stricte :
une huitième orbite est forcée par une identité de milieu. Sa compression
sur les potentiels exposants a rang3 ; aucune borne énergétique n'en découle.
Les erreurs de signe dual et de jauges de calcul sont conservées et corrigées.

Ce jalon ne prouve ni stationnarité énergétique, ni optimum global IG,
ni degré de valeur supérieur à six. Prochaine obligation : point-selle des
deux couches. Preuve et contrôles dans proofs/exposed_rank_five_circuit.md.
Nouveauté spécifique et portée majeure extérieure non établies.

## Jalon55 — témoins optimaux dans un même corps de degré≤32

UW55/FCL-225 renforce DG54 : un potentiel et un couplage limite globalement
optimaux peuvent être choisis dans UN même corps réel de degré≤32, avec
au plus16orbites pour le couplage. La valeur appartient aussi à ce corps.
JT55/FCL-224 obtient la borne JOINTE par spécialisation des combinaisons
rationnelles d'un même tuple limite, puis élément primitif.

Pour le profil canonique fixé, tous les couplages optimaux, même non
invariants, forment un polytope défini sur ce corps. Ses sommets y
appartiennent et ses points dans ce corps sont denses, même à support fixé.
Cela ne borne pas le degré de tous les optima et n'affirme pas leur rationalité.

Preuve analytique contre-relue Sol6.1Max, singularités et cas nuls inclus.
Pas de formalisation compilée, de solveur exécuté ni d'optimum à q fini.
La borne32 n'est pas annoncée atteinte ; nouveauté spécifique et portée
majeure extérieure non établies. Voir proofs/universal_algebraic_witnesses.md
et literature/round55.md.


## Jalon54 — degré algébrique au plus32 à tout horizon

DG54/FCL-223 donne une borne explicite universelle : toute constante
asymptotique IG a degré algébrique≤32, indépendamment de m et T, sous
le contrat IG/CP/PB. Chaque horizon est fixé pendant la limite en q.
La réduction CS à cinq coordonnées devient un minimax quadratique en
quatre variables après normalisation. Q54/FCL-222 traite les dégénérescences
par une perturbation rationnelle unique et une spécialisation non nulle.

Preuve analytique contre-relue Sol6.1Max ; ClaudeOpus5.5High retrouve
indépendamment la borne32 du lemme générique. Le comptage critique est
classique, dû à Nie–Ranestad. Pas de formalisation compilée, de solveur
exécuté ni d'optimum à taille finie. La borne32 n'est pas annoncée optimale ;
D6 donne une borne inférieure6 et la borne FD reste plus fine à trois tours.
Nouveauté spécifique et portée majeure externe non établies.
Voir proofs/universal_degree_thirty_two.md et literature/round54.md.


## Jalon53 — limites des constructions additives fixes

NP53/FCL-220–221 déduit de D6 une obstruction quantitative : aucun incrément
entier fixe de calendrier n'atteint le coefficient asymptotique optimal de
la classe m16,T3,r10,q≡7mod45. À dénominateur N fixé, la perte est minorée
par une constante explicite fois N^-270, borne conservatrice non pratique.
Le corps collectif des coordonnées de tout optimum algébrique contient
celui de la valeur, de degré6 ; les matrices singulières sont incluses.

Aucune partie infinie du graphe des calendriers exactement optimaux n'est
semilinéaire ni définissable en arithmétique additive de Presburger.
Il s'agit de leur construction en fonction de q, pas de mémoire temporelle
ou d'indécidabilité. Les arrondis variables restent possibles.

Preuve analytique contre-relue et contrôles exacts ciblés séparés ; pas de
formalisation compilée. Nouveauté spécifique et portée majeure externe
non établies. Voir proofs/nonperiodic_sharp_integer_gap.md et
literature/round53.md. Validation finale consignée dans reports/round53_validation.json.


## Résultat52 — irrationalité globale et borne six atteinte

**D6/FCL-218 : une constante IG de degré exactement six est certifiée.**
Pour m=16,T=3,r=10,q≡7 modulo45, le coefficient limite de
q³(M_q−lambda_q) est irrationnel. Le résultat réfute la rationalité
universelle et atteint la borne FD dans son propre domaine.

Deux reconstructions exactes indépendantes contrôlent le polynôme,
l'irréductibilité modulo53, le degré de l'énergie, les14 masses, le dual
complet,96 marges et48 stationnarités sur2880 triples autorisés.
Le support positif est connexe ; PB transfère l'optimalité au problème
global et IG/CP donne la limite. Aucun optimum à q fini n'est annoncé.
Voir [la preuve D6](proofs/degree_six_integer_gap.md) et
[l'audit primaire52](literature/round52.md).

Reproduction ciblée : `python3 -B -m experiments.round52.reproduce`
(cinq contrôles exacts, environ16secondes).

Il s'agit d'une avancée substantielle du laboratoire. L'irrationalité en
optimisation conique est connue ; la nouveauté spécifique IG reste candidate,
la priorité historique et la portée majeure externe non établies.
Les mentions antérieures de rationalité ouverte ci-dessous sont historiques.


**La branche à une paire dure dispose maintenant d’un catalogue structurel exact.**
[SP51](proofs/single_pair_support_reduction.md) réduit les liaisons mixtes ;
[SC51](proofs/single_pair_soft_catalogue.md) couvre222supports doux. Leurs
78circuits non triviaux sont classés et projetés exactement. Ces réductions
ne prouvent pas encore leur exclusion énergétique ni la rationalité générale.
Voir la [revue51](reports/round51_review.md).

**La branche à deux paires dures est exclue sous le contrat TP39.**
[LC50](proofs/low_collision_obstruction.md) ferme la collision basse complète
par164835coefficients exacts. [TP50](proofs/two_hard_pair_exclusion.md)
raccorde les104cas de collision aux240cas hors collision déjà couverts.
La branche à une paire dure et la rationalité générale restent ouvertes.
Voir la [revue50](reports/round50_review.md) ; aucune priorité historique revendiquée.

**Le catalogue de 240 cas hors collision est maintenant entièrement couvert.**
Les quatre résultats49 ferment les14cas signés restants :
[ML49](proofs/middle_low_minus_obstruction.md),
[P01L49](proofs/p01_low_minus_obstruction.md),
[P01H49](proofs/p01_high_obstruction.md) et
[EX49](proofs/extreme_stationarity_obstruction.md).
Les trois certificats totalisent2178540coefficients reconstruits indépendamment.
EX49 apporte une contradiction analytique :X≥2/3 contreX≤1/2.
Les collisions actives complètes et le raccord vers la rationalité générale
restent à traiter. Aucune nouveauté historique revendiquée.
Voir la [revue49](reports/round49_review.md) et les [étapes suivantes](reports/round49_next_steps.md).

**Deux obstructions critiques réduisent le catalogue de 34 à 14 cas ouverts.**
[MH48](proofs/middle_high_plus_obstruction.md) ferme p10/A<B haut/s+ ;
[P1148](proofs/central_p11_obstruction.md) exclut p11 dans les deux ordres
et pour les deux signes. Les identités sans division incluent les matrices
singulières.721455 coefficients sont reconstruits indépendamment ;20 cas
signés supplémentaires sont exclus,**7 restent après complément**.
La rationalité centrale générale et les collisions actives complètes
restent ouvertes. Voir la [revue48](reports/round48_review.md).

**La branche médiane bas/s+ est entièrement exclue.**
[ML47](proofs/middle_low_plus_obstruction.md) combine l'équation critique
avec une contrainte de masse ;124170 coefficients sont reconstruits
indépendamment,62 faces contrôlées et20 mutations scientifiques rejetées.
Avec MR46 et le complément, deux cas signés supplémentaires sont fermés :
**34 cas restent ouverts,17 après complément.** La rationalité centrale
générale demeure ouverte. Voir la [revue47](reports/round47_review.md).

**Deux obstructions réduisent les régions de paramètres encore possibles.**
[MS46](proofs/middle_stationarity_region.md) certifie28 simplexes par les
bornes de stationnarité ; [MR46](proofs/middle_reverse_region.md) en exclut
un autre par projection selonν. Les87385 coefficients sont vérifiés
indépendamment. Il reste21 simplexes non exclus parmi les50 étudiés après45 ;
ce comptage ne mesure ni un volume ni des phases entières. **Les36 cas
signés restent ouverts.** Voir la [revue46](reports/round46_review.md).


**Une obstruction planaire ferme quatre cas supplémentaires.**
[MP45](proofs/middle_planar_obstruction.md) exclut p10/A<B dans le triangle
haut avec s=−1, ses sous-supports et leur complément. Les3780 coefficients
sont vérifiés indépendamment ; aucune inversion du polynôme critique
n'est utilisée. **36 cas signés restent ouverts**,18 après complément.

**Le système projeté du support médian p10/A<B est inversible.**
[MD44](proofs/middle_support_determinant.md) établit D>0 sur les quatre
domaines nécessaires et λ∈[0,1], bords inclus. Les92400 coefficients sont
reconstruits indépendamment. Ce lemme ne ferme aucun cas :40 cas signés
restent ouverts. Voir la [revue44](reports/round44_review.md).
Validation ciblée44 PASS :415 tests,29 mutations et cinq contrôles nouveaux
réellement reproduits depuis le lanceur global.

**Les deux supports bas sont entièrement exclus sous leur contrat.**
[LB43](proofs/lower_physical_obstruction.md) combine la racine unique42
avec un certificat conditionnel : toute racine impose u>x, incompatible
avec la branche.64260coefficients nouveaux sont vérifiés indépendamment.
Les masses nulles, les deux ordres et le complément sont inclus ;24cas
signés supplémentaires sont exclus,40restent ouverts.
Voir la [revue43](reports/round43_review.md). La rationalité centrale
générale et la nouveauté historique restent ouvertes.
Validation ciblée43 PASS :415tests et39mutations rejetées.

**Les supports bas admettent au plus un candidat critique.**
[LD42](proofs/lower_support_determinant.md) rend leur système projeté
inversible ; [LP42](proofs/lower_support_obstruction.md) impose une unique
racine éventuelle, simple, avecλ>1/2 etC(1)<0. Deux vraies classes IG
réfutent la positivité universelle deC, mais leurs points contrôlés sont
inadmissibles comme optima. Les64cas signés restent ouverts.
Voir la [revue42](reports/round42_review.md). Rationalité centrale,
nouveauté historique et portée majeure restent non établies.
Validation ciblée42 PASS :415tests et103mutations rejetées.

**Le support central p01 est exclu dans l’ordre u≤z.**
[CL41](proofs/central_p01_events.md) utilise une identité d’adjugée sans
division et184800coefficients exacts sur112simplexes. Les masses nulles,
matrices singulières, sous-supports et complément sont inclus ; une
collision active avec colonnes supplémentaires reste distincte. Le
catalogue conserve64cas signés ouverts. Voir la [revue41](reports/round41_review.md).
La rationalité centrale générale et la nouveauté historique restent ouvertes.
Validation ciblée41 PASS :415tests et75mutations rejetées.



Un laboratoire exact sur la simplification des processus finis sous expériences
adaptatives : erreurs garanties, mémoire persistante et composition.


**Deux nouvelles familles de supports centraux sont exclues.**
[EG40](proofs/extreme_two_pair_bound.md) impose λ<1/4 au support extrême
π2λ, puis exclut l’ordre u≤z. [CL40](proofs/central_line_events.md)
exclut le support de ligne p10 dans cet ordre, par une partition exacte
des intervalles. Les cas singuliers sont traités ; une collision n’est
couverte que sous l’hypothèse explicite de support contenu. Le catalogue
conserve72cas signés ouverts, contre100 avant ce tour.
Voir la [revue40](reports/round40_review.md). La rationalité centrale
générale, la nouveauté historique et la portée majeure restent ouvertes.
Validation ciblée40 PASS :415tests,59mutations rejetées et nouveaux
certificats reproduits ; les anciens résultats scientifiques sont inchangés.


**Une famille de supports centraux est exclue sans recherche bornée.**
La [preuve TP39](proofs/central_two_pair_general.md) classe120 phases et
exclut le support doux du prixπ=λ ainsi que ses sous-supports :24 phases,
avec extension à u=z et aux matrices singulières. Les4363065 coefficients
exacts sont reconstruits indépendamment sur81 simplexes. Les autres
supports centraux et la rationalité générale restent ouverts. Voir la
[revue39](reports/round39_review.md) pour la portée et les échecs conservés.
Validation intégrale39 PASS :415 tests,57 mutations rejetées ; toutes
les reproductions exactes réussies en commandes séparées sous600s.

**Une branche centrale dure est désormais exclue pour tous ses paramètres.**
La [preuve CU38](proofs/central_branch_universal.md) combine une borne de
stationnarité avec un certificat polynomial sur16 domaines et un complément
entier exhaustif. Elle conserve le support et les égalités CH ; les autres
branches centrales et la rationalité générale restent ouvertes.

**L’ordre entre modes est réfuté même au centre strict.**
Le [certificat CC38](proofs/strict_central_order_counterexample.md) donne
un potentiel optimal unique avec x>u alors que les deux moyennes sont
dans(1,2). Le critère portant sur le type dominant reste compatible avec
ce témoin rationnel ; la rationalité générale reste ouverte.

Validation intégrale38 :415 tests et toutes les reproductions exactes
réussies ;58 mutations rejetées. Voir la [revue38](reports/round38_review.md).

**Rationalité démontrée pour tous les régimes extérieurs à trois tours.**
Les preuves [RF37](proofs/rare_feasibility.md) et
[RB37](proofs/rare_boundary_feasibility.md) ferment le régime rare/rare,
frontières comprises ; complément et résultats antérieurs couvrent les deux
moyennes hors de l’intervalle ouvert (1,2), dans le cadre T3,k1,c,h>0.
[RC37](proofs/rare_optimal_construction.md) construit les témoins rationnels
et décrit les optima. Les118470 coefficients des certificats sont vérifiés
indépendamment en arithmétique exacte. Les régimes centraux et la nouveauté
historique restent ouverts.

**Trois tours : témoins optimaux dans un corps de degré au plus six.**
La [preuve AW](proofs/three_round_algebraic_witnesses.md), relue indépendamment,
étend la borne de degré à un potentiel et un couplage optimaux dans un même
corps. Le [corollaire IT](proofs/three_round_integer_type_boundary.md) couvre
tous les paramètres IG à trois tours. Les couplages optimaux du profil
canonique fixé forment un polytope défini sur ce corps ; cela ne prouve pas
leur rationalité universelle.

La [preuve HM](proofs/hard_face_margin_constraints.md) donne trois inégalités
exactes pour chaque motif de face dure exposable. Leur échec simultané
suffit à la rationalité. L'exposition d'une face reste distincte de son
optimalité énergétique. IT fournit aussi un témoin compact de la valeur
1/81 déjà prouvée par CG16 ; aucune nouvelle valeur n'est revendiquée.

Preuves analytiques et contrôles exacts séparés. La revue Claude a terminé
en16minutes16secondes avec le délai1800secondes ; aucun exemple IG
irrationnel obtenu. Voir la [revue34](reports/round34_review.md).
Nouveauté historique, portée majeure et formalisation compilée non établies.
Validation intégrale34 PASS :415tests et toutes les reproductions exactes ;
45mutations rejetées dans le nouveau lot.

**Trois tours : degré global au plus six sans localisation — 11 octobre2026.**
La [preuve FD](proofs/full_three_round_degree.md), relue indépendamment,
traite les115circuits complets de chaque couche. Dans le régime
T3,k1,h>0,rfH non entier, l'énergie globale et C_IG ont degré algébrique≤6,
sans supposer l'optimum sur la face de variance ni l'ordre des contrastes.
Un critère supplémentaire suffit à leur rationalité. La rationalité
universelle et la nouveauté historique restent ouvertes.

L'[ordre faible global est réfuté](proofs/canonical_contrast_order.md)
par un vrai optimum rationnel à28états. La [preuve OV](proofs/outer_variance_rationality.md)
préserve la rationalité extérieure sous localisation, sans cet ordre.
Le [critère CI](proofs/scalar_attainment_intervals.md) décide exactement
l'atteinte de la borne scalaire pour les profils répliqués, en temps
polynomial binaire, et construit un témoin comprimé sur au plus8orbites.
Il classe aussi les dilations rendant le profil répliqué.

Revue croisée Sol6.1Max/ClaudeOpus5.5High ; le comptage initial103 de Claude
est corrigé à115 avec les circuits omis conservés. Preuves analytiques et
certificats exacts sont distingués ; aucune formalisation compilée ni
percée majeure externe revendiquée. Validation intégrale PASS :415tests
et toutes les reproductions exactes. Voir la [revue33](reports/round33_review.md).

**Rationalité structurelle et nouvelles familles exactes — 11 octobre2026.**
La [preuve RC](proofs/repeated_three_category_rationality.md) donne un
potentiel et un couplage optimaux rationnels lorsque T−1 modes identiques
occupent au plus trois catégories et qu'un mode reste seul. Tous les
couplages optimaux forment alors un polytope rationnel. À trois tours,
une éventuelle irrationalité globale exige les quatre catégories du groupe
répété ; la face de variance est dans ce cas réalisable, sans localisation
énergétique générale prouvée.

[OH](proofs/odd_horizon_corner_classes.md) construit une infinité de classes
SA globalement résolues à chaque horizon impair ; les fractions concernées
sont impossibles aux horizons pairs. [ID](proofs/interior_corner_dilation.md)
résout la famille intérieure m=8s,r=5s,T=3,q≡19mod45,s=4+3n : énergie41s/64,
coefficient83025/16777216, et localisation de tous les optima canoniques
sur la face de variance. L'équilibrage modal améliore strictement l'énergie
par rapport au clone SA de même norme.

Preuves relues, certificats rationnels indépendants. Validation32 PASS :
415tests et toutes les reproductions,34altérations rejetées dans le nouveau lot.
Nouveauté historique et portée majeure restent non établies. Objectif actif.

**La face arithmétique canonique peut être vide — 11 octobre2026.**
La [preuve VF](proofs/canonical_variance_face.md) réfute une localisation
universelle de l'optimum sur la face de variance arithmétique minimale.
Une famille infinie impose une masse positive hors de cette face ; un autre
exemple a les deux moyennes centrales et la face vide dans chaque couche.
VF donne aussi un critère exact de faisabilité à trois tours, garanti lorsque
les quatre catégories du groupe répété sont présentes. La faisabilité ne
suffit pas à prouver l'optimalité énergétique sur cette face.

La [preuve CO](proofs/global_contrast_order.md) borne chaque contraste global
par1/(T−1) et certifie une nouvelle valeur globale rationnelle à22états.
Elle réfute une tentative de comparaison des groupes couche par couche,
sans trancher l'ordre faible des contrastes. Preuves relues et vérifications
rationnelles indépendantes.
La [preuve SA](proofs/single_active_mode_rationality.md) résout en outre
une famille infinie malgré V vide : la symétrie impose un unique couplage
invariant, B0. Une formule globale vaut à tout horizon admissible ;
contrôles exacts à3et5tours. Validation intégrale PASS :415tests et toutes les reproductions exactes.
Nouveauté historique et portée majeure restent non établies. Objectif actif.

**Valeur globale exacte en temps polynomial binaire — 11 octobre2026.**
La [preuve BX](proofs/binary_complexity_global_value.md), contre-relue par Sol,
donne un algorithme théorique polynomial dans la taille binaire complète de
m,T,r,q. Elle combine le profil canonique PB, un oracle entier convexe sur
huit comptes, l'optimisation convexe et une reconstruction algébrique certifiée.
La sortie est un polynôme minimal et un intervalle isolant pour la valeur
asymptotique IG. Aucun calendrier à q fini n'est produit.

Cette amélioration dépasse la dépendance en T numérique de UD. Aucun moteur
KP, ellipsoïde, QE ou KLL n'est implémenté : les [contrôles rationnels](experiments/round30/oracle_verification.json)
vérifient les formules sur des cas finis, séparément de la preuve générale.
Deux certificats de séparation portent sur des horizons de40et100bits sans
énumération. Les [outils classiques sont attribués](literature/round30.md).
Nouveauté historique, importance majeure externe et formalisation compilée
restent non établies ; rationalité universelle ouverte. Objectif toujours actif.
Voir la [revue30](reports/round30_review.md).

## Jalon précédent : support constant

**Un optimum global sur au plus 16 orbites — 10 octobre 2026.**
La [preuve CS](proofs/constant_support_global_optimizer.md) donne un couplage
limite optimal porté par au plus **16 orbites**, indépendamment de la mémoire
m et de l’horizon T. Une orbite peut contenir beaucoup de cellules ; cette
borne ne réduit pas à16 le nombre d’états persistants.

La [preuve PB](proofs/population_balancing_global.md) sélectionne un profil
canonique global. CS ramène ensuite la formulation UD à **17 variables réelles**
et O(T^5)contraintes quadratiques. Un témoin algébrique existe dans un corps
de degré absolument borné, et des témoins rationnels l’approchent sur le même
support. L’algorithme exact polynomial en T numérique reste théorique ; aucun
moteur d’élimination réelle n’est exécuté.

La [preuve NX](proofs/sparse_marking_rationality.md) établit aussi une nouvelle
classe de rationalité à trois tours sous deux inégalités explicites, tandis
qu’un [contre-exemple exact](proofs/canonical_two_group_rationality.md) réfute
l’égalité des contrastes optimaux entre groupes de modes.

Preuves analytiques relues et contrôles rationnels séparés. La nouveauté
historique, la portée majeure externe et la formalisation compilée restent
non établies ; voir [l’audit primaire](literature/round29.md) et
[la revue](reports/round29_review.md). La rationalité globale générale et
les optima à q fini restent ouverts. L’objectif de recherche demeure actif.

## Reproduire

Python **3.12+**, bibliothèque standard uniquement ; aucune installation nécessaire :

```bash
python3 reproduce.py
```

La commande lance les tests, régénère les certificats déterministes,
compare leurs octets aux archives puis exécute les vérificateurs indépendants. Un seul
processus enfant à la fois, limite de 600 secondes par commande. Les données
archivées ne sont pas écrasées. Versions, empreintes et mesures se trouvent dans
`experiments/results/run.json`, les manifestes des boucles et
`reports/round34_validation.log`. Les415tests passent en48.496secondes ;
la reproduction intégrale34 est PASS en233.027secondes murales.
Le nouveau lot contrôle51empreintes et rejette45certificats volontairement
altérés ; ses certificats se régénèrent aux octets identiques. Les archives
des boucles antérieures restent vérifiées par leurs propres manifestes.

La reproduction inclut les 34 cas et 4 régimes étoile antérieurs, une exclusion
globale couvrant 10 histogrammes, les 256 paires initiales, **81 témoins pondérés**
et **40 optima encadrés en rationnels**. Les implications universelles utilisent
les preuves analytiques identifiées dans chaque certificat ; les tests ne les
remplacent pas.

La sixième boucle ajoute **28 lois conditionnelles complètes**, trois calculs
adaptatifs exhaustifs et un contre-exemple séparé avec graine extérieure.
La septième couvre exactement **288 925 matrices entières**, les 36 matrices
binaires du cas témoin et **23 lois conditionnelles** supplémentaires.
La huitième certifie trois optima à quatre états sur un domaine de
**12 302 424 matrices**, par exclusion exacte des marges puis énumération,
et cinq constructions d'approximation en dimension cinq à dix.
La dixième ajoute **16 constructions à deux arrondis**, avec encadrements
rationnels de largeur 2^−192 et 85 mineurs dominants positifs recalculés
indépendamment. Ces témoins n'ajoutent aucune optimalité finie certifiée.
La onzième ajoute **12 modèles et 278 lois complètes** ; elle classe aussi
les calendriers optimaux de deux problèmes à trois tours, parmi **4 224
tenseurs**, par 144 exclusions rationnelles sur 146 types de symétrie.
La douzième ajoute trois classifications sur **120784 tenseurs**, ainsi
que deux témoins rationnels élémentaires pour les petits cas de la preuve.
La treizième ajoute **19 modèles**, 241 noyaux et 232 produits exacts,
ainsi que quatre classifications couvrant **13 183 296 tenseurs** par
quotient et exclusion analytique des marges déséquilibrées.
La quatorzième ajoute **19 modèles**, 152 noyaux et 675 produits exacts,
deux classifications couvrant **9 033 664 tenseurs**, et trois témoins
rationnels qui traitent les petits cas de la preuve générale.
La quinzième ajoute **26 modèles comprimés**, 278 noyaux et 954 cellules
représentant 52 482 labels, avec contrôle exact des probabilités par label.
La seizième ajoute **5 contrôles quadratiques**, une direction divergente,
21 multisets exhaustifs et **20 constructions commensurables** couvrant
les quatre branches de parité. Les 53 nouveaux tests contrôlent aussi
le rejet de certificats altérés en conservant certaines marges.
La dix-septième ajoute **24 constructions binaires**, un contre-exemple
à la suffisance de la variance minimale et **21 tests** supplémentaires.
La dix-huitième ajoute **4 graines ternaires**, 3 témoins limites,
9 régularisations, 2 592 calendriers de récupération et **12 tests**.
La dix-neuvième ajoute un certificat dual sur90cellules,864calendriers,
quatre témoins ternaires à cinq tours et **16 tests**.
La vingtième ajoute une famille infinie, un certificat algébrique universel,
une revue indépendante de86identités et **10 tests** supplémentaires.

La vingt et unième rend explicites les profils entiers réalisables et leur
période suffisante : par exemple27→3 pour m4,T3,r1. Elle ajoute85profils,
170réalisations,56couches génériques, une comparaison exhaustive indépendante
sur59911multisets et15tests. Elle classe aussi une sortie de face de variance
pour des profils contraints non minimaux : aucune nouvelle constante globale
ne suit de ces contre-exemples. Preuves CP dans `proofs/variance_escape.md`
et VP dans `proofs/variance_escape_profiles.md` ; audit primaire Gale1957.

Commandes individuelles :

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m experiments.run --output /tmp/finite-causal-results
python3 certificates/verify.py /tmp/finite-causal-results/certificate.json
```

## Une condition exacte d’égalité globale

Sous h>0, la [preuve EF](proofs/equal_fraction_obstruction.md) ferme la
question laissée ouverte par SE : C_s atteint la borne de norme si et
seulement si fL=fH=f et Tf est entier. La valeur est alors
c_IG²f(1−f)/2. La construction conserve toutes les marges de couche,
y compris quand rf n’est pas entier, grâce au [critère PG](proofs/two_group_parity_criterion.md)
sur huit comptes. Elle fournit un couplage limite rationnel.

Les certificats vérifient70bases, huit directions d’arêtes, trois témoins
globaux et six graines entières. Deux Farkas réfutent l’extension à tous
les profils minimaux ; vingt altérations sont rejetées. La preuve universelle
ne dépend pas des scans finis. La rationalité des classes strictes reste
ouverte ; [audit primaire](literature/round26.md), nouveauté et portée majeure
non établies, aucune formalisation compilée.

## Réplication, rationalité et séparation des profils

[RP](proofs/replication_global_rationality.md) et EP garantissent la rationalité
globale lorsque rfH est entier, à tout horizon. Trois témoins supplémentaires
aux horizons4,5,6 sont certifiés. La [borne AM](proofs/asymmetric_minimal_profiles.md)
mesure le coût du déséquilibre modal sur la grille minimale et clôt deux
classes antérieures : énergies288/107 et1567500/247501, avec une unique orbite
de profil optimal dans chaque classe. Cela n’implique pas l’unicité du couplage.

Les sections suivantes retracent les jalons antérieurs ; leurs questions
ouvertes sont à lire à la date de chaque jalon. PB/UD remplacent désormais
la liste discrète résiduelle UR/BR et sa dimension dépendant de T.

## Un domaine global de recherche beaucoup plus petit

La [preuve UR](proofs/uniform_profile_radius.md) donne pour T≥3 une borne
explicite sur tous les profils optimaux. Avec BR, il suffit d'examiner
O_T(m^(T−1)) profils à horizon fixé. Le calcul continu utilise encore
l'algorithme théorique FA ; aucun moteur d'élimination n'est exécuté.

La [preuve BP](proofs/balanced_profile_obstruction.md) calcule deux nouveaux
minima globaux et exclut les18anciens candidats irrationnels globaux :
quinze sont dominés, trois fermés rationnellement. Douze énergies à profil
fixé restent ouvertes. La [famille SE](proofs/scalar_equality_product.md),
proposée par Claude puis corrigée et vérifiée, atteint une borne explicite
pour une infinité de paramètres non commensurables. Ces résultats ne
résolvent pas la rationalité globale générale. L'[audit primaire](literature/round25.md)
attribue les outils connus ; nouveauté et importance majeure restent ouvertes.

## Un profil irrationnel à trois tours

La [preuve IP réduite](proofs/reduced_irrational_profile.md) donne un profil CP
réalisable à quatre états et trois tours dont l’énergie optimale est
irrationnelle de degré4 : E≈52.4033740715007. Un certificat algébrique
sur les54cellules et un vérificateur indépendant établissent l’optimalité.
Le couplage optimal est unique ; aucun optimum entièrement rationnel
n’existe pour ce profil. Des masses rationnelles et un dual exact donnent
néanmoins un encadrement de largeur inférieure à2^−100.

Cela réfute la rationalité de tous les profils, après le théorème à deux
tours. La rationalité des constantes globales IG reste ouverte : notre
profil est non minimal et le minimum global de sa classe vaut zéro.
L’[audit primaire](literature/round24.md) attribue les outils coniques connus ;
la nouveauté historique et la portée majeure restent non établies.
La [réduction RT–K](proofs/invariant_profile_rationality.md), proposée par Claude
puis vérifiée, garantit la rationalité pour certaines classes de profils
à petite dimension invariante.

## Rationalité à deux tours et supports optimaux

La [preuve TR](proofs/two_round_profile_rationality.md) établit la rationalité
de l’énergie optimale de tous les profils CP à deux tours. Après élimination
d’un bloc forcé nul, un programme quadratique sur deux suites triées donne
une valeur quadratique rationnelle par morceaux et un témoin rationnel.
Les constantes globales à deux tours étaient déjà connues ; TR décrit
chaque profil admissible, sans calculer l’optimum spectral à q fini.

Pour les horizons supérieurs, [AO](proofs/algebraic_profile_obstruction.md)
donne un critère de rationalité sur le support effectif d’un optimum, puis
le renforce par factorisation récursive. Un certificat impose un optimum
au bord d’une face entièrement factorisable. Une autre face échoue au
critère simple mais admet un arbre à quatre branches rationnelles.
Cela élimine de faux candidats irrationnels, sans démontrer la rationalité
générale ni produire d’exemple irrationnel.
La [famille MS](proofs/second_moment_rationality.md), proposée par Claude puis
complétée et relue, donne aussi une formule à trois branches pour certains
profils symétriques à trois tours. [OP](proofs/boundary_optimal_polytope.md)
classe tous les optima comprimés du cas de bord par un trapèze rationnel.

Les [archives](experiments/round23_algebraic/RESULTS.md) ferment233des251profils
antérieurs ;18restent ouverts. Le lot vérifie263certificats de profils
(certains se recoupent),100bases et l’arbre rationnel. Les16certificats TR
contrôlent300inégalités duales complètes. Les [textes primaires proches](literature/round23.md)
attribuent les outils classiques ; nouveauté et portée majeure restent ouvertes.

## À horizon fixé, une dimension indépendante de la mémoire

La [réduction BR](proofs/block_profile_reduction.md) équilibre les degrés dans
chaque bloc mode/type. La [preuve FA](proofs/fixed_horizon_algebraicity.md)
ramène alors chaque profil à au plus4^T masses et un bloc PSD de taille4T+1.
La constante asymptotique IG est algébrique réelle, avec un degré borné par
T seul, indépendamment de m,r et de la classe arithmétique.

Cette preuve donne un algorithme exact théorique polynomial en m numérique
à T fixé. L’élimination réelle des quantificateurs n’est pas implémentée ;
les certificats contrôlent des compressions rationnelles finies. La preuve
ne donne ni rationalité générale ni optimum général à q fini. Les outils
classiques de symétrie et d’élimination sont [attribués](literature/round22.md).
La nouveauté de l’application à IG et son importance restent ouvertes.

Le [critère MF](proofs/minimal_profile_face.md) fournit une rationalité
conditionnelle et ferme exactement un profil à douze tours sur24orbites,
sans revendiquer le minimum global sur tous les profils. Les [archives de
la boucle22](experiments/round22/notes.md) conservent les recherches négatives,
les deux revues déléguées et les commandes reproductibles.

## Une constante exacte pour une famille infinie

Pour tout r pair>=4, m=2r+1,T=3 et q≡1+3r/2 modulo3r(r+1)/gcd(r+2,6),
la [preuve FX](proofs/forced_covariance_exact.md) donne

    q³(M_q−lambda_q) →
    3r²(r+1)²(108r⁴+5r³−160r²−28r+48)
    /[16(2r+1)^5(12r⁴+13r³−12r²−18r−4)].

La [construction FC](proofs/forced_covariance_family.md) explique pourquoi
la borne scalaire est strictement trop faible : une covariance est imposée
par les incidences d'un sommet marqué. La variance minimale reste réalisable.
Un certificat sur13orbites prouve l'optimum global ; les graines entières
et IG justifient le passage à la limite. r=2 conserve la formule VO ci-dessous.

Le vérificateur indépendant prouve les identités par une borne de degré352
et353 évaluations exactes, et les signes par des coefficients positifs.
Ces arguments établissent une portée universelle, au-delà des instances
finies. Aucun optimum exact général à q fini, aucune nouveauté historique
ni formalisation compilée ne sont revendiqués.

## Une obstruction structurelle à la borne scalaire

Pour m=5,T=3,n=5q+2 et q≡4 modulo9, la [preuve VO](proofs/variance_attainment_obstruction.md)
donne q³(M_q−lambda_q)→11502/978125, strictement au-dessus de la borne
scalaire324/27875. La variance minimale est réalisable, mais aucun témoin
qui la réalise au profil minimal ne satisfait l’équation propre requise.
Le coefficient exact est certifié par une inégalité duale sur toutes les
90cellules centrales et par une récupération entière sur la classe modulo9.

Le [critère SC](proofs/symmetry_covariance_criterion.md) ramène cette condition
propre à des équations linéaires de covariance après symétrisation. Le
[contrôle ternaire à cinq tours](proofs/attainment_obstruction_notes.md)
atteint au contraire la borne dans toutes ses classes. Les [archives](experiments/round19/RESULTS.md)
contiennent les témoins, les échecs et16nouveaux tests. Délégation équilibrée :
un lot Sol6.1Max et une revue ClaudeOpus5.5High, avec modèle servi vérifié.
L’[audit primaire](literature/round19.md) attribue les outils connus ; aucune
nouveauté, percée majeure ou formalisation compilée n’est établie.

## Trois états et quatre tours : une nouvelle classe explicite

Pour n=3q+1, la [preuve TF](proofs/ternary_four_gap.md) donne la limite
de q³(M_q−lambda_q) dans chaque classe modulo4 :

| q modulo4 | Coefficient |
|---|---|
| 0 ou2 | 16/2025 |
| 1 | 0 : relaxation atteinte exactement |
| 3 | 64/10125 |

Le [lemme AC](proofs/arithmetic_curvature_bound.md) renforce la borne
énergétique générale par une variance arithmétique dans chaque couche.
La [construction](proofs/ternary_four_construction.md) réalise l’égalité
propre et fournit les graines entières dans toutes les classes.
Les déficits relatif et absolu de succès aux échelles q⁴ et q⁸ ont
coefficient quatre fois celui du tableau. Le contrat garde un encodeur
et un transducteur communs à toutes préparations et politiques adaptatives,
action avant observation, trois états persistants et horloge externe.

Les [certificats exacts](experiments/round18/RESULTS.md) couvrent quatre
graines, trois témoins limites et neuf régularisations ; un vérificateur
séparé contrôle2592calendriers. La preuve générale ne dépend pas de ces
tests finis. Les valeurs exactes générales à q fini restent ouvertes.
L’[audit primaire](literature/round18.md) attribue les outils connus ;
aucune priorité, percée majeure ou formalisation compilée n’est établie.

## Deux états : coefficient explicite pour tous les horizons

La [preuve BO](proofs/binary_odd_gap.md) calcule désormais le coefficient
asymptotique pour tout horizon impair T=2k+1 fixé et n=2q+1. Poser

    c=T/(T²−1), theta=partie_fractionnaire[k(q−k)/T],
    v=T theta(1−theta), tau=partie_fractionnaire(k theta).

Dans chaque classe modulo T, si theta>0,

    q³(M_q−lambda_q) → c²v / [2(T−4tau(1−tau)/v)].

Si theta=0, GH est atteint exactement dès le régime stabilisé. Pour
T=5, les cinq constantes sont 25/5472, 25/4288, 0, 25/4288, 25/5472.
Avec le résultat commensurable, cela couvre tous les horizons à deux
états : aux horizons pairs, la constante vaut0 pour T≡2 modulo4 et
1/(8T²) pour T≡0 modulo4. Les tailles n paires atteignent GH exactement.

La preuve exclut les profils de degrés moins équilibrés, construit une
direction propre optimale et réalise les graines dans chaque classe.
Un contre-exemple montre que marges et variance minimales ne suffisent
pas à assurer l'optimalité de l'énergie. Les 24 témoins exacts et ce
contre-exemple sont [archivés](experiments/round17/RESULTS.md).
Les valeurs exactes à q fini restent ouvertes au-delà des cas déjà résolus.
Relecture par le même agent dans cette boucle ; aucune expertise externe
ni formalisation compilée. L'[audit primaire](literature/round17.md)
attribue les outils connus et ne démontre pas la nouveauté.

## Coefficient principal de l’écart entier, à toute mémoire et tout horizon fixés

Le [théorème général](proofs/integer_gap_limit.md) établit maintenant
l’existence de la limite de q³(M_q−lambda_q) dans chaque classe d’une
période arithmétique explicite. Ici M_q est la norme minimale entière
pour n=mq+r et lambda_q la relaxation GH. La constante est donnée par
un minimum sur des profils entiers réalisables et un programme continu
d’énergie de Laplacien. Elle est strictement positive quand la relaxation
n’est pas atteignable, et nulle dans les classes d’atteinte exacte.

Le [théorème commensurable](proofs/commensurate_integer_gap.md) donne
une formule fermée pour TOUS m,T,r fixés tels que m divise Tr. Poser

    k=Tr/m, f=partie_fractionnaire[k(T−k−1)/T].

Alors, le long de tous les entiers q,

    q³(M_q−lambda_q) → C=f(1−f)/(2T²).

Si f=0, la relaxation est exactement atteinte dès que les couches sont
stabilisées. Sinon, le déficit relatif de succès est équivalent à
TC/q⁴, et son déficit absolu à TC/q^(T+4). Par exemple, C=1/81 pour
m=3,T=3,r=1 ; C=1/128 pour m=2,T=4,r=1 ; C=1/512 pour m=2,T=8,r=1.
Ces résultats concernent les probabilités optimisées, avec UN encodeur
et UN transducteur pour toutes les préparations et politiques adaptatives.
Toutes les mémoires persistantes restent comptées.

La preuve construit simultanément les nombres d’indices hauts et de
sommets marqués, corrige une obstruction de parité, puis réalise exactement
les degrés par couches. Les limites déconnectées exigent une régularisation :
un [contre-exemple](proofs/integer_gap_variational_construction.md) donne
une vraie constante 27/320 alors que le calcul local au point uniforme
ne donne que 27/640. Les profils et le support seuls ne déterminent pas
la constante de chaque calendrier.

Les preuves ont plusieurs relectures internes. L’[audit primaire](literature/round16.md)
attribue notamment le programme continu au c-optimal design connu ;
il n’établit ni priorité de la limite entière ni percée majeure.
Les valeurs exactes à q fini et la classification générale des calendriers
optimaux restent ouvertes. Aucune formalisation compilée.

## Toute mémoire et tout horizon fixés : structure et approximation asymptotique

Le [théorème général](proofs/eventual_integer_structure.md) traite les
classes entières où la relaxation GH n'est pas atteinte. Fixer m,T>=2
et 0<r<m, puis faire croître q avec n=mq+r. Pour q assez grand,
**tous les calendriers optimaux** ont des marges q/q+1 et sont portés
sur les deux couches k,k+1, où k=floor(Tr/m). Les couches comptent
le nombre de tours où un label appartient à l'un des r grands blocs.
Le seuil dépend de m,T,r : il n'est pas uniforme en l'horizon.

La [construction explicite](proofs/eventual_layer_construction.md) donne
un calendrier entier dont la norme satisfait

    lambda_q <= norme construite <= lambda_q+C/q^3,

avec C et un seuil de construction explicites ; lambda_q est l'optimum
relâché GH. Les degrés de couche de tous les optima restent à distance
bornée des degrés relaxés. Leurs profils centrés forment donc une liste
finie à m,T,r fixés, sans que cela borne le nombre de calendriers.

Pour le succès robuste optimal s_q, cela donne

    lambda_q^(-T)−s_q = O(q^(-(T+4))),
    déficit relatif = O(q^(-4)).

Ces garanties concernent les probabilités optimisées du calendrier.
Les [témoins rationnels comprimés](experiments/round15_construction/RESULTS.md)
emploient des poids fixés : leur faisabilité est vérifiée séparément,
sans leur attribuer automatiquement cette précision asymptotique.
Le même encodeur et les mêmes noyaux servent toutes les préparations
et politiques adaptatives, avec m états persistants, temps externe et
action avant observation. La preuve universelle n'utilise pas les tests
finis comme prémisses.

La preuve est relue ; l'[audit primaire](literature/round15.md) attribue
les outils connus sans établir la nouveauté. Le résultat ne calcule pas
l'optimum exact de chaque classe obstructive ni un seuil structural
minimal. Aucune formalisation compilée ni percée majeure certifiée.

## Deux états, quatre tours : valeur exacte et tous les calendriers optimaux

La [preuve globale](proofs/binary_four_round_global.md) résout le contrat
robuste pour tout n : un même encodeur et les mêmes noyaux fonctionnent
pour toutes les préparations et toutes les politiques adaptatives, avec
action avant observation, deux états persistants et temps externe.

Pour n=2q+1, q>=1, tous les calendriers optimaux sont, à symétries près,
les tenseurs dont les seules cellules non nulles sont

    A_01=1, A_02=A_13=u, A_03=A_12=v,
    A_023=A_123=1, u+v=q−1, u,v entiers non négatifs.

Les indices donnent les tours dont le label appartient au grand bloc.
Tous les partages u,v ont la même valeur ; ils donnent exactement
floor((q−1)/2)+1 calendriers distincts modulo les symétries. La preuve
exclut d'abord les marges déséquilibrées et les cellules extérieures aux
couches2/3, puis résout le domaine restant. Elle couvre tous les noyaux
par la forme normale, sans extrapolation d'une recherche finie.

Pour q>=2, poser h=q−1 et N(y)=h+2y−h y^4. La racine admissible unique
y>1, N(y)>0 de N(y)^4(h+y)=y^8(h+2y+y^5) donne x=N(y)/y^4 et

    succès optimal = 1/[(x+h)(h+y)(h+2y)(x+h+y)].

L'erreur TV minimax est un moins ce succès. Pour n=3, le succès vaut
(9−sqrt(17))/32 ; pour n=2q pair, q^(-4) ; n<=2 permet la reproduction exacte.
Les poids x,1,y normalisés dans les blocs donnent les noyaux optimaux réels.
Les [19 modèles rationnels](experiments/round14_models/RESULTS.md), jusqu'à
201 préparations, approchent leur optimum à moins de 2^−96 en succès.
Le [vérificateur séparé](certificates/binary_four_round_models.py) recalcule
les probabilités, transitions, racines et bornes de Rayleigh.

Les cas n=9 et11 sont aussi [certifiés par énumération](proofs/binary_four_round_counterexamples.md).
L'[audit primaire](literature/round14.md) attribue les outils connus mais
n'établit pas la priorité de cette classification. La preuve analytique
est relue dans la session ; aucune formalisation compilée ni percée majeure
certifiée. Les optima entiers exacts à q fini restent ouverts pour les
paramètres généraux ; leur coefficient asymptotique est traité ci-dessus.

## Toute mémoire et tout horizon : une borne exacte et ses classes d'atteinte

La [preuve générale](proofs/general_horizon_integer_margins.md) détermine
le minimum de la norme tensorielle sur les tenseurs réels non négatifs
dont **toutes les marges sont entières**, pour toute taille m et tout
horizon T>=2. Elle classe tous les cas d'égalité et caractérise ceux qui
admettent un calendrier entier, donc un simulateur réellement optimal.
Les marges entières sont essentielles à cette relaxation.

Pour n=mq+r, q>=1 et 0<r<m, poser l=m−r, puis

    k=floor[T r(q+1)/n], b=T r(q+1)−nk, a=n−b.

Alors le succès robuste s est au plus lambda^(-T), où

    lambda=max_(z>0) (a z^k+b z^(k+1))/(l+r z^T).

Une unique racine positive z>1 d'un polynôme explicite donne ce maximum.
La borne est atteinte par un calendrier entier **si et seulement si**

    Tr divise ka et Tl divise (T−k)a.

Une construction cyclique fournit alors les partitions et les noyaux.
Tous les minimiseurs de la relaxation ont des marges q/q+1 et portent
sur les deux couches adjacentes k,k+1, avec degrés constants dans chaque
couche. La preuve établit ces contraintes sans les supposer au départ.
Les minimiseurs peuvent appartenir à plusieurs orbites distinctes.

La borne améliore strictement l'ancienne borne entropique lorsque b>0.
Quand les divisibilités échouent, l'optimum entier est strictement inférieur
à lambda^(-T), et sa valeur générale reste ouverte. Les cas m|n, n<=m
ou T=1 gardent leurs formules élémentaires précédentes.

Les [19 témoins rationnels](experiments/round13_models/RESULTS.md) ont
un succès distant de moins de 2^−80 de leur borne supérieure calculée.
Le [vérificateur indépendant](certificates/integer_margin_horizon.py)
contrôle probabilités, transitions, marges et encadrements. Les garanties
sur toutes préparations et politiques reposent sur la preuve analytique
et le contrat commun E,Q, avec m états persistants, temps externe et
action avant observation ; aucune mémoire partagée extérieure.

En parallèle, les cas à deux états n=5/7 et T=4/5 sont
[classés exactement](proofs/binary_horizon_counterexamples.md), avec
respectivement 1,2,2,2 orbites optimales. Ils réfutent la simple répétition
d'un optimum à deux tours pour obtenir un optimum à quatre tours.
L'[audit primaire](literature/round13.md) attribue le cas matriciel T=2
et les outils classiques. L'originalité de l'extension T>=3 et son
importance scientifique restent non établies ; aucune formalisation compilée.

## Deux états, trois tours : optimum exact pour tout nombre de préparations

La [preuve globale](proofs/binary_three_round_corners.md) résout le contrat
robuste à deux états et trois émissions pour tout n. Le même encodeur et
les mêmes noyaux doivent fonctionner pour toutes les préparations et toutes
les politiques adaptatives ; le temps est externe, sans mémoire cachée.

Pour n=2q, le succès optimal vaut q^(-3). Pour n=2q+1, un calendrier
optimal se décrit par un tenseur 2×2×2 : ses deux coins sont nuls, ses
trois cellules à un bit égal à1 contiennent a_i labels et leurs compléments
a_i+1 labels, où les a_i sont les trois entiers les plus équilibrés de
somme q−1. C’est l’unique orbite optimale, à permutations des tours et
échanges des deux états près. Sa [valeur exacte](proofs/binary_three_round_construction.md)
s’obtient par une seule équation scalaire à racine positive admissible unique.
L’erreur TV est un moins ce succès ; n<=2 permet la reproduction exacte.

L’équilibre des marges et l’absence des coins sont démontrés sur **tous**
les concurrents. Une estimation de concavité compare l’écart d’arrondi
au coût strict d’un coin ; deux comparaisons rationnelles traitent les
petits cas. Le théorème est entièrement analytique et ne repose pas sur
une extrapolation numérique. La [relaxation réelle à marges entières](proofs/binary_three_round_relaxation.md)
est atteinte par un tenseur entier exactement lorsque q≡1 modulo3.

En complément, les certificats classent exactement les cas n=9,11,13 :
120784 tenseurs, 3185 types, 3182 exclusions rationnelles. L’[audit de
textes primaires](literature/round12.md) attribue les outils connus et
n’établit ni priorité ni percée majeure. Aucune formalisation compilée.

## Mémoire minimale à tout horizon, jusqu’à une erreur TV de 3/4

Dans le contrat robuste avec un même encodeur et un même simulateur pour
toutes les préparations et politiques adaptatives, noter s le succès de
reproduire tout le transcript ; l’erreur est 1−s. Pour T>=2 et n>m, poser
`D=T(n−m)`. La [preuve générale](proofs/sparse_memory_threshold.md) donne

\[
D<n:\quad s=\frac{1}{4\cos^2(\pi/(L+2))},
\qquad L=\left\lceil\frac{n}{n-D}\right\rceil.
\]

Le seuil est exact : s est supérieur, égal ou inférieur à 1/4 selon que
D est inférieur, égal ou supérieur à n. La construction utilise des
chemins dont les collisions sont réparties entre les tours. Toutes les
mémoires persistantes sont comptées parmi les m états ; le temps est externe.

Cela détermine le nombre minimal d’états pour **toute tolérance TV entre
0 et 3/4**, et tout T>=2. Pour epsilon<3/4, définir
`K=max{a>=1 : 1/[4cos²(pi/(a+2))]>=1−epsilon}`. Alors

`m_min=ceil(((T−1)n+ceil(n/K))/T)`.

Au bord epsilon=3/4, `m_min=ceil((T−1)n/T)`. Par exemple, pour 100
préparations et 10 tours, l’erreur au plus 2/3 exige exactement **93 états** ;
l’erreur au plus 1/2 en exige **95**. Les tolérances rationnelles admettent
des noyaux rationnels réalisateurs. Le résultat spectral du chemin est
connu (Zhang–Li–Guo) et explicitement attribué ; le coloriage et le transfert
au modèle contrôlé sont prouvés. L’[audit](literature/round11.md) présente
ce résultat comme une application, sans annoncer une percée spectrale.

Au-delà de ce régime, répéter une partition d’un calendrier optimal à deux
tours ne suffit pas : deux [contre-exemples certifiés](proofs/three_round_counterexample_notes.md)
à trois tours et deux états le prouvent pour cinq et sept préparations.
Les calendriers gagnants sont classés ; leurs valeurs exactes sont
désormais données par la formule scalaire de la douzième boucle. Le cas
deux états et trois tours est désormais résolu ci-dessus ;
la structure pour tous les paramètres finis reste ouverte. La structure
éventuelle à mémoire et horizon fixés est établie ci-dessus.

## Une constante exacte dans chaque dimension à deux tours

Pour la source qui répète un symbole pendant deux tours, le problème de
mémoire se réduit au minimum M(n,m) de la norme d’une matrice entière
non négative m×m de somme n. Pour chaque m et n=mq+r, avec 0<r<m, la [preuve de stabilité](proofs/eventual_integer_balance.md)
établit que **tous les minimiseurs ont des marges équilibrées** dès
que `q>=Q(m)=64m(4m)^(2m)`. Le seuil est explicite et très grossier.

La borne relâchée lambda est connue. Poser `g=min(r,m−r)`,
`l=max(r,m−r)` et `d=1` si r<m−r, sinon d=0. Au-delà du seuil,

- si l divise g(q+d), l’écart M−lambda est nul ;
- dans chaque autre classe arithmétique, `M−lambda=Theta(q^(-3))`.

La perte relative de succès est donc exactement d’ordre q^(-4) dans
chaque classe obstructive, et son écart absolu d’ordre q^(-6).
La [preuve de la dixième boucle](proofs/sharp_integer_gap_asymptotics.md)
détermine désormais la constante. Fixer la classe `eta=g(q+d) mod l>0`
et poser `k=min(eta,l−eta)`. Alors

\[
q^3(M-\lambda)\longrightarrow
C_\eta=\frac{l^2k(l-k)^2}{m^3(l^2-gk)}.
\]

Ici lambda est la racine positive de `z²−(F−t)z−Dt`, avec
`D=q+d`, `F=2q+1−D`, `t=gD/l`. Les constantes du déficit relatif et de
l’écart absolu de succès sont toutes deux `2C_eta`, aux échelles q⁴ et q⁶.
La formule retrouve 4/81 à trois états et donne 9/128 à quatre états.

Une construction explicite à deux arrondis réalise cette constante et
approche l’écart entier à un facteur tendant vers **un**. Tous les minimiseurs
finissent aussi par équilibrer leurs sous-degrés croisés ; le seuil de cette
propriété supplémentaire est existentiel. Aucun équilibre ni aucune symétrie
des concurrents n’est supposé au départ. Trois relectures internes ont
contrôlé la preuve générale ; une dérivation séparée traite quatre états.
L’[audit des textes primaires](literature/round10.md) distingue ces résultats
des outils connus. La priorité et l’importance scientifique restent non
établies. Cette constante concerne T=2 ; la formule tous horizons ci-dessus
traite un autre régime de paramètres.

## Une approximation constructive en dimension générale

À deux tours, écrire n=mq+r et noter lambda la borne spectrale de la
relaxation à marges entières. Cette borne et ses cas d'égalité sont
[connus depuis un préprint de juillet2026](literature/round8.md).
Le [transfert explicite](proofs/dimension_general_extrema.md) caractérise
quand la divisibilité permet une réalisation entière exacte.

Lorsque cette divisibilité échoue, la
[nouvelle preuve quantitative du laboratoire](proofs/integer_gap_asymptotics.md)
construit une matrice entière symétrique telle que, pour q>2m,

`0 <= M(n,m)−lambda <= 1/[4q²(q−2m)]`.

En particulier, pour q>=4m, le succès robuste satisfait
`1−q^(-4) <= s/lambda^(-2) <=1`. Les familles cubiques à trois états
montrent que la puissance est optimale : le déficit relatif multiplié
par q⁴ tend vers8/81. La constante générale du majorant n'est pas
présentée comme optimale. La construction préserve exactement les marges
et la symétrie ; un argument classique de perturbation contrôle le résidu.

Ce résultat concerne le succès résiduel, avec une erreur TV égale à1−s.
Son originalité reste non établie par l'audit borné. La preuve est relue
et complétée par des certificats rationnels, sans formalisation compilée.

## Un même simulateur et un même encodeur pour toutes les préparations

La source peut être préparée en n'importe quel symbole i et doit le répéter
pendant T tours. Un canal fixé E(s|i) transmet cette préparation dans les
**m états de mémoire comptés**. Le simulateur ne reçoit ensuite que les actions
courantes et le temps ; ses noyaux sont communs à toutes les préparations.
Le canal initial est la seule information autorisée sur i, sans graine commune
extérieure. Cette initialisation diffère du modèle à préparation fixe ci-dessous.

La [forme normale robuste](proofs/preparation_robust_encoding.md) donne
T partitions successives, y compris celle de l'encodeur. Elle conduit à une
[classification complète](proofs/robust_two_round_spectrum.md) :

**La mémoire dynamique bat strictement toute mémoire latente fixe exactement
si T>=2, n>m et m ne divise pas n.** Dans tous les autres cas, leurs erreurs
minimax coïncident. Le même encodeur et les mêmes noyaux couvrent toutes les
lois initiales p via E#p, et toutes les politiques adaptatives de l'interface
modulaire.

Écrire n=mq+r. Avec
`S=(m-r)q log q+r(q+1)log(q+1)`, le succès robuste maximal s satisfait
`s<=exp(-TS/n)`. Lorsque n>m et r>0, cette borne est atteinte exactement si
**n divise T r(q+1)**. Une construction cyclique rationnelle atteint alors
l'optimum. À n,m fixés, [s est équivalent à exp(-TS/n)](proofs/robust_capacity_asymptotics.md).
L'erreur est 1-s ; elle tend vers un lorsque n>m, malgré l'avantage dynamique.

À deux tours, une matrice entière A décrit les intersections des partitions,
et le succès optimal est `1/min ||A||₂²`, pour A de taille m×m et de somme n.
L'[optimum est fermé lorsque n<2m](proofs/robust_two_round_spectrum.md), par
une forêt de chemins équilibrés. Il est aussi fermé pour
[deux états et tout n](proofs/robust_two_state_two_round.md).
La [classification à trois états](proofs/integer_matrix_extrema.md) résout
désormais tout n à deux tours : deux familles quadratiques, deux familles
cubiques, plus les cas divisibles et les petits cas. L'équilibre des marges
est démontré dans ces familles ; il n'est pas supposé pour les exclure.
Pour [trois symboles et deux états](proofs/robust_three_labels.md), tous les
horizons sont résolus par trois formules selon T modulo trois.

Pour n=7,m=3, la norme carrée optimale est la plus grande racine de
`z³−11z²+33z−16`, environ 5,71871. Elle bat strictement le minimum
`3+2sqrt(2)` obtenu en imposant des intersections de taille au plus un.
Les coefficients entiers supérieurs à un sont donc nécessaires ici.
La [vérification exhaustive](experiments/round7/RESULTS.md) couvre tous
les cas n=7,…,12, sans retirer de lignes ou colonnes vides.

Pour tout m>=3, la famille n=m²−1 a également un
[optimum exact et tous ses minimiseurs](proofs/near_square_integer_extrema.md).
Cette preuve adapte explicitement un argument connu de Cioabă–Gupta–Marques.
L'[audit ciblé](literature/round7.md) distingue ces antécédents des résultats
entiers étudiés ici ; la priorité de la classification 3×3 reste non établie.

| Préparations n | États m | Tours T | Erreur robuste optimale |
|---:|---:|---:|---:|
| 3 | 2 | 2 | (sqrt(5)-1)/2 |
| 4 | 3 | 2 | 1/2 |
| 8 | 5 | 2 | 2/3 |
| 3 | 2 | 3 | 3/4 |

Une graine commune indépendante de la préparation et accessible pendant tout
l'horizon change la valeur : le succès devient **min(1,m/n)** pour tout T.
Cette graine tient lieu de mémoire extérieure et n'appartient pas au budget
principal. À n3,m2,T3, les succès sont 1/8 avec mémoire fixe, 1/4 avec mémoire
dynamique et 2/3 avec cette ressource extérieure. Les trois lois sont comparées
sans présenter la troisième comme une compression physique à deux états.

L'[audit](literature/round6.md) a trouvé une couverture explicite du calcul
spectral par les pondérations alpha-normales de Lu–Man. La
[réduction aux hypergraphes](proofs/partition_hypergraph_bridge.md) attribue
cet outil, y compris sa version pondérée et son lien au coût diagonal ancien.
Le minimum spectral du chemin est également classique. Ces applications ne
sont pas annoncées comme des découvertes spectrales ; l'antériorité de la
réduction opérationnelle et des optimisations entières reste à examiner.

## Une préparation fixe à la fois : seuil pondéré du gain dynamique

Une source tire X selon p_1>=...>=p_n>0, puis le répète pendant T tours.
Le simulateur dispose de m états persistants, de l'heure externe et de noyaux
joints émission/transition arbitraires dépendant du temps. Pour chaque p,T,
il utilise un seul modèle pour toutes les politiques adaptatives de l'interface
modulaire ; il peut dépendre de p et de T.

À **tous les horizons**, un optimum remplit les poids dans leur ordre décroissant :
un préfixe plein, au plus un poids partiel, puis des zéros. Cette
[réduction par majorisation](proofs/majorization_prefix.md) s'appuie sur la
concavité du coût diagonal et reste valable sans uniformité.

Lorsque **n=m+1**, l'optimum global est une étoile pour tout T>=2 : seule une
paire reliant le poids partiel à un poids plein partage un état à chaque pas.
Pour chaque allocation entière des rencontres, une équation monotone suffit.
Pour trois labels et deux états, deux allocations voisines d'une solution
continue suffisent à trouver l'optimum entier.

Le [critère exact](proofs/nonuniform_one_missing_state.md), pour m>=2, est

\[
\exists T\ge2:\ E_{\rm dynamique}<E_{\rm statique}
\quad\Longleftrightarrow\quad p_{m-1}<p_m+p_{m+1}.
\]

Ainsi, pour trois labels, la mémoire dynamique peut aider exactement lorsque
le poids le plus lourd est **strictement inférieur à 1/2**. Au seuil d'égalité,
la mémoire fixe reste optimale à tous les horizons. Pour `(9/20,3/10,1/4)`,
les certificats montrent un premier gain à T=6 : T=3,4,5 sont encore statiques,
et T=2 l'est pour toute loi. Le résultat compare toutes les mémoires fixes
à m composantes, pas seulement un modèle choisi pour la comparaison.

Pour **tous n>m et p fixés**, les étoiles sont globalement optimales à horizon
suffisamment long. Leur allocation est généralement inégale. Définir c par
`sum_(i<=m) max(p_i,c)=1`, puis `B=sum_(i<=m) log(c/p_i)_+`. Alors

\[
1-\sum_{i=1}^m p_i-E(p,m,N+1)
\sim\frac{cB\,e^{-1-B/2}}{N}\left(\frac{B}{N}\right)^N.
\]

La fraction des rencontres avec le plein i tend vers `log(c/p_i)_+/B`.
Voir [structure éventuelle](proofs/nonuniform_long_horizon.md) et
[allocation et préfacteur](proofs/nonuniform_allocation.md). Il s'agit d'une
suite d'optima réoptimisés à chaque horizon, avec p,m fixés dans la limite.

Les [certificats pondérés](experiments/round5/RESULTS.md) distinguent 27 optima
statiques et 13 gains dynamiques parmi 40 instances. Un témoin de TV393/1600
bat aussi toute la classe des calendriers équilibrés pour `(1/2,1/4,1/4),T=3`.
L'[audit primaire](literature/round5.md) et la [revue](reports/round5_review.md)
distinguent les conséquences connues du rang un des résultats candidats.

## Cas uniforme à horizon long : tous les couples alphabet–mémoire fixés

Pour **tous n>m fixés**, un [nouveau théorème](proofs/long_horizon_star.md)
caractérise un simulateur globalement optimal dès que l'horizon est assez long :
il reproduit exactement m masses diagonales, ajoute une masse partielle et
répartit les ambiguïtés avec ce dernier symbole aussi également que possible.
Il suffit alors de résoudre une équation scalaire monotone. Le résultat
couvre tous les noyaux joints à m états dépendant du temps.

Si E est l'erreur optimale, N=T−1 et B=m log(n/m), le gain F=1−m/n−E vérifie

\[
F\sim\frac{\log(n/m)\,e^{-1-B/2}}{N}\left(\frac{B}{N}\right)^N.
\]

L'erreur tend donc vers **1−m/n** ; le petit avantage restant décroît plus vite
que toute exponentielle fixe. Cela quantifie la perte de précision lorsque
la même information doit être maintenue de plus en plus longtemps.

Un critère fini certifié sélectionne déjà cette classe aux paramètres
`(n,m,T)=(5,2,6),(8,2,11),(12,2,15),(8,3,12)`. Ces seuils sont suffisants
pour ces instances ; leur minimalité et leur validité à tous les horizons
suivants ne sont pas déduites des seuls certificats. L'existence d'un seuil
valable pour tous les horizons suivants est démontrée analytiquement.

## Capacité mémoire : caractérisation générale et seuils exacts

Pour reproduire K mots constants avec m états pendant T=N+1 tours, notons C
la masse initiale totale minimale permettant de donner une unité à chacune
de ces diagonales. Cette masse non normalisée est un outil de calcul ; les
simulateurs physiques restent des lois normalisées.

Écrivons K=mq+r, avec 0<=r<m. La [borne de capacité](proofs/entropy_capacity.md) est

\[
C\ge A=K\exp\!\left(\frac{N}{K}[(m-r)q\log q+r(q+1)\log(q+1)]\right).
\]

Pour K>m et r>0, **l'égalité a lieu exactement lorsque K divise Nr(q+1)**.
Un calendrier de partitions équilibrées réalise alors A avec des probabilités
rationnelles. Sur une source uniforme de taille n=A, l'erreur TV optimale
de tous les simulateurs à m états vaut exactement **1−K/n**. Ces optima
se transfèrent à toutes les politiques adaptatives de l'interface modulaire
définie ci-dessous, avec un même simulateur.

| Symboles cibles n | États m | Tours T | Erreur optimale |
|---:|---:|---:|---:|
| 8 | 3 | 3 | 1/2 |
| 12 | 2 | 4 | 3/4 |
| 24 | 4 | 4 | 3/4 |
| 540 | 2 | 6 | 107/108 |

Les quatre lois complètes sont recalculées par un
[vérificateur indépendant](certificates/cyclic_capacity.py). L'optimalité
universelle repose sur la preuve analytique, pas sur ces seules instances.
Ces exemples sont des seuils d'impossibilité de compression précise ; une
erreur proche de un n'est pas une bonne approximation.

Pour n,m,T quelconques, une [caractérisation exacte](proofs/diagonal_capacity.md)
réduit l'optimum uniforme à un ensemble fini d'histogrammes de partitions,
un programme convexe par histogramme et une recherche scalaire. Le choix
global des partitions reste combinatoire. Le dual entropique fournit des
certificats rationnels complets pour les exclusions strictes : leur contrôle
utilise uniquement des puissances entières et couvre chaque histogramme.
À n=5,m=2,T=3, le certificat et un témoin donnent

\[
\frac{544681}{1000000}<E_{5,2,3}\le\frac{525509}{964800}.
\]

L'écart est inférieur à un millionième. Une [preuve séparée](proofs/round4_frontier.md)
donne l'optimum exact `(21 sqrt(21)-69)/50` et s'étend à n=m+3,T=3.
La programmation géométrique et sa dualité sont des outils connus ; l'
[audit](literature/round4.md) compare aussi les factorisations stochastiques
en produits de matrices et leurs bornes de troncature.

Même lorsque la condition de divisibilité échoue, une construction explicite
a un coût à moins d'un facteur **1,061476** de la borne universelle. À K,m
fixés, le vrai rapport coût/borne tend vers un, avec écart O(1/N). Le
[taux de croissance exact](proofs/capacity_asymptotics.md) donne une séparation
exponentielle des coûts de couverture entre mémoire dynamique et mémoire fixe.

## Familles résolues à tous les horizons : un ou deux états manquants

Une source tire un symbole uniforme parmi **m+1** possibilités et le répète
pendant T tours. Nous déterminons l'erreur TV minimale de **tous** les
simulateurs à m états, avec noyaux joints émission/transition dépendant du temps.
La mémoire, l'horloge externe et l'initialisation sont explicitement comptées.
Une réduction prouvée remplace tout simulateur par des partitions successives
des labels ; l'optimum répartit les ambiguïtés aussi également que possible
entre les m états. Il ne suppose pas une partition fixe.

Pour **T=mk+1**, k>=1, soit t l'unique racine admissible de

\[
(m+1)t^{k+1}-(m-1)t-1=0.
\]

L'erreur optimale est

\[
E_{m+1,m,T}=\frac1{m+1}-\frac{(1-t)^T}{1+(m-1)t}.
\]

Les autres horizons sont résolus par une équation scalaire monotone unique.
La [preuve générale](proofs/one_missing_state.md) donne les paramètres du
simulateur et la borne inférieure sur tous les noyaux. Une
[bijection causale](proofs/partition_refresh.md) transfère exactement ce
minimum au problème contrôlé `y_t=X+u_t mod (m+1)`, après révélation initiale
de X : **un seul Q convient à toutes les politiques adaptatives**.

Le premier cas qui sépare mémoire fixe et mémoire mise à jour est n=3,m=2,T=3 :

| Classe de simulateurs | Erreur optimale réelle |
|---|---:|
| Deux états conservés comme variable latente fixe | `2^(2/3)-2^(1/3)` ≈ 0,327480 |
| Deux états pouvant évoluer | `(13 sqrt(13)-41)/18` ≈ 0,326231 |

Le témoin entièrement rationnel **47/144** bat déjà tous les mélanges de deux
produits. Les optima et leur comparaison sont analytiques ; les certificats
recalculent séparément les lois et les erreurs des témoins. Voir la
[preuve à trois symboles](proofs/dynamic_three_symbol.md), le
[théorème des mélanges statiques](proofs/round2_candidates.md) et les
[résultats reproductibles](experiments/round2/RESULTS.md).

Le résultat statique est plus large : pour n,m,T quelconques, l'optimum parmi
les mélanges de m produits admet des supports disjoints et une formule explicite
pour la cible uniforme. L'optimum **dynamique** n'est pas résolu pour tous n,m.

Une [extension relue](proofs/round3_notes.md) résout aussi **n=m+2**, tous horizons,
avec un label ignoré à l'optimum. À n=4,m=2,T=3, elle donne
`(17 sqrt(17)-55)/32`. Le témoin rationnel **17/36** est vérifié par deux calculs
distincts. La frontière n=m+3 est également résolue à T=3 par une
classification de toutes les paires de partitions ; l'argument à un seul bloc
ambigu ne suffisait pas à la résoudre.

**Statut scientifique :** énoncés démontrés et relus en interne ; contribution
candidate dans le périmètre audité, priorité non établie. Les travaux antérieurs
couvrent déjà le cas à un état et plusieurs mécanismes de partition. L'
[audit précis](literature/round2.md) expose les différences de métrique,
d'initialisation, d'horizon et de classe de simulateurs.

## Premier jalon conservé comme contrôle

La source émet un bit équitable X, puis répond à chaque action binaire u par
« u=X ». Elle mémorise X dans **deux états**. Pour un seul simulateur Q à
**un état**, commun à toutes les politiques adaptatives, l'infimum d'erreur TV
sur le transcript de T tours vaut, pour T>=2,

\[
\varepsilon_T=\frac12-\left(1-2^{-1/T}\right)^T.
\]

L'horloge est externe ; Q n'a ni accès à ses anciennes sorties ni graine
persistante gratuite. Sur les réels, le minimum est atteint. Sur les rationnels,
c'est un infimum non atteint, approché par les modèles certifiés. Deux états
permettent une simulation exacte. Si Q doit conserver exactement la première
marginale uniforme, son erreur minimale reste 1/2.

À T=2, les paramètres rationnels `p=2/3, x=3/4, y=1/4` donnent **5/12 < 1/2** :
conserver les marginales était une restriction injustifiée dans la conjecture
initiale. L'optimum `sqrt(2)-1` est déjà couvert par
[Aaronson et al. (2013), Eq.(19)](https://arxiv.org/pdf/1307.3953v2) et
[Ganardi (2022), Th.3.3](https://group.paterek.info/assets/phd_ganardi.pdf),
après réduction à l'approximation d'une loi diagonale par un produit.
Pour tout T, la région diagonale pertinente est déjà caractérisée par
[Kubjas–Rosen, Th.4.1](https://arxiv.org/pdf/1407.3254v2), reprise par
[Kahle et al., Th.4.1](https://arxiv.org/pdf/1605.01678v2).
La formule est une optimisation élémentaire sur cette région ; elle est
conservée comme contrôle, sans revendication de découverte.

| Horizon T | Infimum, valeur indicative | Statut numérique |
|---|---:|---|
| 2 | 0,41421356… | encadrement rationnel exact |
| 3 | 0,49122000… | encadrement rationnel exact |
| 4 | 0,49935920… | encadrement rationnel exact |
| 5 | 0,49996365… | encadrement rationnel exact |
| 6 | 0,49999831… | encadrement rationnel exact |

La preuve générale traite **tous** les noyaux à un état. Les cinq calculs
finis vérifient les approximants et leurs encadrements ; ils ne prouvent pas,
à eux seuls, l'optimisation universelle. Voir [la preuve](proofs/memory_minimax.md).

## Contrôles et composition

- Le contrôle a→a, b→c, c→b avec C(a)=C(b)=0, C(c)=1 reproduit le minimax
  **1/2 au prochain pas**, lorsque le prédicteur ignore le label de préparation.
- Identité, renommage, lumping exact, perte de corrélations, états inaccessibles,
  histoires nulles, randomisation, initialisation et post-sélection sont testés.
- **14 cas certifiés**, dont une famille où un feedback de deux états fait
  passer l'erreur ouverte de `2^(1-T)` à 1. Une garantie ouverte n'est donc
  pas préservée par un adaptateur causal arbitraire.
- **256 paires** de tables terminales binaires dans un espace précisément
  défini sont énumérées : **32 gains adaptatifs**, ratio maximal 2. Aucune
  minimalité sur tous les processus stochastiques n'est affirmée.

Le calcul exact est une DP sur masses sous-normalisées. Le vérificateur
réénumère l'arbre d'expériences et les chemins cachés sans importer cette DP.
La [sémantique](proofs/semantics.md) justifie les politiques déterministes,
le couplage local/global et le petit calcul de transformations. Les
[bornes de feedback](proofs/adaptivity.md) comptent séparément la mémoire
du contrôleur, de l'adaptateur et de l'enregistreur final.

## Lire et poursuivre

- [Question et quantificateurs](RESEARCH_QUESTION.md)
- [Sources](literature/sources.md), [matrice](literature/comparison.md),
  [sélection des trois candidats](literature/candidates.md),
  [audit OpenAI au commit fixé](literature/openai_audit.md)
- [Registre des affirmations](reports/claims.json),
  [revue mathématique et des certificats](reports/review.md),
  [revue bibliographique](reports/literature_review.md)
- [Rapport du jalon](reports/milestone.md), [état reprenable](STATE.md)
- [Revue de la deuxième boucle](reports/round2_review.md),
  [audit ciblé](literature/round2.md), [preuve générale](proofs/one_missing_state.md)
- [Revue du troisième jalon](reports/round4_review.md),
  [audit de capacité et revue asymptotique](literature/round4.md),
  [archives de la quatrième boucle](experiments/round4/RESULTS.md)

Le dépôt local est isolé du Git parent et n'a aucun distant. Aucune licence
de diffusion n'a été ajoutée : décision réservée au propriétaire. Le patch
du premier commit est généré dans `reports/first-milestone.patch` (hors suivi Git).


Validation78 finale PASS : sept nouvelles interfaces réellement exécutées depuis
le lanceur global en66.030s ; quatre étapesIC et cinq
groupes de contre-revue,18mutations rejetées. Les4206fichiers historiques hors
sixsuivis et258affirmations antérieures sont conservés ; registre261,
inventaire4326empreintes vérifiées avant ET après rejeu. Le premier échec
d’empreinte et le premier rejeu partiel par interface d’import sont archivés,
puis les sept contrôles sont réexécutés sous le gel final. Aucune feuille
mathématique gelée n’est modifiée pour ces corrections.

Deux appels publicsClaude78 terminés, timeout3600s chacun. Après le premier
gel78, l’accord humain précis pour le seul prompt74 est reçu ; consultation
séparée79 lancée via WSL,Opus5.5High,timeout3600s,sans autre fichier ni outil.
Elle est encore en cours et n’est pas une dépendance des preuves78.
Borne universelle32 et degré maximal certifié6 inchangés ; objectif majeur
actif, non atteint. Voir reports/round78_validation.json.
