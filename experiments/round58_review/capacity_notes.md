# Stationnarité scalaire : capacité conditionnelle et raccord CI/SC

Tour58. Corollaire analytique des critères existants SC.3 et CI.3–4,
pas un nouveau remplacement de leur critère nécessaire et suffisant.
Le contrat reste IG/CP/PB, horizon fixé et marges séparées par couche.

## Capacité nécessaire sur la face arithmétique

Pour un profil minimal marqué δ_v=ε_v−f_type, poser
N=||δ||²>0, μ_j=(T−j)fL+jfH, d_j=floor μ_j, τ_j=μ_j−d_j et
D=Σ_j b_j τ_j(1−τ_j). Sur la face arithmétique, M=d_j ou d_j+1
dans chaque couche ; lorsque τ_j=0, M=d_j exactement.

Noter ν_v la masse incidente à v des cellules au niveau STRICTEMENT
supérieur, uniquement dans les couches τ_j>0. Puisque toutes les marges
de couche à ce sommet sont u_type,j,

    0≤ν_v≤a_type:=Σ_(j:τ_j>0)u_type,j.

L'équation propre nécessaire à l'égalité scalaire est
M_Bδ=(D/N)δ, où M_B=Σ_e B_e 1_e1_eᵀ. La somme des charges d'une
cellule est−τ_j plus son indicatrice de niveau supérieur, donc

    ν_v=t_type+κδ_v,
    t_type=Σ_j u_type,j τ_j,  κ=D/N.                  (C58.1)

C'est SC.3 avec ses couches de fraction nulle omises. Lorsque les deux
marques d'un type sont présentes, on obtient les deux capacités nécessaires

    κ f_type≤t_type,
    κ(1−f_type)≤a_type−t_type.                       (C58.2)

Ces capacités restent seulement nécessaires. Elles ne remplacent pas la
faisabilité simultanée des marges et des covariances de SC.2. En particulier,
il faut garder a_type plutôt que1 si une couche a τ_j=0.

## Distinction entre la borne arithmétique et le potentiel scalaire

Un échec de(C58.2) exclut l'équation propre sur la face arithmétique,
donc impose E_global>B_AC=N²/(TN−D). Cela ne suffit pas seul à exclure
tout potentiel optimal proportionnel à δ : la variance réellement minimale
D* peut être strictement supérieure à D.

Si un couplage réalise D, en revanche D*=D. Un potentiel global
h=αδ≠0 obligerait son couplage associé à minimiser cette variance, car
le coût à h fixé est α² fois celui à δ. La stationnarité et le produit
avec δ imposeraient alors α=N/(TN−D), et E=B_AC. Ainsi la faisabilité
de la face D, jointe à l'échec de(C58.2), exclut tout potentiel scalaire
global. C'est le raccord précis avec SC.1–2, singularités incluses.

## Application exacte au profil central NS58

Pour T=5,m=23,l=13,r=10,q≡81mod325,

    fL=7/65, fH=19/25,
    μ2=599/325=1+274/325, μ3=811/325=2+161/325,
    b2=19, b3=4, N=4994/325, D=371122/105625,
    κ=185561/811525,
    (uL,2,uL,3)=(57/65,8/65),
    tL=16906/21125, aL=1.

Un bas marqué nécessiterait ν_v=tL+κ(1−fL)>1, puisque

    κ(1−fL)−(1−tL)=3503/811525>0.                    (C58.3)

La même obstruction apparaît dans CI.4, de façon agrégée. Les intervalles
de covariance sont

    I2=[−2244/21125,1071/21125],
    I3=[−2254/21125,2296/21125].

La cible vaut75337766/52749125, tandis que19sup I2+4sup I3=29533/21125.
Le déficit est24521/811525, soit7fois(C58.3), où7=TlfL est le nombre
total de bas marqués. Il n'y a aucune allocation modale implicite dans
cette condition nécessaire.

Les14masses du certificat NS58 réalisent précisément M∈{1,2} en couche2
et M∈{2,3} en couche3 ; leur variance est D. Donc D*=D, et le raccord
précédent exclut ici la scalarité de l'optimum. Le certificat énergétique
complet la prouve aussi indépendamment, par unicité et coordonnées explicites.

Les planchers des deux moyennes sont différents et traités séparément.
La centralité signifie μ2,μ3∈(1,T−1). Cet exemple ne tranche pas une
hypothèse plus étroite imposant un plancher commun, et aucun théorème
général d'atteinte scalaire dans une région centrale n'est obtenu ici.
