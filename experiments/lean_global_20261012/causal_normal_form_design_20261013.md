# Préparation de formalisation — forme normale causale D6

13 octobre 2026. Plan de construction après la réduction des testeurs. Aucun nouveau théorème compilé revendiqué dans cette note. Sources locales relues : `manuscripts/degree_six/main.tex`, proposition de réduction aux calendriers ; `proofs/partition_refresh.md`, qui concerne une préparation diagonale unique et ne doit pas être importée sans adapter son encodeur ; `CausalThreeRoundModel` et `CausalD6Contract`, interface de référence.

## Contrat conservé

Un même M sert tous les labels et toutes les politiques. L=Action=Observation=Fin(16q+10), S=Fin16 ; q peut être nul. Trois tours, action avant observation, horloge externe. L’encodeur lit i une seule fois. Le noyau ne reçoit ni label ni historique ; il peut envoyer la sortie y dans un état fonction du temps et de y. Il s’agit d’un noyau conjoint (sortie, nouvel état), conformément à l’interface existante. Aucun état supplémentaire, graine partagée externe ou accès à l’ancien transcript n’est autorisé.

La politique constante nulle est utilisée seulement pour la borne nécessaire. Le transport des actions permettant une garantie pour toutes les politiques est une étape ultérieure distincte. La réduction des graines permet alors de passer d’une garantie déterministe uniforme à tous les testeurs indépendants ; elle n’autorise pas à fixer une graine d’un simulateur depuis une garantie moyennée label par label.

## Première chaîne de lemmes à construire

Pour les noyaux de M aux actions nulles, poser b_t(s,i)=Σs' Q_t(i,s'|s,0). Ces marginales sont des distributions en i pour chaque t,s, avec valeurs dans [0,1]. Comme S est fini non vide, choisir f_t(i) maximisant b_t(s,i). Cette famille de choix existe simultanément pour tous les labels et les trois temps.

1. Développer exactement la probabilité du transcript idéal nul depuis les lois `initialLaw` et `advance`. Le résultat est la somme sur quatre états de E(s0|i)Q0(i,s1|s0,0)Q1(i,s2|s1,0)Q2(i,s3|s2,0). Démontrer l’identité par marginalisation des historiques, sans introduire cette somme comme nouvelle définition indépendante du transcript.
2. Majorer successivement les trois facteurs d’émission par leurs maxima. La probabilité diagonale originale est ≤∏t b_t(f_t(i),i), par non-négativité et normalisation. Aucune probabilité d’historique ne sert de dénominateur. Ce majorant peut simplifier la redirection arrière analytique : la formalisation devra confirmer chaque échange et inégalité.
3. Construire une vraie machine redirigée : encode(i)=pure(f0(i)) ; aux temps0 et1, tirer y selon b_t(s,·) et envoyer l’état vers f_(t+1)(y) ; au temps2, tirer y selon b2(s,·) et choisir un état final constant. Les trois noyaux restent normalisés et n’ont pas de paramètre i. Le succès du label i sous actions nulles doit être exactement le produit ci-dessus.
4. Pour chaque t,s, le bloc est {i:f_t(i)=s}. Si le bloc est non vide, supprimer les émissions hors bloc et redistribuer leur masse sans diminuer b_t(s,i) pour i dans le bloc. Une renormalisation par sa masse Z>0 convient ; si Z=0, choisir une masse de Dirac dans le bloc. Pour un bloc vide, choisir une ligne arbitraire normalisée. Ne pas imposer une distribution supportée dans l’ensemble vide.
5. Réutiliser la machine redirigée avec ces lignes et démontrer la domination simultanée de tous les succès aux actions nulles. La masse de chaque ligne occupée vaut1 et les émissions hors bloc sont nulles. Les labels dont le succès initial est nul restent inclus.

Les cinq étapes doivent être énoncées avec types finis et non-vacuités explicites lorsque c’est utile ; aucune optimisation numérique n’est requise. Elles ne démontrent pas encore la valeur optimale des poids d’un calendrier.

## Calendrier, tenseur et réalisabilité

Un calendrier est trois fonctions f0,f1,f2:L→Fin16. Le tenseur A(a,b,c) compte les labels i satisfaisant les trois égalités f0(i)=a,f1(i)=b,f2(i)=c. Prouver A≥0 naturel, masse16q+10, et l’identité de somme sur labels et fibres. Les arêtes parallèles correspondent à des labels distincts dans la même fibre, pas à une identification de ces labels.

Réciproquement, construire ces trois fonctions depuis chaque tenseur naturel de masse16q+10 par une bijection entre labels et l’union disjointe de Fin(A(a,b,c)). Utiliser une équivalence de types finis de même cardinal ou une allocation explicite ; garder l’empreinte de la convention choisie. Cette réalisabilité ne doit pas être supposée au passage de l’optimisation sur calendriers au minimum entier tensoriel.

## Étapes restant séparées

La formule spectrale du calendrier nécessite une preuve de borne et d’atteinte couvrant supports nuls, composantes disjointes, blocs vides et arêtes parallèles. Le transport des actions utilise l’addition modulo16q+10 et une transformation causale du transcript ; il conserve les états de la machine. L’identité finale ε_q=1−M_q⁻³ doit ensuite être déduite des infimum/supremum originaux, avec toutes les non-vacuités et bornes, sans remplacer la définition de ε_q par une expression tensorielle.

Cette note prépare ces obligations ; elle ne les clôt pas, ne modifie pas le manuscrit et ne constitue pas un nouveau résultat ou audit d’antériorité.

## Voie possible pour la borne spectrale sur supports singuliers

Piste de formalisation à vérifier, sans théorème compilé associé : régulariser un tenseur de calendrier A par A+ε·1, ε>0, pour construire des poids, puis utiliser la compacité des simplexes de lignes et la continuité de la norme déjà compilées. Cela pourrait traiter composantes et coordonnées nulles sans introduire une hypothèse de connexité.

Il faudrait d’abord prouver que tout maximiseur non négatif de la norme du tenseur strictement positif a toutes ses coordonnées positives, puis les équations de stationnarité par mode. Avec trois normalisations Σx³=Σy³=Σz³=1, ces équations prennent la forme Σjk Aε(i,j,k)y_jz_k=ν(Aε)x_i², et analogues. Leur démonstration n’est pas encore disponible dans le développement ; elle ne doit pas être présumée depuis les équations du seul couplage D6.

Pour chaque vraie arête/label de calendrier e=(i,j,k), les poids proposés sont x_i y_j z_k/(ν(Aε)x_i³) dans le premier bloc, et analogues. Leur produit vaut ν(Aε)⁻³. Comme seules les vraies arêtes de A reçoivent ces poids, la somme d’une ligne est ≤1 par stationnarité et A≤Aε. Compléter chaque ligne occupée par une masse restante dans son bloc préserve les produits minorés ; une ligne vide peut rester arbitraire. On obtient des distributions sur les labels originaux, sans ajouter les arêtes artificielles au calendrier.

Une suite ε rationnelle strictement positive tendant vers0 et une extraction compacte des lignes donneraient des poids limites normalisés et supportés dans les blocs occupés. Pour chaque label, la continuité du produit et ν(A)>0 doivent alors fournir un produit au moins ν(A)⁻³. La positivité de ν(A) doit être dérivée de la masse positive du calendrier, avant toute inversion. Chaque étape demeure une obligation Lean. Cette piste ne remplace ni la forme normale causale, ni la preuve de borne spectrale dans l’autre sens, ni le transport des actions.
