# Pénalité quantitative pour une covariance incompatible

Boucle20, 10 octobre2026. Preuve analytique élémentaire ; aucune nouveauté
revendiquée, aucune formalisation compilée. La c-optimalité inverse est connue.
Cette note rend effective la séparation qualitative de SC, y compris en dehors
de la face de variance minimale. Le contrat opérationnel est celui d’IG : un
encodeur et un transducteur pour toutes préparations et politiques adaptatives,
action avant observation, m états persistants, horloge externe, pas de graine
persistante extérieure. Les matrices ci-dessous décrivent une énergie limite ;
elles ne sont pas à elles seules des noyaux optimaux à q fini.

## QC.1 — Identité de défaut et stabilité

Soit W un espace euclidien, delta∈W non nul, N=||delta||². Soit L symétrique
avec0≤L≤Lambda I, où Lambda>0. Poser

    V=Lambda N−delta·Ldelta, V≥D≥0,
    ell0=Lambda−D/N>0, z=V−D≥0,
    ell=Lambda−V/N, r=(L−ell I)delta.

Définir E=delta·L†delta si delta∈ImL, et E=+infini sinon. Alors

    E−N/ell0 ≥ [z+||r||²/Lambda]/ell0².                 (QC.1)

Preuve : si E est finie, ell>0 et r∈ImL, r⊥delta. Le calcul exact donne

    E−N/ell = r·L†r/ell² ≥ ||r||²/(Lambda ell²).

D’autre part N/ell−N/ell0=z/(ell ell0). Comme0<ell≤ell0,
additionner donne QC.1. Lorsque E est infinie, l’inégalité vaut trivialement.
Aucune borne inférieure uniforme sur les valeurs propres positives n’est
requise ; les matrices singulières sont admises sous la condition d’image.

En particulier, E≤N/ell0+epsilon impose simultanément

    z≤ell0²epsilon, ||r||≤ell0 sqrt(Lambda epsilon).    (QC.2)

La quasi-atteinte scalaire exige donc variance presque minimale ET résidu
propre petit. Ce sont des conditions nécessaires ; aucune suffisance n’est
assertée sans maîtrise des petites valeurs propres.

## QC.2 — Une obstruction linéaire donne une constante explicite

Supposer qu’un vecteur fixe zeta∈W∩delta^perp, de norme carrée beta>0,
et des constantes kappa>0,a réelles vérifient, pour toutes les matrices
admissibles ayant une énergie finie,

    zeta·r ≥ kappa−a z.                                (QC.3)

Alors, avec b=Lambda beta,

    E ≥ N/ell0 + H(kappa,a,b)/ell0²,                   (QC.4)

    H=kappa²/b                         si a≤0 ou2a kappa≤b,
    H=kappa/a−b/(4a²)                 sinon.          (QC.5)

Dans les deux cas H>0. En effet, Cauchy–Schwarz et QC.3 impliquent
||r||²≥(kappa−a z)_+²/beta. Minimiser
z+(kappa−a z)_+²/b sur z≥0 donne QC.5. Dans la seconde branche,
z*=kappa/a−b/(2a²)>0 ; la valeur en z=kappa/a est plus grande. Dans la
première branche le minimum est en0. C’est une minimisation scalaire exacte.

Pour Phi=c²E/(2m), multiplier QC.1–QC.5 par c²/(2m). Le facteur Lambda=T
convient dans IG car M_B=Σ_e B_e1_e1_e^t est positif, L_B=TI−M_B positif
et les marges valent1. W=U∩eta^perp est invariant, comme établi dans SC.
Si kappa=0, aucune séparation stricte ne suit. Si beta=0, QC.3 avec kappa>0
ne peut pas valoir à z=0 sur une face non vide. Ces dégénérescences ne doivent
pas être masquées par une division.

## QC.3 — Certificat d’incidence suffisant

Dans IG, soit theta_j la fraction de la somme des degrés relaxés sur une
cellule de couche j. Poser alpha_j=−theta_j et beta_j=1−theta_j ; même
quand theta_j=0, garder beta_j=1 dans le polynôme ci-dessous. Pour chaque
cellule, S_e=Σ_(v∈e)delta_v appartient à Z−theta_j, donc

    g_e=(S_e−alpha_j)(S_e−beta_j)≥0.

Les sommes par couche Σ_(e∈E_j)B_e S_e valent0 et les masses sont fixées.
Par conséquent V−D=Σ_e B_e g_e, où D est le minorant entier AC.

Fixer un sommet v tel que S_e−beta_j soit un entier NON NÉGATIF pour toutes
les cellules centrales incidentes à v. Cette condition finie doit être
vérifiée, pas seulement supposée sur le support d’un candidat. Écrire
R_v=(M_Bdelta)_v et R0=Σ_j d_v^(j) beta_j, constant par les degrés. Si
u=S_e−beta_j≥0 est entier, u≤u(u+1)/2=g_e/2. Ainsi

    0≤R_v−R0≤z/2 pour TOUT B admissible.               (QC.6)

Poser kappa=(D/N)delta_v−R0 et a=1/2−delta_v/N. Le résidu vérifie

    r_v=(V/N)delta_v−R_v≥kappa−a z.

Prendre zeta la projection orthogonale du vecteur coordonnée e_v sur
W∩delta^perp. Comme r appartient à cet espace, zeta·r=r_v ; QC.2 s’applique
dès que kappa>0 et beta=||zeta||²>0. La version de signe opposé s’obtient
en remplaçant delta par−delta et le niveau supérieur par le niveau inférieur.
Cette condition suffisante fournit une obstruction vérifiable par incidences,
sans résoudre le minimum de l’énergie inverse et sans se limiter à sa face.

## QC.4 — Contrôle exact sur VO

Pour m5,T3,r2,q≡4mod9, reprendre le profil VO et v=état2 du mode A :

    N=20/9, D=94/81, ell0=223/90, c=9/25,
    R0=34/81, kappa=2/45, a=1/10.

Les sommes incidentes sont4/9,13/9 en couche1, et2/9,11/9,20/9 en couche2.
Les beta_j sont4/9 et2/9 ; QC.6 est applicable à toutes les cellules.
La projection sur U de e_v a norme carrée4/5. Eta a norme carrée90 et
coordonnée−2 en v ; delta⊥eta et delta_v=8/9. Donc

    beta=4/5−4/90−(8/9)²/(20/9)=2/5.

La première branche de QC.5 s’applique. On obtient sur TOUT P

    Phi≥324/27875 +108/31080625
       =361368/31080625 >324/27875.                    (QC.7)

Ce minorant est volontairement non optimal : VO donne la valeur exacte
11502/978125, strictement plus grande. QC.7 certifie déjà un écart positif
sans le témoin inverse optimal de VO.5. Les profils non minimaux ont le
minorant supérieur de VO.2 ; QC donne donc aussi une séparation stricte
pour la constante globale de cette classe, sous la récupération IG.

## Remarque sur la portée

L’identité inverse, Cauchy–Schwarz et la minimisation scalaire sont élémentaires.
L’intérêt interne est de contrôler le compromis entre quitter la face de
variance minimale et réparer la covariance. SC et VO restent les références
pour l’égalité qualitative et la constante optimale. Cette note ne prouve
aucune famille infinie de paramètres par elle-même et ne revendique ni
théorie nouvelle de matrices ni importance majeure.

## QC.5 — Forme réciproque et apport de la revue Claude

La revue Claude Opus5.5High propose une forme plus forte. Dans les notations
QC.1, poser rho=||r||² et E0=Lambda N−V−rho/Lambda. Alors

    E0 >= (Lambda N−V)²/(Lambda N) >= 0,
    E >= N²/E0, avec N²/0=+infini.                    (QC.8)

Preuve élémentaire : tester x=alpha(delta−r/Lambda). Comme
delta·Lr=rho et r·Lr<=Lambda rho, on a x·Lx<=alpha²E0. Optimiser alpha.
L'inégalité spectrale L²<=Lambda L donne rho<=N ell(Lambda−ell), donc
la première inégalité. Si E0=0, ell=0 et Ldelta=0 : l'énergie est infinie.
Si rho>0, r·Lr<Lambda rho : sinon Lr=Lambda r et
rho=delta·Lr=Lambda delta·r=0, contradiction. L'inégalité finie QC.8 est
donc stricte lorsque rho>0, et exacte lorsque rho=0.

Cette dernière observation corrige la discussion d'égalité de la réponse
brute : son cas prétendu inversible avec rho>0 et Lr=Lambda r est impossible.
L'appellation « Gauss–Radau » de cette borne précise n'est pas retenue faute
d'audit primaire. La preuve par vecteur test suffit et n'est pas revendiquée
comme un outil nouveau.

Dans le polytope d'IG, Psi(B)=z+rho/T est convexe. Si mu<=min Psi,

    Phi(B,delta)>=c²N²/[2m(TN−D−mu)].                 (QC.9)

Le dénominateur est non négatif ; zéro se lit +infini. Sur un polytope
compact, min Psi>0 équivaut à l'absence de solution propre sur la face
V=D. La quasi-atteinte Phi<=(1+eta)AC impose
Psi<=(TN−D)eta/(1+eta). Il s'agit d'une condition nécessaire.

Pour VO, agréger les six catégories de tailles (2,1,2,6,2,2). Toutes les
masses d'orbites dépendent de cinq variables non négatives y,a2,a3,b2,b3,
comme détaillé dans la réponse Claude brute et reconstruit indépendamment
par `experiments/round20/audit_claude.py`. On a z=2y+2a3+2b2+6b3. En zéro,
les sommes par catégorie du résidu de signe opposé sont

    (13/45,−2/45,−11/45,−11/45,9/45,2/45).

La somme Q des carrés divisés par les tailles vaut127/1215. La fonction
convexe z+Q/3 a pour gradient en zéro

    (82/45,22/81,988/405,848/405,2464/405),

entièrement positif. Son hyperplan tangent minore donc Psi sur tout le
polytope, même pour les poids non symétriques (Cauchy–Schwarz par classes).
Ainsi mu=127/3645 est admissible et

    Phi >= 5832/498575 > 324/27875.                    (QC.10)

Ce n'est pas la constante optimale VO. Les identités affines, le gradient
et QC.10 ont été recalculés en Fraction, sans importer les tables de Claude.
La réponse brute est préservée, y compris ses imprécisions ; le présent
énoncé corrigé est celui utilisé dans le registre.
