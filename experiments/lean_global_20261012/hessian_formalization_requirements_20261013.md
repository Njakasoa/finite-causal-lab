# Obligation distincte : dérivées et hessienne du fonctionnel probabiliste

13 octobre 2026. Énoncés à formaliser depuis le manuscrit0.2, lignes187–202 et364–367. Ce relevé est une préparation, pas une preuve Lean compilée. La limite tensorielle déjà close suit une identité polynomiale exacte ; elle ne suffit pas à revendiquer les dérivées ci-dessous.

## Variables et domaine

Utiliser les coordonnées probabilistes p_ri, et non les amplitudes ℓ³ de `unitDomain`. Leur domaine est le produit des trois simplexes : p_ri≥0 et Σ_i p_ri=1 pour chaque r. Les dérivées sont prises uniquement lorsque chaque p_ri>0. Pour un tenseur réel A≥0 sur Fin16³,

    G_A(p)=Σ_e A_e h_e(p),  h_e(p)=(∏_(v∈e) p_v)^(1/3).

Le raccord à `Tensor.evaluate` utilise p_ri=x_ri³ et x_ri≥0. Les puissances réelles et leurs identités doivent être démontrées sur le domaine positif, afin de ne pas confondre une racine réelle et une puissance totale à base négative.

## Dérivées à énoncer explicitement

Pour un sommet v de l’arête e : ∂_v h_e=h_e/(3p_v), ∂²_vv h_e=−2h_e/(9p_v²). Pour deux sommets distincts u,v de cette arête : ∂²_uv h_e=h_e/(9p_up_v). Toute dérivée en une coordonnée absente de e est nulle ; en particulier deux coordonnées distinctes d’un même mode ne contribuent pas à la même arête.

Pour deux directions z,w, la forme bilinéaire attendue est

    D²h_e(p)[z,w]=−(h_e(p)/9) Σ_(u<v dans e)
      (z_u/p_u−z_v/p_v)(w_u/p_u−w_v/p_v).

Le cas z=w donne la négativité de la hessienne. Il faudra relier le tableau des coefficients à la vraie dérivée de Fréchet seconde, et non seulement définir un tableau portant le nom de hessienne. Une présentation par dérivées coordonnées doit aussi prouver cette identification.

Les seules formes non nulles de dérivées coordonnées troisièmes ont coefficients10/27 pour trois fois le même sommet, −2/27 pour deux fois un sommet et une fois un autre, et1/27 pour trois sommets distincts. Ces valeurs doivent être obtenues par dérivation, pas prises comme axiomes. Une borne uniforme découle de p_v≥a>0, p_v≤1, A≥0 et Σ_e A_e=16q+10. La masse, plutôt que le nombre de cellules positives ou la connexité, contrôle la somme des bornes.

## Identification du Laplacien limite

Le Laplacien compilé est `DegreeSix.Coupling.laplace B`, avec forme bilinéaire `bilinear B z w`, somme pondérée des trois différences par cellule et par couche. La formule exacte sur les directions et l’identité `bilinear_laplace` évitent une ambiguïté sur le signe et la normalisation.

Pour une suite naturelle q→∞, supposons que les deux couches centrales A_q/q convergent cellule par cellule vers B et que le point de référence probabiliste p*_q est celui du paramètre scalaire construit. Ses coordonnées tendent vers1/16 et sont strictement positives ; le point demeure finalement dans un compact intérieur commun. Les limites de monômes et quotients doivent donner

    q⁻¹D²G_(A_q)(p*_q)[z,w] → −(16/9) bilinear(B,z,w).

La formulation matricielle correspondante a pour diagonale−(32/9) fois la marge totale de B, pour coefficient entre modes distincts (16/9)Σ_(e contenant u,v)B_e, et zéro entre coordonnées distinctes d’un même mode. Pour le couplage faisable à marges1, la diagonale vaut−32/9.

La positivité des cellules limites de B n’est pas nécessaire pour ce calcul de dérivées : le point de dérivation p*_q reste positif même si B est singulier ou possède des cellules nulles. Cette observation ne ferme pas l’obligation supérieure sur les normes à limite singulière ; elle distingue seulement les hypothèses du calcul de hessienne de celles de la localisation des maximiseurs.

## Portée finale à préserver

La courbure globale au bord déjà compilée utilise AM–GM. Les dérivées intérieures ne doivent pas être extrapolées aux coordonnées nulles. Le Taylor sur un compact intérieur commun exige des points et des segments admissibles, une borne de dérivée troisième et les normalisations de chaque mode ; sa formalisation devra citer les objets construits. Aucune symétrie du maximiseur, inversion d’un Laplacien singulier ou positivité de toutes les cellules d’un minimiseur ne doit être ajoutée implicitement. Les normes et les variantes de convergence des formes bilinéaires devront être explicites dans l’énoncé Lean final.
