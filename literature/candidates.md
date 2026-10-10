# Trois cibles examinées et choix du premier jalon

## C1 — Condition locale et erreur globale sous feedback

Question : pour un quotient fini contrôlé, borner la TV du transcript sous toutes les politiques d’observation à partir d’écarts uniformes des noyaux locaux, avec initialisation compatible.

Trois antécédents les plus proches examinés : **BA17 Th.4.1–4.2**, **HSA16 Th.3–4**, **RW21 Prop.2.12**. Le premier donne déjà la borne multiplicative de survie et son optimalité sans actions ; le deuxième traite contrôle et raffinement ; le troisième l’addition d’erreurs d’abstraction. Les différences d’accès à l’état et d’ordre des quantificateurs exigent une preuve de raccordement, mais ne suffisent pas à soutenir une nouveauté.

Décision : **reproduction de contrôle**, pas cible de nouveauté. Certificat possible : rationnels par ligne de noyau, couplage et borne analytique. Rechercher une converse générale échoue déjà dans BA17.

## C2 — Garantie à interventions fixées contre interventions adaptatives

Question : pour alphabets U,Y, comparer Δ_ol et Δ_ad sur un horizon T ; produire une famille à séparation exponentielle et comptabiliser ses états.

Trois antécédents proches examinés : **V99 Déf.3/Th.4**, **M02 §3/Lemme 5**, **G12 Th.3**. Le premier fournit la norme alternant maxima/sommes ; le deuxième inclut des systèmes classiques à mémoire ; le troisième donne le cadre opérationnel multi-tours quantique. Pour A=P(y|do(u))−Q(y|do(u)), comparer les normes conduit à Δ_ad ≤ min(|U|,|Y|)^(T−1) Δ_ol. L’argument est une conséquence élémentaire du formalisme existant ; l’absence de la formule exacte dans les passages lus ne rend pas le résultat nouveau.

Décision : **outil et séparation à certifier**. Un contrôleur à petite mémoire pouvant déjà amplifier l’erreur reste utile pour tester des règles de composition ; une classe de tests doit être stable par les contextes admis. Une borne sur mémoire du contrôleur serait une question adjacente à auditer, pas une quatrième cible sélectionnée ici.

## C3 — Approximation minimax d’un bit mémorisé par un simulateur à un état

**Cible principale du premier jalon : approximation minimax avec mémoire persistante explicitement comptée.** Le cas de départ a horizon 2, Y1 uniforme sur {0,1}, puis Y2=1 si et seulement si U2=Y1. Tous les contrôleurs fondés sur Y1 sont admis. Un seul simulateur Q à un état, éventuellement dépendant du temps, doit fonctionner pour tous ; pas d’aléa persistant gratuit ni d’accès au transcript dans Q.

La conjecture « tout Q à un état a erreur au moins 1/2 » est une vraie affirmation à tester ; le biais de la première sortie ne peut être interdit sans changer le problème. Le parent construit un certificat rationnel à erreur 5/12 et une preuve de l’infimum √2−1. Les résultats exécutés définitifs et leur statut appartiennent aux preuves/certificats du labo, pas à ce fichier d’audit.

Trois antécédents les plus proches effectivement examinés :

| Antécédent | Réduction / différence exacte |
|---|---|
| **ALCA13 §3.1 Eq.(19)** | La distribution corrélée (00,11) equiprobable est diagonale, Rmax=1. Le minimum TV à un produit est déjà √2−1. Couvre la valeur, sans interface de contrôle. |
| **G22 Th.3.3 et exemple p.23** | Même cas écrit explicitement, et solution générale pour probabilités diagonales. Couvre l’optimisation classique ; ne spécifie pas nos actions et initialisations. |
| **V99 Th.4** | Permet de réduire le pire test adaptatif fini à une expression exacte ; ne choisit pas Q ni sa mémoire. Outil pour démontrer que le même Q atteint la borne pour tous les contrôleurs. |

Décision : **retenir C3 pour clore un jalon falsifiable**, puis prolonger la même famille à plusieurs lectures, sans annoncer de découverte. L’apport immédiat attendu est la réduction précise entre problème contrôlé et approximation produit, une preuve autonome, un témoin rationnel indépendant de calcul flottant et une régression empêchant l’hypothèse cachée « conserver les marginales ». La valeur centrale a une antériorité explicite ; son attribution doit accompagner toute présentation.

### Prolongement au sein de C3 : lectures répétées

Pour tout horizon T≥2, le modèle P conserve le bit uniforme X, émet Y1=X puis Yt=1 si et seulement si Ut=X à chaque instant t≥2. Le simulateur Q conserve un seul état, dispose de tirages frais, peut dépendre du temps et reçoit l’action courante. Le même Q doit convenir à toutes les politiques d’observation ; aucune graine persistante ou lecture externe de l’historique ne lui est offerte.

La cible analytique transmise par le coordinateur est

`inf_Q sup_π TV(P^π,Q^π) = ε_T = 1/2 − (1 − 2^(−1/T))^T`.

Elle contient ε₂=√2−1, dont l’antériorité est explicite ci-dessus. Pour T≥3, les sources ALCA13 et G22 examinées portent sur un produit bipartite ; leur résultat ne couvre pas directement l’optimisation à T facteurs distincts. Regrouper T−1 facteurs en un seul autoriserait des corrélations internes interdites au simulateur à un état.

La réduction proposée est vérifiable indépendamment : la politique d’action constante transforme les observations de P en la loi uniforme sur {0^T,1^T}, tandis que Q produit des Bernoulli indépendantes. Si A et B sont les masses du produit aux deux sommets, Hölder donne `A^(1/T)+B^(1/T)≤1`. L’optimisation de `min(A,1/2)+min(B,1/2)` fournit la borne. Des estimations indépendantes du bit, de biais `2^(−1/T)`, donnent un seul Q candidat ; inverser la réponse à partir de l’action courante ramène chaque politique déterministe à la même loi produit. Le statut final de la preuve et des vérifications appartient aux fichiers mathématiques et aux certificats du labo.

Un lot borné de recherches a porté sur les expressions *closest product classical multipartite trace distance*, *total variation product distribution diagonal* et *trace distance GHZ classical product correlations*. Il n’a pas fourni de théorème primaire identifié avec cette formule exacte pour tous T. Cette limite documentaire laisse la comparaison **incertaine** : elle ne prouve aucune originalité. Les familles multipartites, l’approximation en distance L1 par tenseur de rang un et la complexité de corrélation restent à auditer avant toute revendication.

## Décision et limite de l’audit

Le prolongement à T≥3 reste **dans C3**, sans quatrième candidat. Le premier jalon peut livrer une famille uniforme, sa réduction contrôlée, sa preuve et ses certificats ; l’interprétation scientifique est **nouveauté non établie**. Pour T=2 et pour les principes généraux de C1/C2, les antériorités identifiées doivent être citées. Aucune recherche sans résultat n’a été utilisée comme certificat d’originalité.
