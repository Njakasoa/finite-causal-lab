# Préparation du raccord Lean : randomisation indépendante du testeur

13 octobre 2026. Plan de formalisation des arguments déjà présents dans `proofs/memory_minimax.md`, section2, `proofs/adaptivity.md`, section « Réduction des contrôleurs randomisés », et `manuscripts/degree_six/main.tex`, proposition de réduction aux calendriers. Ce document ne constitue ni une compilation ni un théorème nouveau. Les sources Lean restent gelées pendant le rejeu018.

## Objets et ordre des quantificateurs

Les alphabets A,O sont finis, A non vide, l’horizon vaut3. Le même testeur et la même distribution de son aléa sont utilisés dans l’expérience réelle et idéale. Son aléa est indépendant du label choisi et de tous les tirages privés de la machine ; le label peut être fixé avant de choisir une politique dans le supremum, comme dans le contrat actuel. Le testeur voit le passé complet, actions et observations incluses.

Une table déterministe est d : Π(t:Fin3), History A O t.val→A. L’ensemble D de ces tables est fini. Une politique comportementale est π de même type, à valeurs dans Distribution A. La mémoire persistante de la machine reste S ; les tables du testeur ne sont pas un registre supplémentaire de la machine.

## Sens comportemental vers mélange de tables

L’ensemble fini des nœuds est N=Σ(t:Fin3), History A O t.val. Pour chaque nœud n=(t,h), poser K_n=π(t,h). Construire d’abord une loi produit finie sur les fonctions N→A :

    μ(d)=∏_(n∈N) K_n(d(n)).

La normalisation suit de Σ_d∏_nK_n(d(n))=∏_nΣ_aK_n(a)=1. La non-négativité est immédiate. Le passage entre N→A et D est une équivalence explicite, sans changement de poids. Aucun solveur numérique ni tirage effectif n’intervient.

Pour un transcript h de longueur3, les trois nœuds visités sont (0,vide), (1,h|1), (2,h|2). Leurs temps les rendent distincts, même si les actions/observations coïncident. La masse des tables qui choisissent les trois actions de h est donc

    μ({d : d(t,h|t)=action_t(h), t=0,1,2})
      =∏_(t=0,1,2) π(t,h|t)(action_t(h)).

Toutes les coordonnées non visitées s’intègrent à1. Cette identité doit être démontrée par sommes finies sur fonctions, avec un lemme de contrainte sur un ensemble de nœuds distincts ; elle ne suppose aucune probabilité positive d’une histoire.

Prouver ensuite une formule explicite de la loi de transcript de la machine : la probabilité de h est le produit des trois probabilités d’action ci-dessus, multiplié par

    Σ_(s0,s1,s2,s3) E(s0|i)
      Q0(y0,s1|s0,a0) Q1(y1,s2|s1,a1) Q2(y2,s3|s2,a2).

Cette dernière quantité ne dépend pas de la table du testeur, une fois le transcript fixé. Les définitions `initialLaw`, `advance`, `firstLaw`, `secondLaw`, `thirdLaw` et `transcriptLaw` doivent donner cette formule, par normalisation des images et réassociation des sommes.

En déduire, pour toute machine M et tout label i,

    transcriptLaw(M,π,i)=Σ_(d∈D) μ(d) transcriptLaw(M,deterministicPolicy(d),i).

Le même μ sert simultanément M et la source idéale, car il ne dépend que de π. La convexité de TV déjà compilée donne alors la réduction du supremum comportemental au maximum sur D. La finitude/non-vacuité de D et les bornes de TV justifient ce maximum, plutôt qu’un supremum manipulé sans hypothèses.

## Testeur à graine persistante indépendante

Définir explicitement un testeur à graine finie : une loi ρ sur Σ et une table déterministe d_σ pour chaque σ. Conditionner sur σ produit une politique déterministe sans modifier les noyaux de la machine. Sa loi est le mélange commun Σ_σρ(σ) transcriptLaw(M,d_σ,i). La convexité donne directement la borne par le pire testeur déterministe. Il n’est pas nécessaire, pour cette borne, de diviser par la probabilité d’une histoire ni de fabriquer des conditionnelles sur les événements nuls.

Un testeur utilisant une source d’aléa générale doit être projeté sur l’ensemble fini D des tables induites : la mesure des fibres donne une distribution sur D. Le raccord mesurable correspondant reste à formaliser si un espace de graines général est inclus dans l’énoncé final ; une preuve seulement pour Σ fini ne devra pas être annoncée comme couvrant arbitrairement tous les espaces probabilisés.

La graine du testeur est indépendante de M. Une graine corrélée avec l’état caché du simulateur ne satisfait pas ce contrat. Si le testeur a un budget de mémoire distinct, fixer sa graine ne l’autorise pas à accéder à un historique absent de son interface ; la présente réduction vise d’abord le testeur à mémoire de transcript complète du manuscrit D6, pas toutes les classes de contrôleurs à mémoire bornée du registre historique.

## Vérifications de portée

L’idéal randomisé n’est pas une masse ponctuelle. L’identité TV=1−probabilité du transcript idéal est appliquée seulement après fixation d’une table déterministe et d’un label. Le mélange couvre ensuite la randomisation. Les préparations mixtes utilisent encore la même machine et la même politique pour tous les labels, via le lemme déjà compilé de mélange commun.

La définition de ε_q reste inf_M sup_(i,π), avec M choisi avant le label et la politique. Le raccord de randomisation ne démontre pas la formule ν(A)⁻³, la forme normale des noyaux ou leur transport par actions. Ces obligations restent séparées. Le prochain code Lean doit apporter les distributions produits et les identités de lois, puis compiler avant tout enregistrement comme résultat formel.
