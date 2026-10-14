# Revue de construction — transport contrôlé et minimax original D6

13 octobre 2026. Revue de l’auteur ; aucune revue indépendante revendiquée. Cette note accompagne les huit nouveaux modules gelés pour le rejeu022. La compilation de développement des sept modules de preuve et de leur audit est propre. Le rejeu intégral022 est accepté ; le contrôle final de conservation suit son enregistrement dans le registre.

## Interface, ordre et mémoires

Le modèle possède trois tours, action avant observation. Les types génériques de labels L, états S, actions A et observations O sont finis ; un état final explicite est fourni. Les historiques comprennent les actions et les observations, y compris les historiques de probabilité nulle. Une table déterministe adaptative choisit son action à partir de l’historique visible et du numéro de tour.

Le calendrier comporte trois fonctions f_t:L→S et trois familles b_t:S→Distribution(L), toutes normalisées. Son encodeur est la loi pure en f_0(i). Au tour0, le noyau tire z selon b_0(s), émet response(z,a), et entre dans f_1(z). Le tour1 fait de même vers f_2(z). Le tour2 émet la réponse puis entre dans l’état final fixé. Les noyaux ont seulement le temps externe, l’état courant et l’action pour arguments ; ils ne lisent ni le label préparé, ni l’historique, ni une graine du testeur. Le type d’état n’est pas augmenté.

Dans D6, labels, actions et observations sont Fin(16q+10), les états sont Fin16 et l’état final est0. La réponse est l’addition i+a modulo16q+10. Toute mémoire persistante de la machine est dans Fin16. Les tirages de la machine sont privés ; la mémoire d’un éventuel testeur à graine appartient au testeur. Le temps à trois tours est externe, conformément au contrat déjà compilé.

## Identité de transcript et transport

L’hypothèse générique explicite est : pour chaque action fixée a, z↦response(z,a) est injective. L’identité entre deux historiques prolongés est démontrée à partir de l’injectivité de Fin.snoc et de cette réponse. Il en résulte que le transcript contrôlé de propositions z_0,z_1,z_2 coïncide avec le transcript idéal de i si et seulement si z_0=z_1=z_2=i. Cela reste vrai pour toute table adaptative, dont les actions suivantes peuvent dépendre des observations précédentes.

La loi complète originale est développée en trois tirages imbriqués. La probabilité du transcript idéal est exactement

    b_0(f_0(i))(i) · b_1(f_1(i))(i) · b_2(f_2(i))(i).

Sous une table déterministe, la loi idéale est ponctuelle ; l’erreur TV vaut1 moins ce produit. La réponse modulaire D6 est injective par simplification additive. La réduction comportementale déjà compilée fournit une table et un label atteignant le pire cas de toute machine : une borne commune inférieure s sur les produits donne donc une borne supérieure1−s sur le vrai supremum comportemental. Ce raisonnement ne suppose pas que les actions sont constantes.

## Minimax, choix commun et préparations

Pour chaque q naturel, y compris0, un vrai minimiseur entier A de la norme est choisi dans le domaine de masse16q+10. Le jalon021 réalise A par un calendrier spectral atteignant ν(A)⁻³ simultanément pour tous les labels, y compris lorsque son support est singulier, disjoint ou comporte des multiplicités. Son transport contrôlé donne une machine admissible d’erreur maximale au plus1−M_q⁻³. La minoration opérationnelle021 fournit l’inégalité opposée pour toute machine. Les bornes nécessaires aux infimums et supremums réels sont démontrées, et non présumées.

Ainsi ε_q=1−M_q⁻³ et l’infimum est atteint. Le choix `d6OptimalMachine q` est fait avant chaque label, préparation, politique, espace de graine et programme. Il utilise Classical.choice et constitue un théorème d’existence, pas un algorithme de calcul d’une machine optimale.

Pour toute machine fixée, le supremum des TV sur toutes les préparations ρ et toutes les politiques égale le supremum ponctuel original. L’une des inégalités utilise la convexité des mélanges communs, l’autre les préparations pures. Les minimax sont donc égaux. Une même machine optimale garantit la borne pour toutes les préparations mélangées, politiques comportementales, graines privées finies, et graines sur un espace probabilisé arbitraire dont toutes les fibres du programme vers les tables déterministes sont mesurables. Les deux dernières variantes combinent graine et préparation par mélange commun. Aucune graine partagée avec la machine n’est introduite.

## Limites opérationnelles et portée

Le succès est défini par s_q=1−ε_q dans le modèle original, avant son identification à M_q⁻³. Il est strictement positif pour tout q et q³s_q→1 sur tous les entiers naturels. À partir des limites tensorielles antérieures et de l’égalité opérationnelle démontrée, les déficits

    q⁴(1−s_q/λ_q⁻³),     q⁷(λ_q⁻³−s_q)

tendent tous deux vers3γ·pencilEnergy(θ), γ=2025/524288, sur toute la classe q≡7mod45. Les seules hypothèses algébriques finales sont θ dans l’intervalle isolant et thetaPoly(θ)=0. Les suites divergentes finalement dans la classe et un seuil ε commun sont couverts. λ_q⁻³ est une référence tensorielle ; aucun modèle causal relaxé distinct n’est défini ou revendiqué.

Le certificat antérieur de degré six concerne γ·pencilEnergy(θ). Le présent jalon ne revendique pas un nouveau certificat minimal de3γ·pencilEnergy(θ), ni une priorité historique. Les dérivées/hessienne explicites, les conséquences de rigidité et les formats historiques généraux restent ouverts. D6 signifie ici trois tours, seize états, réponses modulaires et exigences uniformes. La formule générale à T tours, m états, poids arbitraires et ancienne normalisation globale n’est pas fermée par cette spécialisation.

## Vérification et conservation

Trente-huit théorèmes nouveaux sont audités dans `CausalTransportAudit`. Le rejeu prévu porte sur233modules et1252déclarations, trente générateurs et neuf dépendances épinglées. Un processus Lean à la fois, deux threads, timeout540s par module ; chaque lot complet est borné à590s. Les seuls axiomes logiques autorisés sont propext, Classical.choice et Quot.sound. Les tentatives échouées de développement sont conservées avec sources, commandes et journaux ; seules les dernières compilations propres servent de précondition.

Le contrôle préalable a confirmé les341entrées gelées du jalon021 et les4976fichiers historiques protégés. Deux substitutions de compteurs dans des brouillons du finaliseur et du contrôleur ont été corrigées avant le gel :233modules et1252déclarations sont les valeurs acceptées. Ces brouillons sont archivés en `.prefreeze_counter_draft.txt`. L’AST, l’enregistrement des modules et le contrôle préalable ont ensuite passé séparément. Aucun rejeu accepté ne repose sur les compteurs erronés.

Les sources Lean et Python demeurent gelées pendant les deux lots ; seuls les comptes rendus Markdown et les rapports de vérification sont produits. Le registre doit conserver intégralement ses262affirmations scientifiques et ses24entrées formelles précédentes, puis recevoir une25eentrée après succès. Manuscrit, PDF, HEAD et sources historiques sont conservés. Tout reste local, sans commit, réseau ou publication. L’objectif de formalisation intégrale demeure actif.


## Rejeu accepté

Le rapport `validation_022/verification.json`, SHA256 `497125fa482537e14134260931ba69355934e3cdf0784693440940e5e81ba4e7`, confirme233modules,1252déclarations auditées dont38nouvelles,30générateurs et9dépendances épinglées. Les deux lots ont duré382.807610372s et545.030318317s, soit927.837930249s au total. Chacun demeure inférieur à590s. Les356entrées gelées et leurs instantanés sont inchangés.

La correspondance `causal_transport_historical_correspondence_20261013.json`, SHA256 `6faae6d4d6d8d8f73ad38501b0611f1b6f1dd2cb56c1447c56bb38c0cba38e00`, rattache031,037et075 à leurs théorèmes D6, en conservant les textes originaux et les obligations générales. Il s’agit toujours d’une correspondance partielle, sans clôture des affirmations historiques complètes.

La préparation technique `hessian_local_api_plan_20261013.md` identifie les règles de dérivation disponibles localement et propose des bornes prudentes ; elle ne contient pas de nouvelle preuve compilée.
