# NR71 — reconstruction normale de114−, A=1,k2/3

Preuve algébrique exacte, contre-vérifiée depuis une seconde reconstruction
matricielle par le contrôleur racine71. Ce lemme reste distinct du certificat
final, plus court, d’exclusion. Aucune priorité historique ni formalisation
compilée n’est revendiquée.

Le contrat est celui de PL71 : IG/CP/PB,T3,huit populations positives,
hard1000 strict, une paire dure utilisable, carte114− hard10,t>1 et les
sept colonnes douces tendues pour un même dual. Les masses peuvent être
nulles et la matrice énergétique singulière. Poser

    A=1, k=r−b0∈{2,3}, p=1/l, q=1/r, z=p/q=r/l,
    α=p=zq, ρ=1−kq, ρS=1−(k+1)q,
    V=(1,1−a²,a,a,t), a∈[1/2,1), t=w/X>1.

Ici z est un rapport de tailles, distinct du contraste historique aX ; q
n’est pas la taille de la limite IG. Les populations donnent l≥3,r≥k+2,
1/2<z<2 etρS≥q>0.

## Dénominateur de t de signe établi

Dans la normalisation gelée68, Mhat=9pq(p+q)M, charge=3pq*b5,
H=3(p+q)(2q−p),J=3(p+q)(2p−q). M0 fixe θ=hardcube011=0 et
φ=softline20=0 ; aucune positivité de M0 n’est supposée. Soient

    r=M0 V, C=charge_w, R=r_w,
    Nh=C*r_y−charge_y*R,
    Ns=R*(charge_u−charge_z)−C*(r_u−r_z).

Les identités vectorielles68 donnent θ=Nh/(HC),φ=Ns/(2aJC) et
X=3(p+q)C/R à tout candidat. H,J,C,a sont strictement positifs. Elles
ne requièrent ni inverse de M ni déterminant non nul.

Retirer le facteur commun positif 3zq⁴ et écrire

    Nh/(3zq⁴)=n0−D*t,
    Eh=HC/(3zq⁴)=(z+1)(2−z)(3k+1)ρS>0,
    Es=2aJC/(3zq⁴)=2a(z+1)(2z−1)(3k+1)ρS>0.

Avec Fk défini dans NR70, le calcul exact donne

    D=−2(k+1)Fk>0.

La stricte positivité est celle du lemme NR70, sur le domaine nécessaire
z≥(3k+1)/8,z≤2,0≤q≤1/(4k−2z). Les15coefficients rationnels stricts
par k,30 au total, ont été rejoués par le contrôle racine71. Cette division
n’utilise donc aucun polynôme de signe indécidable.

Poser θ=qζ. Alors

    N=n0−Eh*qζ,       t=N/D.

Cette formule conserve ζ=0. Si U=angular/(3zq⁴)=U0+U1t et
W=radial/(3zq⁴)=W0+W1t, les deux compatibilités sont exactement

    Ω=(D*U0+U1*N)/q=0,
    Γ=(D*W0+W1*N)/q=0.

Les deux numérateurs sont divisibles par q comme polynômes. Le passage
est réversible pour q,D>0, sans supposer que M soit inversible.

## Les quatorze masses

Écrire Ns/(3zq⁴)=s0+s1t. La quantité η=(φ−1)/q est reconstruite par

    η=[D*(s0−Es)+s1*N]/[q*D*Es].

Le numérateur est exactement divisible par q ; le dénominateur restant
D*Es est strictement positif. Les masses sont, dans l’ordre indiqué :

| Couche | Cellules | Masses |
|---|---|---|
| dure | cubes100,010,001,011 | q(2k−4z+ζ), 2−q(2k+ζ), q(4z−ζ), qζ |
| dure | lignes10,20,01 | q(4k+2−8z+ζ), q(8z−3k−1−ζ), ρS |
| douce | cubes100,101,110 | 2q(k+1−z), 2ρS, 2zq |
| douce | lignes01,10,11,20 | q(4k+η), q(−2z−η), q(2z−4k−η), 1+qη |

Les quatre masses fixes ρS,2q(k+1−z),2ρS,2zq sont strictement
positives sur le domaine physique. Les dix autres signes sont conservés
dans model.py. Pour les quatre lignes douces, leur mise au numérateur
multiplie seulement par D*Es>0.

La nécessité d’exposition est (D*(1+a−a²)−N)/q≥0, et t>1 donne N−D>0.
Pour l’échelle, écrire R=q³*Rbar/D et C=q²*Cbar, avec
Cbar=(3k+1)zρS>0. Alors

    X=3(z+1)Cbar*D/Rbar,
    w=3(z+1)Cbar*N/Rbar.

On conserve Rbar>0, Rbar−6(z+1)CbarD≥0 et
Rbar−6(z+1)CbarN≥0. Le dictionnaire nonnegative_polynomials contient
leurs relaxations fermées ; R et above_one sont stricts pour un candidat.

## Interface et portée

reconstruct(k) dans model.py retourne des polynômes exacts en
(z,q,a,ζ,unused,unused), les deux compatibilités, N,D,Eh,Es, les dix
signes de masses variables, l’exposition et les trois signes d’échelle.
export_model.py enregistre leurs coefficients ; aucun calcul flottant.
Le contrôle racine check_normal_model.py vérifie46identités depuis
round68/model.py, source distincte de round68_review employée ici.

Le modèle seul n’affirme aucune exclusion. La preuve finale utilise
directement un résultant, Nh≥0 et l’exposition, sans avoir besoin de
reconstruire t par NR71.
