# Erreurs et échecs conservés62

1. Un calcul exploratoire interactif avait omis `from itertools import product`.
   La commande a levé NameError à l'impression des coins ; elle a été corrigée
   immédiatement. Aucun certificat ni sortie scientifique n'en dépend.
2. Un message à root a annoncé40cartesρstrictes parmi42diagnostics après
   exclusion de4casρ=1/2. Le compte exact est38. La sortie tangent_discovery.json
   a toujours conservé42cartes et les4exceptions ; aucune donnée n'a été
   réécrite pour masquer cette erreur de compte.
3. Le premier domaine annoncé pour78 omettait α+3ρ+sq≥2. Il était une
   relaxation, pas une description équivalente des marges douces. Root a
   détecté4fauxpositifs et conservé facet_verification.json ; la correction
   et sa comparaison exacte sont dans facet_corrected_verification.json.
   Les4paramètres sont donnés dans la preuve root soft_facets_proof.md.
4. La conjecture de séparation G=Ga−bGb>0 sur tout le domaine fermé
   relâché est fausse. Pour78,s−1, au point
   (α,ρ,p,q,ξ,η)=(1/3,2/3,1/6,1/3,1,1/2),
   Ga=511/1728,Gb=49/72 etG=−77/1728. Le point est à h=0 etξ=1,
   hors du domaine physique strict. Il respecte néanmoins la borne ST
   relâchée b≥1−k(1+a), k=(2q−p)/(3q)=1/2. Cela réfute le certificat
   sur CETTE relaxation ; cela ne donne aucun point critique admissible,
   aucun contre-exemple énergétique ni aucune preuve sur78.

Une confusion de coefficient ST a été corrigée dans l'échange avec root :
k=(2p−q)/(9q) n'était pas la borne utilisée ici. Le bon coefficient de
la borne renforcée issue de S bas est k=(2q−p)/(3q). Le calcul existant
probe_tangent.py utilisait déjà la bonne formule c/(3l).

Le test Bernstein universel initial78,s−1 possède des coefficients
négatifs sur chacun de ses8simplexes. bernstein_78_minus.json les conserve.
Des coefficients négatifs seuls ne réfutent pas un signe de polynôme ;
l'évaluation rationnelle ci-dessus est le contre-exemple exact distinct.
Ce diagnostic ne remplace pas un certificat de couverture du polytope.

La preuve79 retient les frontières d=3 au lieu de les exclure par absence
de la seule colonne cube011. Les quatre autres cubes peuvent encore
porter le circuit w=x. Cette limite de portée a été corrigée avant toute
assertion de théorème ; les masses nulles sont incluses dans le résultat final.
