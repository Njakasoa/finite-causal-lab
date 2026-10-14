# Suite après la minoration asymptotique globale

Les modules d’extraction et la minoration globale ferment les points 1 et 2
du plan `amplitude_tests_next_steps.md`, après rejeu validé. Ils ne ferment pas
le point 2 de l’objectif complet : la vraie limite des minima tensoriels.

1. Pour une limite centrale strictement positive, écrire les vrais maximiseurs
   sous la forme y_n(1+h_n). La localisation cubique compilée et y_n³≥1/32
   donnent |h_n|=O(q_n⁻²). Extraire q_n²h_n dans un compact ; les trois
   contraintes exactes de cubes imposent le centrage de la limite. Contrôler
   le reste cubique dans l’expansion exacte des vrais maximiseurs, puis
   raccorder leur limite de valeur à γ·energy(C,δ). Ne pas supposer cette
   majoration sur les faces singulières.
2. Construire la récupération entière au profil canonique exact. Séparer
   régularisation positive, approximation rationnelle conservant les marges,
   arrondi et réparation des degrés. Le constructeur universel actuellement
   compilé borne les erreurs mais ne suffit pas à fixer le profil exact.
3. Combiner cette majoration/récupération avec la minoration globale déjà
   compilée, puis conclure la vraie limite sur toute la classe q≡7mod45.
   Raccorder ensuite les conséquences de degré six, le contrat causal et
   les autres obligations historiques. Formaliser chaque étape et compiler
   avant tout éventuel commit de recherche. Aucun commit ni publication ici.

## Piste constructive à vérifier dans Lean

Le candidat offre une voie plus spécifique que la densité rationnelle d’un
polytope arbitraire. Les théorèmes compilés `candidate_feasible` et
`candidate_energy` valent pour tout paramètre réel dans l’intervalle isolant,
sans hypothèse `thetaPoly.aeval t=0` ; cette dernière intervient dans
l’optimalité. Il reste à prouver que les cellules sont rationnelles pour un
paramètre rationnel, la continuité de `pencilEnergy` près de θ et les bornes
de régularisation pour des paramètres rationnels tendant vers θ. Ceci est
une proposition de chemin formel, pas une nouvelle preuve compilée.

Pour un incrément naturel H=D·B à D multiple de45, les graines canoniques
`canonicalPlan r` réalisent déjà exactement le profil `charge` au paramètre
97+45r. En écrivant D=45m et k=jm+r, le plan ou tenseur
graine(r)+jH devrait couvrir q=97+45k, avec une famille finie de graines.
Restent à compiler : effacement des dénominateurs, marges de H, support,
masse, profil exact, convergence normalisée et union des résidus. Aucune
de ces obligations nouvelles n’est réputée close par cette note.
