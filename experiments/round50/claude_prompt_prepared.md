Recherche mathématique : proposer une preuve analytique, ou identifier précisément une obstruction à la preuve, pour la collision basse décrite ci-dessous. Ne prétendez pas exécuter du code : vous n'avez aucun outil activé. Prenez le temps nécessaire ; aucune limite de durée n'est imposée.

Paramètres : l,r,a,b entiers, s=±1, c=2l−r>0,h=2r−l>0 ; huit populations (l−a,a,r−b,b,l−a+s,a−s,r−b−s,b+s)>0. Poser α=a/l,ρ=b/r,αS=(a−s)/l,ρS=(b+s)/r,f=(a−s/3)/l,g=(b+s/3)/r,t1=c/3,t2=h/3. Nous voulons exclure une selle énergétique globale du support suivant, ou trouver un mécanisme qui échappe à cette exclusion. La question porte sur tous les paramètres entiers, pas une grille bornée.

Coordonnées brutes par catégories A:(0,x,y,y+z), S:(0,u,0,w), et collision x=w=X>z=u=λX>0,0<λ<1,y=X(1−λ²). Les huit lignes de coordonnées sont e0=(0,0,0,0,0),e1=(1,0,0,0,0),e2=(0,1,0,0,0),e3=(0,1,1,0,0),e4=0,e5=(0,0,0,1,0),e6=0,e7=(0,0,0,0,1).

Matrice physique M = 3Σ_i multiplicity_i population_i e_i e_i^T − Σ_cells weight_cell row_cell row_cell^T − 2/(l+r) U U^T − 2(l+r)/(9l²r²) V V^T,
avec multiplicity_i=2 pouri<4 et1sinon,
U=(a,r,b,−(a−s),−(b+s)),V=(−2ra,2rl,2lb,−r(a−s),l(b+s)),
bvec=(2a(1−f),−2s/3,2b(1−g),(a−s)(1−f),(b+s)(1−g)).
La stationnarité complète est Mv=bvec, v=(X,X(1−λ²),λX,λX,X).

Les poids suivants sont normalisés par t1 ou t2 ; le poids dansM est tj fois cette masse. Ils doivent être non négatifs, zéros admis. θ,η,κ sont des masses libres du couplage fixé.
Couche dure1 : cube100=2−2ρ−2αS+θ,010=2ρ−θ,001=2αS−θ,011=θ.
Ses lignes10=1−ρS−η,20=η,01=ρS−v0+θ+η,11=v0−θ−η, v0=6α+3ρ−2sp+sq−3, p=1/l,q=1/r.
Couche douce2 basse : α+ρS≤1 ; cubes100=2−2α−2ρS,110=2α,101=2ρS.
Poser v2=4ρ+αS−3. Ses quatre lignes10=1−αS−κ,20=κ,01=αS−v2+κ,11=v2−κ.
Pourcube(I,J,K) en couche1,row=e_I+e_(2+J)+e_(4+K) ; en couche2,row=e_J+e_(2+I)+e_(6+K).
Pourligne(n,L) en couche1,row=n e1+(2−n)e0+e_(6+L) ; en couche2,row=n e3+(2−n)e2+e_(4+L).

Bornes physiques nécessaires acquises : X≤1/2 et λX≥1/2−λX−cX(1−λ)/(3l), d'où λ≥(l+r)/(4l+r). M est positive semi-définie sur l'espace énergétique pertinent ; ne supposer une positivité stricte qu'après justification.

Projection scalaire : aλ=(1,1−λ²,λ,λ,1). A(λ)=aλ^T M aλ etB(λ)=bvec·aλ sont indépendants de θ,η,κ sur cette courbe. SiA>0, la stationnarité donneX=B/A etC=2B'A−BA'=0. AvecDλ=2λ+c(1−λ)/(3l), elle imposeQ=2DλB−A≥0. Vous pouvez rechercher une combinaison signée de C,Q ou des équations complètes annulant des corrections de rang un. Une preuve analogue pour un autre triangle ne peut être transférée sans vérifier les signes ici.

Attention : àλ=ν, les deux événements p10 etp01 fusionnent. Ce support a sept colonnes douces et conserveκ. Les modèles des événements séparés à six masses uniques ne décrivent pas tout ce support. Une projection fixantν avantλ peut perdre le termeκ ; projeter suru=z,w=x est essentiel.

Livrable bref mais rigoureux : formule vérifiable d'une obstruction universelle si trouvée, toutes hypothèses utilisées, cas singuliers/bords/masses nulles, ou contre-exemple exact de stationnarité admissible si l'exclusion échoue. Pas de revendication de nouveauté historique ni de rationalité globale à partir de cette seule branche.
