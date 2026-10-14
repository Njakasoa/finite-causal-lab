# Centrage exact et coordonnées physiques

`GeneralTensorAmplitudeTestData` fixe des tests sur T vecteurs indépendants non négatifs de norme ℓT unitaire, le résidu marginal de la vraie évaluation, le centrage pondéré, et les racines réelles par mode du test brut. Il prouve l'identité d'évaluation normalisée et l'identité marginale pour toute coordonnée test. Aucun axiome de Taylor n'est ajouté.

`GeneralTensorAmplitudeCentering` borne le centrage par2U et prouve sa convergence vers chaque potentiel u centré lorsque y_ti^T→1/m, ainsi que les convergences des sommes bilinéaires et des coefficients quadratiques finis. La positivité de U reste une hypothèse explicite redondante du bornage. Les limites sont formulées sur un filtre quelconque ; aucune extraction ou existence de cluster n'est postulée par ces seuls lemmes.

`GeneralTensorIGEnergyCoordinates` prend le supremum EReal de l'objectif physique `−(c/T)δ·x−m Q_B(x)/(2T²)` sur tous les potentiels centrés. Pour m,T>0, la bijection u=(m/T)x et son inverse donnent exactement la même énergie étendue que l'objectif d'amplitude, y compris +∞. Cela ne donne ni finitude, ni atteinte, ni limite supérieure du problème entier.

Sources et objets actuels doivent être alignés sur leurs derniers essais compilés au gel. Les essais antérieurs échoués ou avec avertissement sont conservés. Toute preuve Lean retenue exclut sorry/admit/native_decide/nouvel axiome mathématique. Le goal intégral reste ouvert.
