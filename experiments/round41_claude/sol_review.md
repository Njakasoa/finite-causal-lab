# Contrelecture Sol — Claude41, sections B, D et E

Revue analytique demandée par le parent après le gel de CL41.1. Ce
fichier est le seul ajout autorisé hors du dossier central41. Aucun
calcul numérique ni nouvelle expérience n'est revendiqué ici. Les
données utilisées sont `prompt.txt`, `response.md` et le contrôle parent
`identity_verification.json` : 80 identités génériques A/C PASS, C étant
expressément une identité modulo les deux lignes stationnaires Z/U.

## Verdict

Les formules centrales de B, D et du théorème E sont correctes sous
leurs hypothèses indiquées ci-dessous. Elles ne ferment pas les supports
π0/p00. La conjecture de signe reste une conjecture. La fenêtre de masses
reste indispensable après la réduction 4×4 ; la rangée w et η ne sont
pas absorbées par le théorème E.

## B — Compléments de Schur et mineurs de la flèche

Noter V=[v,w] et C=diag(3T/2,3/(2T)). T>0 donne C définie positive et

    V C⁻¹ Vᵀ = (2/(3T))(vvᵀ+T²wwᵀ).

La matrice bloc ℬ admet donc Ψθ comme complément de Schur de C. D'où

    Ψθ≻0 ⇔ ℬ≻0 ⇔ D0θ≻0 et C−VᵀD0θ⁻¹V≻0.

Sur ce domaine d'inversion, `det C=9/4` donne bien

    det Ψθ=(4/9) det D0θ det(C−VᵀD0θ⁻¹V).

Le facteur4/9 est correct. Ce critère reste conditionnel : aucune des
deux positivités de droite n'est prouvée uniformément par cette formule.

Pour le second test, poser `k=κ+t1θ`, `m=4b−t2ω`, `e=2TαS`,
`Pz=4b`, `Pu=2(a−s)`, `τ=t1θ`. Les huit populations positives donnent
ρ>0,αS>0 ; les bornes de cube donnent q00≥0 et
`0≤θ≤min(2ρ,2αS)`. Alors

    k=t1 q00+2t2(α+ρS)≥0,
    2k+2t1>0,
    Pz Pu−τ²=8rlραS−t1²θ²>0.

En effet, `rl=2t1²+5t1t2+2t2²>2t1²` et
`θ²≤4ραS`. Le bloc inférieur en z,u est donc défini positif.
Éliminer X par Schur, puis ce bloc, donne exactement

    A1(Pz Pu−τ²)−m²Pu−e²Pz+2meτ>0,
    A1=2(r+T)−k²/(2k+2t1).

C'est bien une condition nécessaire et suffisante pour D0θ≻0 dans
ce domaine de masses. La phrase « les autres mineurs sont automatiquement
positifs » doit se lire comme les pivots et le bloc z,u employés dans
ce Schur, et non tous les mineurs principaux faisant intervenir y.
Le dernier signe affiché n'a pas été établi uniformément.

## D — Fenêtre de masses

La définition de q00 donne exactement

    v1=4α−q00+ρS−1=3μ1−3−θ.

Avec `γ=Γ/(t1X)`, la rangée w impose

    ligne11=ρSγ,
    ligne01=ρS(1−γ),
    ligne20=η=3μ1−3−Θ,
    ligne10=4−3μ1−ρS+Θ,
    Θ=θ+ρSγ.

Puisque 0<ρS<1 et t1X>0, les quatre masses sont positives ou nulles
exactement si

    0≤γ≤1,
    3μ1−4+ρS≤Θ≤3μ1−3.

Ajoutées aux quatre bornes du cube sur θ, ce sont bien les conditions
D de la réponse. Leur projection en γ libre est J : l'intervalle
`[θ,θ+ρS]` doit rencontrer
`[3μ1−4+ρS,3μ1−3]`, ce qui équivaut à
`3μ1−4≤θ≤3μ1−3`, en plus des bornes du cube.

La formule C pour Γ peut être employée lorsque les lignes Z/U de
stationnarité sont satisfaites ; elle n'est pas une identité de Γ pour
un ξ,θ arbitraire. La définition directe de Γ dans le prompt ne dépend
pas de θ. Le contrôle parent distingue correctement ces deux usages.

La fenêtre contient plus d'information que J parce qu'elle utilise le
γ reconstruit. L'affirmation qu'elle est *strictement* plus fine sur le
lieu de solutions 4×4 demanderait un exemple ou une preuve supplémentaire ;
la seule projection ne l'établit pas sur ce lieu particulier.

Si μ1=1, Θ≤0 et θ,γ≥0 donnent effectivement θ=γ=Γ=0. Alors η=0,
et les masses ligne20 et ligne11 sont nulles. Cela impose une frontière
précise du support. Compter cinq équations pour trois inconnues ne prouve
aucune incompatibilité : des dépendances ou des profils exceptionnels
peuvent subsister. Aucune exclusion, même dite générique, n'est donc
certifiée par ce seul comptage.

## E — Réduction par génératrices

Employer les coordonnées (y,X,z,u), avec X≠0. Le plan de génératrices

    ξ=Pλ(X,U)=(X−λU,X,λX,U)

vérifie h(ξ)=0. Le paramètre physique est λ=z/X ; λ∈(0,1) exprime
la dominance considérée. Le multiplicateur usuel du lagrangien
`L−t1θh` est t1θ ; θ est sa version normalisée dans les formules.

Soit `r=Ψξ−b′`, `K=PλᵀΨPλ`, `c=Pλᵀb′`, et supposer D=detK≠0.
La projection donne ζ=K⁻¹c et

    r_u=λr_y,
    r_X=−r_y−λr_z.

Pour h=Xy−X²+zu, on a

    2Hξ=(X,−X−λU,U,λX).

Comme X≠0, le résidu projeté r est de la forme `2t1θHξ` exactement
si `Xr_z−Ur_y=0` ; alors `θ=r_y/(t1X)`. Ceci prouve les deux sens
du théorème E pour le système 4×4. L'hypothèse X≠0 doit rester explicite
après l'inversion ; D≠0 seul ne l'implique pas dans un modèle abstrait.

Poser `g=−(1/2)cᵀK⁻¹c`. À la solution projetée, la dérivée d'enveloppe
est bien

    g′=r·(−U,0,X,0)=Xr_z−Ur_y=Φ.

Ainsi `g=−N/(2D)` donne `Φ=−(N′D−ND′)/(2D²)` ; les signes et le
facteur1/2 sont corrects. K a degré au plus2 et c au plus1 en λ, donc
N,D ont degré au plus4. Le terme de degré7 de `N′D−ND′` s'annule
identiquement, donnant bien le degré au plus6.

L'identité complémentaire est également cohérente : définir E comme
le membre droit **sans θ** de la seconde identité sans projections du
prompt. Alors `r_y−r_z/ρ=−E` pour le résidu de référence Ψξ−b′, et

    Φ/X=ρE−(ν−ρ)r_y.

Il ne faut pas appeler E l'équation complète avec son terme θ à gauche.

## Limites et prochaine utilisation sûre

Le théorème E résout seulement la stationnarité sur x=w. Pour obtenir
une selle complète, il faut encore la rangée w, les huit masses D,
les masses douces, les bornes ST/MC et les autres inégalités duales.
Les racines de P ne sont donc pas automatiquement des selles CP.

La formule K_UU fournie est strictement positive sous les huit catégories :
`2(a−s)(1−αS)>0`. Cela garantit le rang au moins1 de K, mais ne
garantit ni D>0 sur tous les paramètres, ni l'inversibilité de Ψθ.
La singularité de Ψθ et D=0 restent distinctes. Au bord D=0, une vraie
stationnarité projetée impose `adj(K)c=0` ; la réduction rationnelle
E ne suffit pas à traiter ce bord.

Les signes de la conjecture C n'ont pas été prouvés par A–E. Les deux
échantillons F sont des limites continues s=0 calculées manuellement,
sans exécution, pas des profils entiers du problème. Une preuve de signe
uniforme peut employer les polynômes exacts N,D,P sur une couverture
continue des marges ; un signe obtenu sur une grille resterait seulement
un diagnostic. Une racine algébrique ne réfuterait l'exclusion globale
qu'après toutes les reconstructions et admissibilités ci-dessus.
