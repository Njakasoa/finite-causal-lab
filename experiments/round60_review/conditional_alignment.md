# Critère conditionnel de rectangle à tout horizon

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seulement, m états persistants, temps externe, aucune graine
persistante gratuite. Fixer m,T,r avant q→∞ dans une classe CP. Les masses
limites ne sont pas des noyaux opérationnels à q fini ; toutes les marges
restent séparées par couche.

Dans l'ordre A:(L0,L1,H0,H1),B:(L0,L1,H0,H1), poser

    y=h2−h0−h6+h4,
    Y=h3−h1−h7+h5=y−x+u+z−w.

H0 est y=0 ; H1 est Y=0. Les deux formes annulent les constantes modales
et l'indicatrice haute commune. Le complément global des marques les
échange à un signe près ; sa réalisation CP n'est pas automatique.

## 1. Rectangle serré suffisant

Soit q_ε=e_(A,Hε)−e_(A,Lε)+e_(B,Lε)−e_(B,Hε), ε∈{0,1}.
Alors q_0·h=y et q_1·h=Y. Choisir un groupe G et un type P∈{L,H},
p=e_(G,P1)−e_(G,P0). Son contraste est a=p·h.

Supposer que c,c+p,c+q_ε,c+p+q_ε sont quatre colonnes autorisées d'UNE
même couche, toutes serrées pour UN minorant λ du carré des sommes.
Elles satisfont la relation de marges

    c+(c+p+q_ε)=(c+p)+(c+q_ε).

En retranchant les quatre égalités de coût réduit nul, les termes de λ
disparaissent. Si s=c·h et d=q_ε·h, il reste

    s²+(s+a+d)²−(s+a)²−(s+d)²=2ad=0.

Si a>0, alors y=0 pour ε=0, ou Y=0 pour ε=1. Un contraste simplement
non négatif ne suffit pas : lorsque a=0, cette identité ne force pas d.
La stationnarité n'est pas nécessaire pour cette implication locale.

Les quatre colonnes utilisables dans une face optimale sont serrées par
complémentarité ; cette condition suffit donc aussi. La réciproque n'est
pas utilisée : des colonnes serrées peuvent être inutilisables sur les
marges considérées. Aucune masse positive sur chacun des quatre coins
n'est exigée par le lemme.

## 2. Insertion dans l'ensemble complet des colonnes

Lorsque G possède au moins deux modes et l'autre groupe F au moins un,
prendre trois modes distincts G,G,F. Pour un type pivot P, les quatre
triples de catégories sont

    (P0,Lε,Hε), (P1,Lε,Hε),
    (P0,Hε,Lε), (P1,Hε,Lε),

les deux premières coordonnées appartenant à G, la troisième à F.
Ajouter le même arrière-plan sur les T−3autres modes. Le cœur contient
s_P=1 haut si P=L, et s_P=2 si P=H. Un arrière-plan existe pour une
couche j dès que0≤j−s_P≤T−3, quand toutes les catégories sont présentes.
Si G=A, la direction d est y ouY ; si G=B, elle vaut−y ou−Y.
Le signe ne change pas la conclusion d=0.

Avec huit catégories canoniques présentes,1≤k≤T−2. En effet k=0 impose
fH=0 ; k=T−1 donne a(q)=Tlq, donc d*_L=q et fL=0. Ces deux cas
contredisent la présence des deux catégories de chaque type. Donc T≥3,
un groupe possède au moins deux modes, les cœurs bas s_P=1 s'insèrent
en couche k et les cœurs hauts s_P=2 en couche k+1.

Cela prouve seulement que ces rectangles sont autorisés dans le polytope
complet. Cela NE PROUVE PAS qu'un rectangle est serré au potentiel
énergétique optimal. Cette dernière obligation reste entièrement ouverte.

## 3. Les conditions de transport seules sont insuffisantes

CT29§4, `proofs/canonical_two_group_rationality.md`, expose exactement
une arête de transport sur les vraies marges CP m9,T3,r4,q6mod10,
avec huit catégories présentes, au potentiel de contrastes

    (x,y,z,u,w)=(4,−1/2,1,2,3).

Les quatre contrastes internes sont positifs, mais y=−1/2 etY=−9/2.
Diviser le potentiel par8 et le minorant par64 conserve la même face
strictement exposée. Alors

    (x,z,u,w)=(1/2,1/8,1/4,3/8), y=−1/16,Y=−9/16.

Ce potentiel respecte même les bornes numériques CO.2,0<g≤1/(T−1).
La projection dans W conserve ces contrastes et ces deux offsets, et
ajuste seulement le minorant par les constantes de couche usuelles.
Exposition, marges CP positives, monotonie et borne CO.2 ne forcent donc
pas H0∪H1. Ce n'est PAS un contre-exemple énergétique : le même profil
possède l'optimum scalaire certifié h=(10/27)δ de CT29§4.

Au potentiel fixé redimensionné, on peut même exclure toute complétion
énergétiquement optimale de cette face. Ses sept colonnes serrées ont
rang6, donc leurs masses forment un segment de paramètre[−1/5,1/5].
La différence conditionnelle AL R1−R0 en couche1 vaut, aux extrémités,
−151/512et−157/512. Elle est affine sur le segment et donc au plus
−151/512. En couche2, l'échange de CO§2 donne R1−R0≤0 par optimalité
du transport.
Mais x=1/2 exigerait

    0=(4/5)(R1−R0)_1+(1/5)(R1−R0)_2≤−151/640.

Contradiction, extrémités comprises. Le défaut151/640 porte sur cette
équation au potentiel fixé, pas sur tous les potentiels hors des deux
plans. Le calcul autonome est conservé dans `check_scaled_stationarity.py` ;
le détail root est `experiments/round60/exposure_stationarity.md`.
Une complétion non invariante n'échappe pas à l'argument : le moyennage
par les symétries du potentiel conserve marges, coût et stationnarité.
Ses masses orbitales appartiendraient au même segment et CO.1 imposerait
la même équation impossible.
