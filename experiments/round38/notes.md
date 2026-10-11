# Tour38 — recherche centrale en cours

Base a7e89b5 propre ; tour37 classé progrès. Deux tâches : Sol6.1Max étudie
l'exclusion universelle de la branche CH ; ClaudeOpus5.5High cherche un
argument structurel central général. Un appel Claude, session72089,
PID176326, délai1800s, pas de relance. Seuls la tâche mathématique et les
deux fichiers déjà autorisés sont transmis.

Root explore l'hypothèse y=0,x=u,z=w dans le régime des deux moyennes
centrales. Les récupérations sur les marges COMPLÈTES donnent un point-selle
rationnel pour la cible m40r25q19 (E205/64, potentiel scalaire) et retrouvent
le contrôle antérieur m22r8q29. Ce ne sont pas des preuves universelles.

ÉCHEC conservé : central_common_model.py agrège les marques par type et
oublie la capacité de répartir la loi agrégée entre A et S. Il construit
une relaxation à deux contrastes, PAS l'énergie exacte de la restriction
aux contrastes communs. Sur m22r8q29, son candidat donne
E8973820/2125387 mais la maximisation de L sur les marges complètes vaut
1733888029292/410660899979, plus petite de6549648/410660899979.
Le plan réel requiert une masse1/21 au compte(lowmark0,highmark1) en
couche2, hors du triangle agrégé supposé. Cela révèle une contrainte de
répartition entre groupes ; ce n'est pas une réfutation des contrastes
communs. common_contrasts.py rétablit le vrai point-selle sur les marges
complètes. Tous les essais rejetés et leurs erreurs sont conservés.

Erreur de harnais conservée : la première sélection utilisait s/3 avec
s entier Python, produisant des flottants dans le filtre de populations.
Le cas m12r5q2 avait en réalité une catégorie vide, donc les onze essais
ont tous échoué à l'assertion huit catégories avant récupération. Ce n'est
pas un contre-exemple. Les63 succès précédents provenaient de solveurs
Fraction complets, mais le diagnostic initial est conservé séparément.
Correction F(s,3), puis nouvelle exécution justifiée par cette erreur.
Le calcul de découverte lancé sur m12 est conservé sans conclusion sur
l'hypothèse des huit catégories.

Le diagnostic corrigé fermé s'arrête au203e cas, m15r7q21. Une récupération
exacte y0,z=w donne x−u=2/1147>0 etE9790/3441. Le checker indépendant
confirme28 inégalités et un arbre45sommets,16 mutations rejetées.
Le diagnostic strict général s'arrête à250 succès, sans conclusion universelle.
Le diagnostic strict ciblé près des frontières s'arrête au56e cas,
m19r9q91 : μ1=136/135,μ2=218/135, x−u=206409060/81848099501>0,
z=w>x. E255694394864/81848099501 ;57sommets connectés,28 duals,16 mutations.
L'ordre central complet est donc réfuté, mais pas celui du type dominant.
Voir proofs/strict_central_order_counterexample.md.

Claude38 a terminé normalement en553,291s. Symétrie de complément et borne
conditionnelle U relues ; aucune résolution centrale universelle annoncée.
La réduction Sol à un quartique de signe unique est également réfutée par
un cas l=r=300 : les racines ne donnent pas de masses positives. La borne
ST+CO λ≥m/(4l+r) en exclut certaines, mais l=r=1000 a une racine au-dessus
de cette borne. La condition complète X[2λ+c(1−λ)/(3l)]≥1/2 demeure
nécessaire ; Sol étudie cette obstruction conjointe.

Diagnostic de famille : l=8n+2,r=7n+2,a=1,b=r−2,s=−1. Pour n impair,
P=3r(4n+1)=3lr/2 et q=(37r−7)c⁻¹ modP, c=9n+2. On a
μ1−1=2/(3lr)>0 ; cette sélection cible le centre strict près de sa frontière.
Les trois essais n=1,3,5 donnent des selles rationnelles avec x>u, conservées
dans family_candidates.json. Ce fichier est un diagnostic de récupération,
pas un certificat indépendant ni une preuve valable pour tous les n.

Précision : les cas l=r=300 et1000 sont des profils entiers formels. Leur
réalisation par une classe CP n’est pas établie. Ils réfutent un signe
universel sur le domaine formel élargi, sans fournir un contre-exemple IG.
CU38 est certifié sur ce domaine plus large, donc couvre les vraies classes
qui satisfont ses hypothèses, sans prétendre que tout profil formel est CP.
