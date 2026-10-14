# Relecture locale de la construction CP D6

12 octobre 2026. Relecture par le rédacteur, pas une contre-revue indépendante.
Le statut compilé et audité final est fourni par le nouveau verification.json,
uniquement après succès du rejeu complet. Aucun audit bibliographique ajouté.

## Quantificateurs et objets

Pour tout naturel q tel que q%45=7, écrire q=45k+7 avec k naturel. Pour tout
profil réel δ sur les trois modes et les seize étiquettes, ProfileConditions
est équivalent à l'existence d'un IntegerPlan satisfaisant RealizesProfile.
Les étiquettes, catégories et types sont ceux du modèle D6 existant ; aucune
assertion sur tous formats ou horizons n'est importée de ce résultat.

Les conditions sont : degrés de première couche naturels dans [0,q+σ],
centrage de δ dans chaque mode et somme globale nulle des charges hautes.
La nécessité préexistante est réutilisée sans modification. La suffisance
ne suppose ni profil canonique, ni grand q, ni positif strict, ni symétrie.

## Construction vérifiée dans les sources

1. FiniteAssignment : on identifie les fibres de chaque type à la somme
   disjointe des copies prescrites de chaque étiquette. Toutes les sommes
   sont naturelles. Les bijections couvrent les cas de fibres vides.
2. BinarySchedule : pour une couche de masse N et comptes hauts H_t,
   H_t≤N et Σ_t H_t=jN avec j=1 ou2. Si j=1, une ligne choisit son unique
   mode haut avec multiplicité H_t. Si j=2, elle choisit son unique mode bas
   avec multiplicité N−H_t. La somme de ces dernières multiplicities est N.
   Chaque ligne a donc exactement le bon nombre de modes hauts.
3. Le raffinement par types attribue les étiquettes individuelles tout en
   préservant le motif de chaque ligne et tous les degrés naturels prescrits.
4. IntegerSchedule transforme les lignes en véritables cellules de masse1
   d'une liste IntegerPlan. Répétitions permises ; aucune taille de support
   fixée ni recherche bornée. Les marges se calculent exactement sur la liste.
5. CentralIntegerConstruction assemble indépendamment les deux couches,
   avec le vrai prédicat allowed, puis additionne les deux plans.
6. ProfileConstruction déduit les données naturelles des conditions CP :
   première masse90k+4, seconde masse630k+118. Les degrés de seconde couche
   sont q+σ−D. Leur non-négativité découle de la borne CP, leurs sommes
   modales du total16q+10, leur somme haute globale du total30(q+1).
   Ces comptes sont respectivement jN pour j=1et2.
7. L'identité de charge degreeCharge=δ raccorde la construction à
   RealizesProfile. TensorPlanBridge la raccorde ensuite au vrai domaine
   entier de masse16q+10 et à une comparaison avec integerMinimum.

## Frontière préservée

Ce résultat ferme la suffisance CP dans D6 et son équivalence avec la nécessité.
Il ne prouve pas qu'un plan ainsi construit est proche du tenseur de référence,
ni que ses cellules sont uniformément positives. Il ne donne donc pas encore
le majorant en q^-3, la courbure, la stabilité ou la limite tensorielle complète.
Le constructeur d'arrondi du manuscrit porte sur tous les q≥7200, y compris
les classes autres que7mod45 ; cette portée ne doit pas être réduite.

Les trois fondements logiques usuels seulement sont admis par le vérificateur :
propext, Classical.choice, Quot.sound. Chaque nouveau théorème est listé dans
CPConstructionAudit, avec type affiché et axiomes imprimés. Les essais échoués
et leurs sources restent archivés ; aucun sorry, admit ou nouvel axiome.
