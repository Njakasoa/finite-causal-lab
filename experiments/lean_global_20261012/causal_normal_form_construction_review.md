# Revue locale — forme normale causale et réalisation des calendriers

13 octobre 2026. Revue de l’auteur ; aucun tiers ou sous-agent sollicité. Huit nouveaux modules de preuve, 32 théorèmes, plus leur audit. La compilation propre de développement précède le rejeu intégral. Ce dernier, et lui seul, ferme le présent jalon. Aucune source d’entrée gelée au jalon019 n’est modifiée.

## Transcript original et ordre des opérations

`CausalConstantExecution` part de `CausalThreeRoundModel.transcriptLaw`, avec un label lu une fois par `encode`, puis trois noyaux conjoints observation/état. Le temps est externe ; les noyaux n’ont que temps, état courant et action comme arguments. La politique choisit une action avant chaque observation, et le test final conserve les trois couples action/observation. Toute mémoire persistante de la machine reste dans son type d’état S.

Pour une action constante a, le transcript est développé exactement en un tirage de l’encodeur et trois tirages des noyaux originaux. L’injectivité des trois ajouts d’historique identifie l’événement constant. Lean prouve que sa probabilité est

    Σs0 E(s0|i) Σs1 Q0(y,s1|s0,a) Σs2 Q1(y,s2|s1,a) Σs3 Q2(y,s3|s2,a).

Les préparations i et observations y peuvent être distinctes dans ce lemme générique. Aucune probabilité d’historique ne sert de dénominateur ; coordonnées et chemins de probabilité nulle sont inclus. Les marginales d’émission b_t(s,y)=Σs'Q_t(y,s'|s,a) sont de vraies distributions normalisées.

## Maxima d’émission et redirection

S est explicitement fini non vide pour choisir simultanément, à chaque temps et pour chaque y, un état f_t(y) maximisant b_t(s,y). `CausalEmissionBounds` majore la probabilité constante par le produit des trois maxima, en utilisant seulement non-négativité, normalisation et inégalités sur sommes finies. Il n’exige pas que la machine originale soit déterministe ou que ses états soient accessibles.

`CausalCalendarMachine` construit une vraie machine commune : encode(i)=pure(f0(i)) ; aux temps0 et1 elle émet y selon b_t(s,·), puis passe dans f_(t+1)(y). Au dernier tour l’état final est arbitraire. Le noyau n’a aucun argument de préparation : il utilise seulement sa propre sortie y pour déterminer le nouvel état. La machine conserve exactement le type S et ignore les actions tant que le transport contrôlé n’est pas construit.

Son succès constant pour i est exactement b0(f0(i),i)b1(f1(i),i)b2(f2(i),i). Le choix des maxima donne donc une domination simultanée de tous les succès originaux aux actions constantes. La redirection ne prétend pas conserver les autres probabilités de transcript.

## Élagage fermé, blocs vides et masses nulles

`CausalBlockPruning` n’utilise aucune renormalisation par division. Dans une ligne occupée s, la fonction de redirection conserve chaque label i du bloc {i:f_t(i)=s} et envoie tous les autres labels vers un représentant de ce bloc. Appliquer cette fonction à la loi originale produit une loi normalisée, supportée dans le bloc, dont chaque poids utile domine l’ancien. Cela inclut le cas où le bloc avait une masse totale initialement nulle.

Pour un bloc vide, la ligne normalisée d’origine est gardée ; aucun support dans l’ensemble vide n’est imposé. `CalendarSupported` exige le support dans le bloc seulement quand il est non vide. Les preuves de domination et de support viennent des sommes exactes définissant `map`.

`CausalNormalForm` combine maxima, construction et élagage. Pour toute machine finie M, toute action a et tout état final choisi, il existe un seul calendrier et un seul ensemble de lois supportées qui dominent les succès de chaque label. La normalisation est contenue dans le type des lois ; aucune hypothèse analytique d’atteinte d’un optimum de machine n’est nécessaire.

## Spécialisation D6 et quantificateurs

`CausalD6NormalForm` traite tout q naturel, y compris0, avec labels/actions/observations Fin(16q+10) et états Fin16. La réponse modulaire à l’action nulle vaut exactement i, et le transcript idéal est celui employé dans les probabilités constantes. L’erreur originale aux actions nulles vaut donc1−probabilité de ce transcript.

Pour chaque M, un calendrier supporté a une erreur aux actions nulles inférieure ou égale à celle de M pour chaque i. La borne d’erreur maximale `d6WorstCaseError` déjà définie sur toutes les politiques entraîne un succès calendaire au moins1−d6WorstCaseError(M) pour tous les labels simultanément. Le calendrier est choisi à partir de M avant le label testé.

Cette étape est une borne nécessaire issue du test nul. Elle ne démontre pas qu’une machine calendaire améliore toutes les politiques adaptatives ; le transport des actions reste à formaliser. Aucune formule ε_q=1−M_q⁻³ n’est introduite dans la définition du minimax.

## Tenseurs et multiplicité des labels

`CausalCalendarTensor` compte les labels dans les intersections des trois blocs. Les labels qui ont la même cellule restent distincts : leur nombre est le coefficient naturel de cette cellule. La somme des cellules est exactement le cardinal des labels. La somme de tout poids réel sur les cellules, multipliées par leurs comptes, est égale à la somme du poids de la cellule de chaque label. Pour D6, le tenseur appartient au domaine entier déjà utilisé pour `integerMinimum`.

`CausalCalendarRealization` construit réciproquement une bijection entre Fin(16q+10) et l’union disjointe, sur les cellules e, de Fin(A(e)). Les trois coordonnées de la cellule donnent les fonctions du calendrier. Lean prouve que le tenseur obtenu est exactement A, puis l’équivalence entre appartenance au domaine entier et existence d’un calendrier réalisant A. La bijection est choisie non calculablement par égalité des cardinaux ; il ne s’agit pas d’une énumération numérique. Les cellules nulles ne portent aucun label et n’exigent aucun choix impossible.

## Vérification, portée et conservation

Le nouveau vérificateur reprend les204modules du rapport019 contrôlé par empreinte, puis les huit nouveaux modules et leur audit :213modules et1157déclarations auditées. Vingt-huit générateurs sont contrôlés avec `--check`, neuf dépendances Git figées, et seules `propext`, `Classical.choice`, `Quot.sound` sont permises. Deux lots sont chacun bornés à590s ; chaque compilation à540s, un processus Lean et deux threads. La somme des lots peut dépasser dix minutes. Sources, objets et journaux sont contrôlés par empreinte.

Les échecs de développement sont conservés avec sources et journaux : orientation d’égalité du transcript, somme sur les observations avant/après les états, instance de section inutilisée, tactique après fermeture du but, ancien lemme conditionnel déprécié et inférence des sommes de fibres. Les compteurs et la syntaxe des nouveaux scripts sont contrôlés avant le gel. Aucun lancement dépendant n’est effectué avant validation propre de sa dépendance dans ce jalon. Les placeholders des journaux échoués ne sont pas des preuves acceptées.

Les307entrées antérieures, les4976fichiers historiques protégés, les262affirmations scientifiques et les22anciennes entrées formelles doivent rester intacts. L’enregistrement ajoute seulement un jalon formel si le rejeu réussit. Manuscrit et PDF restent inchangés. Tout local, sans réseau, commit ou publication.

## Obligations non couvertes

Formule spectrale du calendrier et atteinte incluant composantes, blocs vides, arêtes parallèles et supports singuliers ; transport causal des actions ; identité avec les vrais minima tensoriels et interprétation causale des limites inverses cubiques. La piste de régularisation de `causal_normal_form_design_20261013.md` n’est pas encore compilée. Dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des262affirmations historiques restent ouverts. Cette spécialisation D6 ne clôt pas les résultats IG de tous formats ni les anciens contre-exemples. Aucun audit nouveau de textes primaires n’est réalisé ici et aucune priorité scientifique n’est établie.
