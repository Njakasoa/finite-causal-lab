# Suite après le gradient et la matrice en coordonnées

13 octobre 2026. Les cinq modules et l’audit des 36 nouveaux théorèmes sont acceptés dans le rejeu gelé validation_024 ; l’enregistrement local utilise la procédure de clôture associée. L’objectif intégral reste actif.

## Taylor réel et segments

Préserver la préparation historique `hessian_coordinate_taylor_plan_20261013.md`. Ses obligations de gradient et de matrice reçoivent désormais des preuves distinctes ; le reste de Taylor demeure ouvert. Formaliser la continuité nécessaire des dérivées troisièmes ou la régularité d’ordre trois de la restriction scalaire à un segment, puis identifier toutes les dérivées successives de cette restriction.

Définir s(u)=p₀+u(p₁−p₀), u∈[0,1], et prouver les trois contraintes de simplex. Pour des extrémités dans [a,1], a>0, prouver les mêmes bornes sur chaque coordonnée de tout le segment. La borne troisième compilée est 10·masse(A)/a³ pour A≥0. L’API locale `taylor_mean_remainder_bound` donne une borne prudente avec le dénominateur 2! à l’ordre deux ; un facteur 1/6 exige un autre raccord, par exemple au reste scalaire de Lagrange, avec ses hypothèses vérifiées.

Pour les vrais maximiseurs, utiliser la localisation en coordonnées cubiques sous son minorant central κq, κ>0, ses marges et son majorant R d’erreurs de première couche. Le contrôle de la somme des 48 carrés par K/q⁴ doit être converti en borne sup, puis en intérieur commun, par exemple [1/64,1], au-delà d’un seuil explicite ou existentiel démontré. La masse 16q+10 et une direction O(q⁻²) donnent un reste O(q⁻⁵) ; son produit par q³ doit tendre vers zéro dans Lean.

Pour les essais referenceProbability(q)+q⁻²h, h fixe et centré par mode, prouver séparément normalisation et positivité finale. Ce raccord ne suppose pas la positivité de toutes les cellules du couplage limite. Conserver la distinction avec la localisation des vrais maximiseurs.

## Raccord à l’énergie déjà compilée

La nouvelle limite du gradient résiduel vaut −15δ/128 et la limite hessienne vaut −16/9·bilinear(B). La cible analytique pour l’essai de direction h est donc

    q³(G_A(p*+q⁻²h)−G_A(p*)) → −15·dot(δ,h)/128−8·quadratic(B,h)/9.

Pour u centré dans chaque mode et h=−135u/2048, le membre de droite vaut exactement

    (2025/524288)·(2·dot(δ,u)−quadratic(B,u)).

Ces deux énoncés de Taylor sont des cibles à formaliser, pas de nouvelles limites compilées. La vraie limite D6 et le degré six ont déjà une preuve polynomiale autonome ; préserver cette preuve et ses hypothèses.

Conserver dans la cible de limite les hypothèses complètes : couches éventuellement non négatives et centrales, marges totales exactes q+highIndicator, q naturel divergent, convergence des cellules normalisées et des erreurs de première couche, et direction fixe centrée par mode. La masse 16q+10 doit être déduite des marges. Le reste sur les essais ne requiert pas un minorant strict de toutes les cellules du couplage limite.

## Périmètre intégral

Poursuivre ensuite les conséquences de champs, irrationalité, rigidité et Presburger, dans leurs signatures complètes, et la correspondance exhaustive des 262 affirmations. Une spécialisation D6 ne ferme pas les énoncés généraux031,037,073,075 ou140. Les conjectures réfutées demandent leurs contre-exemples formalisés. Aucune nouveauté ne devient établie par la seule compilation.

Préserver les 383 entrées du rejeu après acceptation, les 4976 fichiers historiques, le manuscrit/PDF et HEAD. Actualiser registre, état et notes à chaque jalon. Chaque nouvelle recherche sera accompagnée de Lean compilé avant tout futur commit autorisé. Aucune publication ni commit dans ce jalon.

## Acceptation du rejeu gelé

Le rapport validation_024 accepte 250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes. Lots : 100 modules en 526.795 s, 90 modules en 273.282 s, 60 modules en 517.909 s. Chaque lot reste sous 590 s. SHA-256 du rapport : `cc88cddd75b03581ca6055fefdc27f576c48074433d464ad478c174af1890c68`. SHA-256 du manifeste de correspondance : `f60542dc208f94a94fa6cf07dc08371a52339dc03df19e035142d7344c29ab3a`.

Les onze obligations compilées sur les douze de la liste de calcul différentiel renvoient toutes à des déclarations de l’audit accepté ; Taylor reste ouvert. Les affirmations historiques générales073 et075 conservent une correspondance partielle, sans changement de leur énoncé original. Le contrôle des constantes de préparation est rationnel exact et distinct d’une preuve Lean de Taylor. Objectif intégral actif.
