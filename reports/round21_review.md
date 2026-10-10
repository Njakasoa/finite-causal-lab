# Revue de session — vingt et unième boucle

10 octobre2026. Baseca269e5f173026cdad3369c0da819cb6d7ba86b6, état initial
propre. Objectif majeur actif. Travail local ; aucune publication ou push.

## Résultats et portée

CP caractérise exactement les profils centraux entiers, à q fixé : degrés
entiers entre0 et q+sigma, sommes centrées par mode nulles et total haut nul.
La suffisance construit séparément chaque couche à partir d'une matrice
binaire, puis affecte les labels indépendamment dans chaque mode. Elle ne
prétend pas que tout polytope de transport multidimensionnel soit intégral.

Écrivant d*=u q+v, on obtient une liste explicite des profils D_s de IG :
congruences et, lorsque u=0 ou1, inégalités qui persistent à grand q. Le seuil
rationnel CP.5 donne une graine pour chaque q assez grand de la classe.
P_deg=lcm(den uL,den uH) divise P0 et suffit à la limite IG. La réunion finie
des classes de même constante justifie cette réduction sans échanger les
limites de régularisation. P_deg n'est pas revendiquée minimale. h=0 garde
les bornes de complément de couche ; k=0 et k=T−1 imposent les zéros requis.

VP réfute, pour des profils FIXÉS non minimaux, l'obligation de minimiser la
variance afin de minimiser l'énergie inverse. Pour m3,T2,r1,q impair et
profils (a,−a,0),(b,−b,0), la sortie est stricte exactement lorsque
0<min(|a|,|b|)<max(|a|,|b|)/2. Le témoin a1,b3 a énergie18 contre56/3
sur la face, variance16 contre14. Au coefficient contraint :4/3 contre112/81.
Le profil nul atteint toutefois GH dans cette classe : VP ne modifie donc
PAS l'optimum global. La classification T2 globale de la boucle10 est
préservée, sans être présentée comme une découverte de cette session.

## Délégation, relecture et échecs

Un lot gpt-6.1-sol Max (variance_escape) a exploré les profils minimaux,
relu VP puis construit CP et son certificat. Root a dérivé VP, relu CP.1–6
et construit un contrôle exhaustif indépendant. Un lot ClaudeOpus5.5High
via CLI WSL a reçu la tâche et les deux seuls fichiers explicitement
acceptés : RESEARCH_QUESTION.md et proofs/integer_gap_limit.md. La commande
et les empreintes sont archivées. Ce lot a atteint590,028s sans réponse
exploitable ; result.json est vide et le modèle effectivement servi ne peut
pas être confirmé. Aucune contribution mathématique ne lui est attribuée.
La répartition des deux lots tentés respecte moitié/moitié ; aucun Astra.

Le contrôle automatique a refusé au sous-agent un nouveau chemin de preuve
hors de son périmètre initial. Il a conservé CP dans proofs/variance_escape.md,
son chemin initialement attribué ; aucun élargissement n'a été requis.

Deux premiers tests de corruption VP visaient une mauvaise case, puis une
valeur déjà nulle. Ils ont échoué à rejeter ces non-corruptions ; les fixtures
ont été corrigées, les deux journaux conservés. Les huit tests VP passent.
Les équations inverses portent sur les six coordonnées, pas seulement sur
une projection.81paires,16sorties strictes et486calendriers sont contrôlés.

Le contrôle exhaustif indépendant compare directement l'ensemble des degrés
prédits à celui des tenseurs, sans importer CP :13cas,59911multisets centraux
et69profils. Le glouton universel est justifié analytiquement ; ces données
finies ne remplacent pas la preuve. Chaque expérience reste sous600s, au
plus quatre processus de calcul, et les sources et paramètres sont conservés.

## Audit primaire et prochaine cible

Gale1957, §3, donne déjà le critère binaire et le glouton employés dans CP.2.
La remarque d'intégralité p1078 et les pp1079–1082 ont été lues. Leskelä–Vihola
2015 relie l'équation barycentrique VP à l'ordre convexe ; Strassen1965 reste
non vérifié directement, la page interrogée n'ayant livré qu'un iframe.
Voir literature/round21.md. La nouveauté de l'application à IG et son
importance majeure ne sont pas établies. Aucune formalisation compilée.

La question de sortie de face au profil minimal reste ouverte. CP élimine
une difficulté de faisabilité, mais ne résout pas l'optimisation inverse
sur les profils. La prochaine étape doit exploiter ses contraintes explicites
pour distinguer une obstruction propre d'une véritable sortie de face,
ou prouver un principe structurel valable pour les profils minimaux.


CP contrôlé :85profils,170réalisations,56couches génériques,7rejets,
7exemples de période dont6réductions strictes ;8369cellules, qmax904,
masse maximale4522. Sept tests de corruption supplémentaires passent.
Exemples de réduction : m4,T3,r1 donne27→3 ; m5,T3,r2 donne108→9 ;
m6,T5,r3 donne810→5. Ce sont des périodes suffisantes, pas minimales.

Recherche bornée :585profils ternaires (263atteintes scalaires,
190faces arithmétiques vides,132obstructions propres),219,695s.
532profils T4/T5 (425atteintes,52obstructions,55faces AC vides),118,104s.
Les55vraies faces minimales T4/T5 sont alors résolues au lieu d'utiliser
la face AC vide ; les190faces AC vides du lot T3 ne sont pas résolues.
Douze anciennes faces vides ont également été traitées en2,742s. Aucun témoin de sortie certifié ; certains intervalles ne sont
pas fermés. Un sous-lot distinct de20cas possède un certificat primal/dual
exact prouvant que l'optimum global est sur la face. Ne pas généraliser
ces20cas ni convertir la recherche négative en théorème universel.

Une première mise à jour du registre a omis le zéro initial des identifiants96–99 ;
la recherche de FCL-096 a échoué, puis le format et la continuité001–099 ont
été corrigés et contrôlés avant validation. Aucun résultat mathématique affecté.


Validation finale : python3 -B reproduce.py PASS.383tests en53,802s,
toutes reproductions exactes, total130,380s. Journal round21_validation.log.
Le nouveau lot régénère3certificats aux octets identiques, contrôle53empreintes,
20duals globaux,8altérations supplémentaires et les59911multisets, en1,899s.
Les autres empreintes du manifeste d'entropie ont été contrôlées avant de
changer uniquement celle de reproduce.py. Aucun ancien certificat réécrit.

Commit local, dernier identifiant via git log -1 ; patch hors suivi
reports/twentieth-milestone.patch basé surca269e5. Sa reconstruction est
contrôlée sur chaque fichier suivi, contenu et bit exécutable inclus.
Aucun calcul de cette session laissé actif. L'objectif majeur reste ouvert.
