# Revue contradictoire — dix-neuvième boucle

10 octobre2026. Base9dfacdb569c843fa793d4865e66ab17174c706a9, état propre.
Objectif majeur actif ; aucun push, publication ni formalisation compilée.

## Résultat principal et portée

La conjecture « au profil minimal, les degrés et la variance minimale peuvent
toujours être complétés par l’équation propre » est réfutée par m5,T3,r2,
q≡4 modulo9. VO.3 force une covariance à34/81, alors que l’équation propre
exige188/405. Cet écart vaut2/45 pour tout B de la face concernée.

Un témoin B* de63cellules et un certificat dual valable sur les90cellules
centrales donnent la constante exacte11502/978125, supérieure à324/27875.
L’optimum énergétique B* conserve la variance minimale : l’obstruction ne
force donc pas une augmentation de variance. La preuve exclut tous les
profils non minimaux, construit une graine et un incrément9 et applique
IG après régularisation. La limite porte sur toute la classe q≡4 modulo9,
pas sur une grille de noyaux ni uniquement sur la suite de graines brute.

Le contrôle m3,T5,r1 atteint au contraire AC dans ses cinq classes. Les
valeurs pour t=(q−3) modulo5 sont0,25/5184,175/41472,175/41472,25/5184.
Les deux résultats concernent le coefficient asymptotique q³(M_q−lambda_q),
avec paramètres fixés. Les valeurs exactes générales à q fini restent ouvertes.

## Délégation et revues

Deux lots, conformément à la répartition demandée : un sous-agent Codex
**gpt-6.1-sol Max** et une revue **Claude Opus5.5 High** via CLI WSL.
Aucun agent Astra délégué dans cette boucle.

Sol a construit les témoins m3,T5 et leur programme de vérification séparé.
Il a ensuite contrôlé indépendamment les90cellules étiquetées de VO,
les15coordonnées inverses et l’écart entre les trois bornes. Son script de
revue ne charge pas le générateur ni le vérificateur parent. Il a enfin
relu SC, après la précision sur les deux valeurs identiques par type dans
tous les modes. Les archives sont dans round19_obstruction, lot figé.
Il s’agit de revues par agents distincts, pas d’une expertise humaine externe.

Claude a reçu la tâche et les deux documents explicitement autorisés par
l’utilisateur : RESEARCH_QUESTION.md et proofs/integer_gap_limit.md. L’envoi
initial avait été refusé par le contrôle automatique ; l’autorisation explicite
reçue couvre ce périmètre. La commande de cette boucle désactive les outils,
fixe --model claude-opus-5-5 et --effort high, et limite le processus à590s.
Succès code0 en433,886s ; modelUsage confirme claude-opus-5-5, providerfirstParty.
Les coûts exposés par la CLI sont des estimations au tarif catalogue, pas une
preuve de facturation effective. Commande, prompt, réponse et SHA256 conservés.

Sa contribution retenue est SC : après symétrisation, tester dim(W^G)−1
covariances orthogonales suffit et est nécessaire pour compléter la variance.
Deux corrections de la réponse brute sont explicites : dimension1 est une
condition suffisante, pas nécessaire ; si la fraction de la somme est nulle,
le niveau plafond ne doit pas être compté comme un niveau strictement supérieur.
Root a aussi précisé que la droite des vecteurs constants par type utilise
les mêmes valeurs dans tous les modes. Le cas positif m4,T3 proposé en plus
par Claude est archivé, mais n’entre pas comme nouveau résultat certifié.
Claude n’a pas vu VO, découvert en parallèle ; aucune revue de VO ne lui est
attribuée. SC et VO utilisent des outils de symétrie et de c-optimalité connus.

## Découverte et vérification

Le premier balayage rationnel m≤4,T≤5 contient58systèmes, tous faisables,
en0,270s. L’extension m≤6,T≤8 contient702systèmes en44,124s, avec671atteintes,
21obstructions de degrés et10obstructions propres ; aucun saut de limite.
Chaque système archivé conserve A,b et un témoin positif ou dual de Farkas.
Un programme distinct revérifie ces systèmes sans lancer le simplexe.
Ces comptes ne sont pas une preuve indépendante de couverture de tous les
paramètres ou de toutes les orbites. Les petits q exploratoires désignent des
classes de fractions, pas nécessairement des graines réalisables à ce q.

Les fichiers face_energy.jsonl et face_optimum_dual.json conservent l’étape de
découverte sur une face à un paramètre. La preuve finale utilise un certificat
explicite sur toutes les cellules et ne dépend pas de ces recherches.
Aucun solveur flottant ; les flottants des journaux mesurent seulement la durée.
Limites :350orbites,3000pivots et590s par expérience exploratoire.

Douze tests VO rejettent des corruptions d’inverse, de constante, de profil
suivant, de graine, d’incrément, de régularisation et de dual. En particulier,
le test dual conserve l’objectif et toutes les égalités sur B*, mais détruit
une inégalité hors support ; le vérificateur le rejette. Quatre autres tests
couvrent la séparation stricte de Farkas et les équations primales archivées.
Les trois contrôles de corruption Sol sont conservés dans validation.json.

Défauts rencontrés et résolus : le premier lecteur de systèmes exigeait
l’absence de joint lorsque les marges étaient impossibles ; le schéma contient
joint:null. La correction porte sur le lecteur, archives inchangées. La
première reproduction appelait la CLI de revue Sol qui réécrivait son rapport
aux mêmes octets ; elle appelle désormais sa fonction pure. Premier manifeste
et journal conservés. Une lecture initiale visait un ancien nom de test inexistant,
sans mutation. Les échecs de construction du lot Sol sont dans sa validation.

Reproduction finale du lot :2certificats régénérés aux octets identiques,
90inégalités,864calendriers de récupération,4témoins ternaires et5graines,
16sources et18archives protégées. Durée1,537s ; limites590s, un enfant à la fois.
Commande : python3 -B -m experiments.round19.reproduce.
Les16nouveaux tests ciblés passent. Le lanceur global inclut le lot ; seul
son hash est actualisé dans la provenance round4, les six autres étant vérifiés.

Validation globale PASS :358tests en49,927s, toutes les reproductions exactes
validées, durée totale123,377s. Journal reports/round19_validation.log.

## Décision scientifique

Le jalon établit une obstruction structurelle au raccourci scalaire et une
constante exacte, avec preuve et contrôles reproductibles. L’audit primaire
literature/round19.md attribue les ingrédients connus. La nouveauté et la portée
majeure restent ouvertes. La prochaine cible doit expliquer systématiquement
les covariances forcées, plutôt qu’accumuler des constantes particulières.
