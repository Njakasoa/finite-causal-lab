# Revue33 — covariance, ordre réfuté et circuits complets

Basee50e42e, dépôt initial propre. Un agent Sol6.1Max et un appel
ClaudeOpus5.5High, délai1800s ; aucun redémarrage sur observation expirée.
Root construit CI/OV et la preuve FD à partir de la revue Claude corrigée.

## CI : critère universel et calcul binaire

Sol a relu intégralement CI.1–6 : branches τ0, intervalle exact, covariance
nécessaire, relèvement échangeable, catégories absentes, équation propre,
dilation, borne≤8orbites et taille binaire polynomiale. La suffisance est
limitée à rfH entier ; le test positif échoue à être suffisant dans VF.4.
Les échecs de test séparent strictement l'énergie de AC sans calculer sa
valeur. Le symbole ambigu c de CI.5 a été remplacé par m−h ; c_IG est
explicitement inchangé sous dilation.

Le checker ne charge aucun constructeur ni solveur. Pour18petits cas,
il énumère tous les comptes et les sommets de leurs lois avec au plus
3atomes. Pour2horizons de41/101bits, les moments sont affines sur chaque
niveauM ; les deux extrémités par niveau engendrent exactement l'enveloppe.
Toutes les bornes sont retrouvées, puis marges, stationnarité et graines CP
sont contrôlées. Treize altérations, y compris un zéro flottant, sont rejetées.
La preuve binaire CI.6 est distincte des contrôles de grande taille et ne
promet pas une énumération des cellules étiquetées en temps polynomial.

## COX : réfutation globale ciblée

La prédiction analytique de Sol a précédé l'unique calcul m28,T3,r10,q93.
Les écarts x−u=z−w=627/901876 sont positifs au potentiel global unique.
Le checker indépendant contrôle28inégalités, les13poids positifs, les
marges et la stationnarité,15120cellules étiquetées, un arbre sur84sommets,
les rangs12/13, le sous-gradient PB complet, CP et20altérations.
Preuve relue intégralement par root : orthogonalité au contraste commun
de type corrigée sur l'ensemble des trois modes, et non mode par mode.
Gel de29empreintes ; reproduction indépendante PASS.
Les moyennes86/135et97/135 sont rares : l'ordre central conditionnel reste
ouvert. Un contre-exemple exact suffit ; aucun scan approché n'est promu.

## OV : rationalité extérieure sous localisation

Preuve relue intégralement par Sol. Lorsque les deux couches sont
extérieures et qu'UN optimum global est surV, les facteurs y et
 y+z−x−w+u donnent la rationalité. Quarante coefficients contrôlés sur
quatre configurations, deux facteurs incorrects rejetés. La localisation
reste requise ; le potentiel rationnel est d'abord dual pour le problème
restreint. On ne prétend pas qu'il soit dual global ni que tous les optima
soient dansV. RC s'applique au point-selle déjà atteint malgré l'absence
éventuelle de B0 défini positif dans la face restreinte.

## FD : correction de la revue Claude et réduction relue

Claude a terminé en827,288secondes, modèle servi claude-opus-5-5. La réponse
brute, les deux documents autorisés et leurs empreintes sont archivés.
Son comptage103circuits est faux :115par couche, dont60tétraèdres mixtes,
non48. Les12circuits omis correspondent aux motifs de parité D=±2.
Ils sont conservés dans le certificat exhaustif. Leur non-exposition à
contrastes positifs suit des seuils de fibre ; à contraste nul, ils se
factorisent. Le checker indépendant Sol examine tous les supports≤7.

FD sépare le critère suffisant de rationalité FD.1 de la borne de degré
établie analytiquement. Après restriction rationnelle aux facteurs nuls, une seule
couche peut conserver une variation irréductible ; ses formes coïncident
sur un hyperplan w=0 ou w=x si deux paires sont actives. Le rang restant
est≤4. Le point-selle fournit directement la minimisation d'une énergie
projetée sur un intervalle rationnel. Déterminant et numérateur de dérivée
donnent alors degré≤6, sans localisation surV. Cette extension est écrite
par root, distincte de ce que Claude dit avoir vérifié.
Les inégalités inactives restent quadratiques : la phrase brute annonçant
que toutes les autres conditions seraient linéaires n'est pas retenue.
Sol a relu intégralement FD : exclusion des huit circuits à cinq sommets,
motifs de parité, support dur, catégories absentes, passage au faisceau,
bords singuliers et degré six. Verdict analytique favorable. Le checker
indépendant est distinct de cette preuve universelle.

## Limites

Rationalité globale générale et localisation centrale restent ouvertes.
Audit primaire33 ciblé : lois de variance minimale et minimax sont connus.
L'argument de degré prolonge le calcul élémentaire de CM ; sa priorité
spécifique n'est pas établie. Aucune importance majeure externe ni
formalisation compilée. Contrat IG, préparations et mémoires inchangés.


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
