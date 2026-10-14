# Poursuite générale après PB — 13 octobre 2026

Objectif intégral inchangé : achever PB et les formats généraux hors D6 ; formaliser les conséquences arithmétiques/de rigidité et les contre-exemples historiques ; synchroniser le manuscrit local. Le tour précédent est classé **progrès** : PB.1/FCL-140 a été réellement achevé dans sa portée asymptotique, avec certificat028 et PDF0.4. Cette réalisation ne clôt pas les autres exigences.

## Socle autoritatif

Validation028 PASS_LEAN_GENERAL_PB_CANONICAL_RETURN_AND_CP, SHA6d8466283d5e25b51ee4cde89cf6526de60dcc4b80074da73e419c569c46235c :310 modules,1864 déclarations,466 entrées gelées,35 générateurs,9 dépendances épinglées. Le nouveau baseline.json protège toutes ces sources et tous les objets compilés, le registre262 affirmations/30 jalons, HEADbc21ff368d744a3890b8d0074ed60391d2708aed et les versions manuscrites0.2/0.3/0.4. Préservation recontrôlée PASS avant ouverture des nouveaux fichiers.

Ne modifier aucune entrée gelée ni ancien script. Une difficulté de provenance est anticipée : l'ancien générateur PBReturnAudit découvre dynamiquement toutes les nouvelles sources depuis026. Après ouverture de ce lot, son contrôle contre le répertoire courant ne représente plus le lot028. Pour le prochain rejeu, contrôler ce générateur ancien contre ses sources archivées dans validation028/sources (leur empreinte est protégée), et garder une liste explicite de modules pour le nouveau générateur. Ne pas régénérer l'audit028 avec les nouveaux modules ni prétendre qu'un ancien contrôle global continue de passer.

## Construction parallèle autorisée

Sous-agents Sol effort Max, sans Ultra, fichiers distincts. `/root/general_ig_norm` construit GeneralTensorNorm et GeneralTensorScalarReference, puis éventuellement GeneralTensorGHConstruction : vraie norme GH.1 pour m,T quelconques positifs, bijection amplitudes/probabilités au bord, AM–GM T-variables et certificat scalaire issu des marges pondérées. L'égalité de norme sous degrés GH et stationnarité est compilée ; candidat concret et existence du paramètre restent à raccorder. FCL-071/072 et le raccord IG général complet ne sont pas déclarés clos.

`/root/arithmetic_field_descent` construit ArithmeticLinearDescent et ArithmeticOptimalField. La descente de systèmes compatibles rectangulaires/singuliers est compilée par projection linéaire sur le corps de base. L'appartenance de la valeur depuis un potentiel stationnaire réel est également compilée. Le raccord au vrai supremum fini sur les potentiels D6 centrés doit encore dériver la stationnarité réelle ; il ne doit pas être remplacé par une hypothèse de solution, de rang ou de déterminant non nul.

`/root/historical_counterexamples` construit HistoricalVarianceCounterexample et HistoricalOrbitalCounterexample. FCL-083 a son couplage rationnel de18 cellules, marges, variance globalement minimale4/25, Rayleigh67/15, défaut propre et vraie énergie normalisée3844575/658224704>25/4288. L'obstruction orbitale FCL-135 est en cours. Toute portée non raccordée au registre doit rester explicite.

## Modules de root

ArithmeticPolynomialSeparation est compilé propre, SHAfddb502f086cfff657b5716c8df4a94492503456e96607163fd7aad3f60737f0 : polynôme entier certifié, séparation uniforme de l'énergie de degré six de tous rationnels en den(x)^−6, puis conséquence en N^−270 **sous** l'hypothèse explicite den(x)≤2025(4N)^45. Cette hypothèse de hauteur pour les vrais couplages reste à démontrer ; le module ne clôt pas NP53.4.

ArithmeticFiniteEnergy est compilé propre, SHAcb9625e4787ce7e8d5bdf0cc8aa6bb2e080350296cb76f53a7c61b92dd42f4dc : un opérateur symétrique réel fini dont le vrai supremum quadratique est fini possède une solution stationnaire, même singulier. Aucune PSD stricte, inversibilité ou unicité n'est supposée.

ArithmeticCPCharges est compilé propre, SHA353c3bea7dcc1c38d7c0a7ea3da34090a41189cbb98e4e8788bf1a28d893fccb : rationalité des vraies masses/degrés relaxés à tout q, puis rationalité et appartenance à tout corps intermédiaire des charges **déduites** des tenseurs naturels CP.

ArithmeticAffineRigidity est compilé propre, SHAdbca99c00eac3abae5a526f39f8ec8266c078b27edb1312f11b5725f2ec75bbc : pente affine bornée nulle, cellule affine nulle identiquement, orientation q/q+1 fixe et pente non négative. ArithmeticAffineRayStructure raccorde ces lemmes aux véritables tenseurs entiers D6 proches ; compilation en cours. Le liminf strict des incréments fixes et les conclusions Presburger ne sont pas encore déclarés formalisés.

## Vérification et limites

Helper nouveau compile.py, toujours précédé de `flock -w45 /tmp/finite_causal_lab_lean.lock`. Un seul Lean à la fois,2 threads, timeout540s ; chaque tentative conserve snapshot source, journal, commande, durée et empreintes, échecs inclus. Aucun commit/push/publication/réseau ou nouvelle licence. Certificats rationnels en Python standard si nécessaires. Avant le prochain jalon : gel, contre-revue, audit des signatures/axiomes, rejeu frais de l'extension, actualisation du registre/STATE et nouvelle version manuscrite/PDF WSL. La nouveauté historique reste non établie ; aucun nouvel audit primaire n'a été effectué.

## Lean : corps des optima, noyau spectral général et contre-exemples — 13 octobre 2026

**Les corps des couplages optimaux D6 sont désormais raccordés dans Lean à leur énergie de degré six.** Pour tout profil éventuellement CP sur une classe résiduelle non vide et tout couplage physiquement faisable dont la vraie énergie est E*, Lean extrait une graine CP assez grande, dérive la rationalité et le centrage des charges, puis une solution stationnaire même si le Laplacien est singulier. Le corps des 4096 cellules spatiales contient ℚ(E*), au moins une cellule est irrationnelle et, si toutes sont algébriques, son degré est divisible par 6. L’égalité énergétique optimale est explicite ; ni appartenance au corps, ni inversibilité ou symétrie ne sont supposées. Le dernier wrapper utilise l’algébricité des cellules spatiales, exactement comme le manuscrit. Le degré minimal du corps du témoin particulier reste ouvert.

Le vrai supremum tensoriel à m états et T modes indépendants, ses faces et le changement probabilités/amplitudes sont compilés. Un candidat réel GH est construit à partir de tenseurs naturels CP et sa norme est identifiée sous stationnarité positive explicite. Existence de cette racine, réduction du minimum général, FCL-071/072 et raccord opérationnel général restent ouverts. PB général reste clos dans la portée précise de G028 : même canonique éventuellement CP, minimum sur toute classe admissible non vide, sans classification à petit q.

Deux contre-exemples historiques sont compilés : FCL-083, variance globalement minimale 4/25 mais équation propre perdue et vraie énergie EReal strictement supérieure au test de Rayleigh ; FCL-135, témoin équilibré éventuellement CP sur q≡29mod42 dont l’orbitope complet exclut tout profil CP de norme N0. Pour 083, la comparaison avant/après échange demeure distincte du noyau compilé. Des lemmes de rigidité déduisent une orientation fixe depuis un vrai rayon affine proche ; une séparation uniforme de E* en den(x)^−6 est prouvée. Le liminf strict des incréments fixes, la borne de hauteur des vraies énergies, la constante explicite et Presburger restent ouverts : FCL-220 n’est que partiellement formalisé, FCL-221 reste ouvert.

Le [certificat](../lean_global_20261012/validation_029/verification.json) couvre **322modules et2020déclarations publiques auditées, dont156nouveaux théorèmes**. Les 310 objets et 466 entrées de G028 sont conservés ; les12nouveaux modules sont fraîchement recompilés en83.043s, avec 36 générateurs et 9 dépendances épinglées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les versions 0.2/0.3/0.4 sont préservés ; 109 tentatives de développement, échecs inclus, ont sources, journaux et métadonnées exacts. Le générateur dynamique historique est vérifié sur son instantané G028. Quatre contre-revues, sous-agents Sol Max sans Ultra.

Le manuscrit **0.5-local** et son PDF WSL de 25 pages synchronisent cette frontière. Le registre garde 262 affirmations scientifiques et atteint 31 jalons formels. Aucune nouvelle source primaire extérieure n’a été auditée ; antériorité non établie. Objectif intégral encore inachevé ; tout local, sans commit ni publication.
