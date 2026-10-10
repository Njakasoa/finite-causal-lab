# Monotonie globale de la borne arithmétique en la norme

Boucle27, preuve analytique GN. Contrat et quantificateurs d’IG/UR/AC :
m,T,r fixés, T≥3, classe CP de q ; toutes préparations et politiques,
action avant observation, m états persistants, horloge externe et aucune
graine persistante extérieure. Aucune nouveauté historique ni compilation.

Soit N0 la norme minimale UR, D la correction arithmétique AC et

    g(N)=N²/(TN−D).

**GN.** Si N0>0, TN0>2D. Ainsi g est strictement croissante pour N≥N0,
et le minimum global d’énergie satisfait

    E_global≥g(N0).

Tout profil non minimal satisfait E≥g(N0+2). Un concurrent d’énergie
strictement inférieure à g(N0+2) exclut donc tous ces profils, sans
énumération de noyaux. Ce critère est suffisant, pas nécessaire.

Preuve. Le profil d’arrondi équilibré de UR possède norme N0 et projection
intertype de norme W0≤N0. Pour B0 uniforme, UR.3–4 donne

    V_B0=TN0−delta' L_B0 delta=N0−alpha W0.

AC impose D≤V_B0. On a alpha≥−1/(T−1), donc
D≤TN0/(T−1). Si T>3, cela est strictement inférieur à TN0/2. Si T=3
et h>0, beta(1−beta)>0 impose alpha>−1/2, donc D<3N0/2. Si h=0,
AF donne fL=fH=f,Tf entier : toutes les fractions de couches AC sont
nulles et D=0. Ces cas prouvent TN0>2D.
La dérivée de g est N(TN−2D)/(TN−D)²>0 sur N≥N0. L’identité entière
BP N−N0=Σn(n−1) montre que la norme suivante est au moins N0+2.

Plus généralement, les seules normes compétitives sont N=N0+2j, j≥0,
satisfaisant g(N)≤E_upper pour tout concurrent certifié E_upper. Tester
cette condition requiert seulement des rationnels. On obtient un rayon
au moins aussi bon que N≤T E_upper, et strictement meilleur si D>0.
Cela ne prouve pas que j=0 suffit toujours. T=2 est exclu de ce lemme.


Conséquence pour les optima entiers. Dès qu’un concurrent vérifie
E_upper<g(N0+2), tous les calendriers entiers optimaux ont, pour q assez
grand dans la classe, leurs degrés de couche parmi les deux voisins de d*.
Si cela échouait sur une suite q→∞, ES donnerait des profils bornés ; une
sous-suite aurait un même profil de norme≥N0+2, puis une limite de tenseurs.
Le liminf IG serait au moins c²g(N0+2)/(2m), tandis que le concurrent
CP/IG impose un limsup au plus c²E_upper/(2m), contradiction. Ce seuil
est existentiel et n’est pas le seuil CP de construction d’une graine.
Le même argument vaut dans tout régime où un écart strict uniforme entre
les normes N0 et N≥N0+2 a été prouvé, notamment les couches extrêmes GM-ext.
