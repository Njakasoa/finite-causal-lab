# Contrelecture conceptuelle EG40

Textes lus : `proofs/extreme_two_pair_bound.md`,
`experiments/round40/check_extreme_gap.py`, et l'audit de domaines
`experiments/round40/domain_verification.json`. Revue Sol6.1Max,
tour40, distincte du constructeur root. Aucun fichier root modifié.

Avis favorable sur la portée et le raccord, sous les contrôles exacts
documentés. Les six poids doux affichés reproduisent bien totalcube2,
totalligne1, marqueJ2α, marqueK2ρS, marqueLαS, marqueI/n4ρ.
Les zéros autorisent les sous-supports sans nouvelle liberté de poids.
La collision ν=λ ne change pas le support2λ : p11<2λ reste strict.

La stricte positivité du gap est correctement déduite des coefficients
purs aux sommets finis : un point avec p+q>0 doit utiliser un tel sommet,
et les quatre coefficients de bande y sont strictement positifs,
extrémités comprises. Il n'est pas nécessaire de supposer tous les
points de la relaxation réalisables CP.

La normalisation projetée `K(X,U)=3(p+q)d` est cohérente avec TP39/CL40.
Pour D>0, le signe opposé du gap suit de U<X. Pour D=0, l'adjugée
donne NX=NU=0 sans division : la stricte positivité exclut également
ce cas. PSD exclut D<0 pour un vrai couplage. Aucun emploi injustifié
de l'inversion n'a été identifié.

Enfin STu et COx donnent ν≥(l+r)(1−λ)/(3l). Si ν≤λ,
λ≥(l+r)/(4l+r)>1/3, incompatible avec λ<1/4. L'exclusion de cet
ordre, collision comprise, est donc valide. L'ordre λ<ν reste ouvert
et aucun résultat de rationalité n'en est déduit.

Le contrôle par différences de paires et la formule combinatoire directe
Bernstein fournissent des constructions distinctes de celles productrices.
Les 2640coefficients et4mutations sont des contrôles exacts exhaustifs
sur ces deux domaines, pas une grille de noyaux. Cette revue n'est pas
une nouvelle exécution de leur calcul ni une formalisation compilée.
