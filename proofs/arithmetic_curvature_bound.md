# Correction arithmétique de la borne d’énergie

Statut : preuve analytique locale ; dépend de IG pour l’interprétation
asymptotique. Aucune formalisation compilée. Outil élémentaire de variance
entière, sans revendication de nouveauté ; audit dans `literature/round18.md`.

## AC.1 — Contrat et hypothèses

Reprendre le contrat de `integer_gap_limit.md` : UN encodeur et UN transducteur
pour TOUTES les préparations et politiques adaptatives ; label accessible
uniquement à l’initialisation, action avant observation i+u modulo n ; m états
persistants, temps externe, aucune graine persistante extérieure. Fixer m,T,r,
0<r<m, n=mq+r, l=m−r, k=floor(Tr/m), h=Tr−km et c>0 de IG.
Le succès optimisé est M_q^(−T). Aucun horizon variable avec q n’est inclus.

Soit δ un profil centré réalisable de couche k et B∈P de IG. Les degrés
relaxés sont d*_L=(T−k)a/(Tl), d*_H=ka/(Tr), a=(m−h)q+r(k+1−T).
Outre δ∈U, on a

    Σ_(t,i haut) δ_(t,i)=0,  Σ_(t,i bas) δ_(t,i)=0.       (AC.1)

En effet, le premier total des degrés entiers est ka, comme celui des
degrés relaxés. Le second découle des sommes par mode nulles.

Pour j=k,k+1, poser w_k=m−h, w_(k+1)=h et

    f_j = partie_fractionnaire[(T−j)d*_L+j d*_H],
    D(q) = Σ_j w_j f_j(1−f_j),   N=||δ||².

D(q) dépend seulement de la classe arithmétique des degrés relaxés,
non du profil entier choisi. Les couches de masse nulle sont omises.

**Théorème AC.** Pour N>0, TN≥D(q). Si TN=D(q), alors Φ(B,δ)=+∞.
Si TN>D(q),

    Φ(B,δ) ≥ c² N² / [2m(TN−D(q))].                    (AC.2)

L’égalité finie dans AC.2 équivaut aux deux conditions suivantes :

1. dans chaque couche de masse positive, toutes les cellules de poids
   positif ont Σ_cell δ∈{−f_j,1−f_j} ; si f_j=0, la moyenne nulle impose 0 ;
2. L_B δ=(T−D(q)/N)δ.

## AC.2 — Preuve

Dans une cellule de couche j, S=Σ_cell δ appartient à Z−f_j. Les degrés
de B dans cette couche sont constants sur les sommets bas et hauts ;
AC.1 implique donc Σ_(cell couche j) B_cell S=0. C’est bien une moyenne
nulle dans CHAQUE couche, et non seulement après leur réunion.

Pour S=z−f et z entier, z(z−1)≥0 donne

    S²+(2f−1)S−f(1−f)≥0.

Après sommation avec poids B dans chaque couche,

    Σ_cell B_cell S² ≥ D(q).                            (AC.3)

L’égalité a lieu précisément sur les deux entiers adjacents décrits
plus haut. Par IG.4,

    0≤Q_B(δ)=TN−Σ_cell B_cell S²≤TN−D(q).

Si Q_B(δ)=0 et N>0, la restriction x=tδ dans IG.5 diverge dans un sens,
car son terme linéaire n’est pas nul. Sinon maximiser cette restriction
fournit c²N²/(2mQ_B(δ)), d’où AC.2. L’égalité dans cette restriction
exige et suffit que δ soit vecteur propre de L_B sur U, de valeur
propre Q_B(δ)/N>0 : la stationnarité dans tout U le montre. L_B préserve
U, donc il s’agit aussi de l’égalité vectorielle complète indiquée.

Enfin, la dérivée de N²/(TN−D) vaut

    N(TN−2D)/(TN−D)².

La borne est donc croissante dès TN>2D. Un minimum arithmétique N_min
peut alors exclure tous les profils de norme supérieure sans énumérer
les tenseurs ni supposer la suffisance d’une variance minimale.

## AC.3 — Limites et emploi

AC est un raffinement de IG.7, pas une formule générale du minimum :
les deux conditions d’égalité peuvent être incompatibles avec P.
Le contre-exemple binaire archivé en round17 montre pourquoi le contrôle
de la variance ne remplace pas l’identité vectorielle propre.
Pour transférer une égalité à M_q, vérifier la faisabilité de graines
entières dans chaque classe, puis utiliser la régularisation de IG.7.
Un support singulier ne justifie pas directement une famille asymptotique.
