# Suite après la vraie limite de norme centrale positive

Objectif intégral conservé : fermer la vraie limite q³(M_q−λ_q) sur toute la
classe q≡7mod45, puis le raccord causal, les conséquences et le rattrapage
historique. Les modules de limite positive ne suffisent pas à ce but.

1. Construire des approximants positifs rationnels du candidat optimal.
   `candidate_feasible` et `candidate_energy` valent sur tout l’intervalle
   isolant, même sans l’équation de degré six. Vérifier la rationalité des
   cellules pour un paramètre rationnel et la continuité de `pencilEnergy`.
   Régulariser avec un coefficient rationnel η>0 par `uniformCoupling`.
   Le certificat énergétique est ≤pencilEnergy(t)/(1−η). Prouver l’existence
   d’approximants donnant une borne arbitrairement proche de E_*.
2. Effacer tous leurs dénominateurs par un entier D>0 multiple de45.
   Construire les incréments naturels H=D·C, leurs marges de couche et leur
   support. Pour D=45m, les graines `canonicalPlan r` au paramètre97+45r
   permettent A_k=graine(k%m)+(k/m)H. Prouver intégralité, masse, marges,
   profil exactement `charge` et convergence A_k/(97+45k)→C, en couvrant
   tous les résidus de k, sans grille bornée de paramètres q.
3. Appliquer la majoration positive compilée à chaque récupération et
   rapprocher sa borne énergétique de E_*. Combiner avec la minoration
   globale compilée pour fermer la vraie limite des minima sur toute la
   classe. Vérifier séparément les versions causales et leurs quantificateurs.
4. Conserver l’obligation de correspondance explicite de dérivées/hessienne
   dans les coordonnées cubiques et les conséquences historiques. La voie
   polynomiale ferme le raccord positif, sans prétendre compiler des
   déclarations de dérivabilité qui n’ont pas encore été énoncées.

Tout ce plan reste à formaliser et compiler ; aucune nouvelle conclusion
scientifique ni priorité historique n’est établie. Préserver toutes les
sources gelées, le manuscrit, le PDF et les échecs ; aucun commit ni publication.

## Interface possible de récupération

Une représentation par couches naturelles H(a,i,j,k) évite de construire une
liste de cellules pour l’incrément. Les graines disposent déjà de
`naturalPlanLayer` et du raccord de leur cast vers `planTensor`. Pour un
entier m>0 et D=45m, poser, au paramètre k,

    Z_k = naturalLayers(canonicalPlan(k%m)) + (k/m) H
    B_k = cast(Z_k),   A_k = sum over the two natural layers
    q_k = 97+45k.

Le certificat à prouver pour H est cast(H)=D·C, avec C faisable. Les marges
de B_k et la formule k=m(k/m)+k%m donnent le profil exact `charge` et la
masse16q_k+10 ; leur preuve place A_k dans le vrai domaine entier.
Pour chaque r<m fixé et k=mj+r, les couches sont graine(r)+jD·C,
donc B_k/q_k→C par division par q_r+jD. La majoration positive s’applique
à cette suite naturelle j, sans changer ses quantificateurs. Une union
finie des bornes éventuelles sur les résidus fournit la borne pour tous k.
Le passage de k à tous les grands q≡7mod45 doit encore être compilé.

Cette interface et ces calculs restent un plan ; aucun constructeur de
récupération de ce type n’est encore déclaré compilé par le jalon courant.
