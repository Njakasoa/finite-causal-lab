# Problème analytique autonome : circuits mixtes et sous-gradient de populations

Règle de sortie : aucun outil n’est disponible. Rends uniquement un rapport
mathématique final en français, au plus 4 000 mots. Pas de code, faux appels
d’outils ou exécutions imaginées. Délai maximal une heure. Cherche une preuve
structurelle, une obstruction ciblée ou une identité utile. Énonce chaque
lacune ; ne revendique ni nouveauté ni percée majeure.

Ce problème contient des équations internes d’un laboratoire mathématique.
Aucun autre document du dépôt ne sera joint à cette consultation.

## Contrat et question

IG/CP/PB, T=3, un encodeur/transducteur commun à toutes les préparations et
politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe, aucune graine persistante gratuite.
Fixer m,T,r et une classe CP avant la limite de taille. Nous étudions les
couplages limites, pas une optimalité à taille finie. Les masses nulles et
matrices énergétiques singulières doivent être conservées.

Deux modes identiques A et un singleton S portent huit catégories dans
l’ordre AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1. Les populations entières sont
(l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s), toutes positives,
s∈{−1,+1}, c=2l−r>0,h=2r−l>0.
p=1/l,q=1/r, α=a0/l, ρ=b0/r, αS=α−sp, ρS=ρ+sq, S0=p+q.
CP demande un entier Q avec
2cQ≡2r+3a0−s (mod3l), cQ≡r+3b0+s (mod3r).
Une relaxation réelle doit être signalée comme telle.

Les potentiels sont X*(0,1,η,η+a,0,b,0,t), avec X>0,0<a,b<1,t>0.
Hard1000 strict, exactement une paire dure utilisable (eh,lh), sept
colonnes douces tendues pour le même dual. La fibre douce(J,K) et paire
(ε,L) imposent K=1−lh,
t=(2lh−1)(J−eh+ab−εa−Lb), η=eh+lh*t−ab.
Les deux angles a,b sont indépendants ; ne pas poser a=b.

Les contrastes physiques satisfont X,aX,bX,tX≤1/2. Les masses de cellules
peuvent être nulles. Le contenu du support ci-dessous est nécessaire au
point-selle global : les colonnes cube extérieures ont un coût réduit
strictement positif ; sur a=b, une huitième ligne peut apparaître seulement
pour certaines paires, donnant une branche double déjà exclue séparément.
Ne transfère aucune égalité à un sous-support qui n’a plus les sept colonnes
tendues. Cherche une nouvelle conséquence pour les 30 cartes ci-dessous,
surtout une conséquence de l’inégalité globale PB donnée plus bas.

## Cellules, coûts et marges

Chaque couche a huit cubes(i,j,k)∈{0,1}³ et six lignes(n,L),n=0,1,2.
Couche dure1 : cube utilise AL_i,AH_j,SL_k ; ligne utilise 2 AL dont n
marqués, et SH_L. Sommes normalisées : η+i+j*a+k*b, et n+L*t.
Couche douce2 : cube utilise AH_i,AL_j,SH_k ; ligne utilise 2 AH dont n
marqués, et SL_L. Sommes : η+i*a+j+k*t, et 2η+n*a+L*b.

Les colonnes à six coordonnées sont, dans chaque couche,
hard cube=(1,0,i,j,0,k), hard line=(0,1,n,0,L,0),
soft cube=(1,0,j,k,0,i), soft line=(0,1,0,0,L,n).
Les sept masses h_e et sept masses v_e sont non négatives et imposent
Σh_e col1(e)=(2,1,4α,2ρ,ρS,2αS),
Σv_e col2(e)=(2,1,2α,2ρS,αS,4ρ).
Elles ont chacune une dimension libre ; aucune positivité stricte des masses.

Le support dur contient cube100,010,001,011 et les lignes
(eh,lh),(eh+1,lh),(other,1−lh).
other=2eh si eh=lh ; sinon other=1 si t<1, other=2lh si t>1.
Les supports doux sont énumérés en fin de prompt. Les deux duals inférieurs
μ_j ont six prix λ_j, définis par col_j(e)·λ_j=cost_j(e) sur les sept
colonnes ; cost est le carré des sommes normalisées ci-dessus. Toutes les
14 inégalités col_j(e)·λ_j≤cost_j(e) doivent tenir. Les circuits garantissent
la cohérence de ces égalités, de rang6. Les prix de marque sont
hard : Δμ_AL=λ1,2, Δμ_AH=λ1,3, Δμ_SH=λ1,4, Δμ_SL=λ1,5 ;
soft : Δμ_AL=λ2,2, Δμ_SH=λ2,3, Δμ_SL=λ2,4, Δμ_AH=λ2,5.
Les indices après la virgule commencent à0.

## Stationnarité énergétique complète

Pour v=(x,y,z,u,w), les formes dures sont y+i*x+j*z+k*u, n*x+L*w ;
les formes douces sont y+i*z+j*x+k*w, 2y+n*z+L*u.
Poser U=qαx+py+pρz−qαS*u−pρS*w,
W=−2αx+2y+2ρz−αS*u+ρS*w.
F(v)=27S0[2qαx²+2p(1−ρ)y²+2pρ(y+z)²+qαS*u²+pρS*w²]
−3S0[(2q−p)Σh_e form_h(v)²+(2p−q)Σv_e form_s(v)²]
−18U²−2S0²W².
M=Hessian(F)/2 ; M peut être singulière.
Charge C=(6qα(1−α)+2spqα, −2spq,
6pρ(1−ρ)−2spqρ, qαS[3(1−α)+sp], pρS[3(1−ρ)−sq]).
Les cinq équations sont X*M*V=3S0*C avec V=(1,η,a,b,t).

À masses libres annulées aux ancres θ=hard cube011, φ=soft ligne supérieure
(ε+1,L), écrire rvec=M0*V, A=V·rvec, B=C·V.
B>0 uniformément pour les populations physiques ; à stationnarité A>0 et
X=3S0*B/A. Les deux compatibilités angulaires sont
Ga=2 B_a A−B A_a=0, Gb=2 B_b A−B A_b=0.
Les quatorze signes de masses reconstruits restent requis : Ga=Gb=0
seuls ne donnent pas un couplage physique.

## Inégalité globale supplémentaire PB : piste à vérifier et exploiter

La convexité en populations et la permutation d’un mode A avec S donnent
s(D_S−D_A)≥0, où e=(1,−1,−1,1), D_G=e·G_G,
G_G,cat=2δ_cat potential_G,cat−3potential_G,cat²+Σ_j u_type,j μ_G,cat,j.
Ici fL=α−sp/3,fH=ρ+sq/3,δ0=−f,δ1=1−f, et
uL1=2(2q−p)/(3q),uL2=(2p−q)/(3q),
uH1=(2q−p)/(3p),uH2=2(2p−q)/(3p).
Chaque paire de pentes somme à1 et est strictement positive.

ATTENTION JAUGES : le représentant brut (0,1,η,η+a;0,b,0,t) sert aux
variations des transports ; il ne satisfait pas les jauges physiques.
Avant tout sous-gradient énergétique, restaurer les potentiels centrés.
Poser m0=l+r,
dA=(lα+rη+rρa)/m0, dS=(lαS*b+rρS*t)/m0,
τ=(2η+2ρa+ρS*t−2dA−dS)/(3l).
Les potentiels PHYSIQUES normalisés sont
A=(−dA+τr,1−dA+τr,η−dA−τl,η+a−dA−τl),
S=(−dS+τr,b−dS+τr,−dS−τl,t−dS−τl).
Cette opération centre chaque mode puis supprime la projection sur le
contraste commun de types z_type=(−r en bas,l en haut). Vérifie cette
restauration et toute conséquence ; aucun sous-gradient ne doit être
calculé sur le représentant brut sans justification d’invariance.

Les sommes de cellules passent de raw à raw+γ_j avec
γ_1=−2dA−dS+τ(2r−l), γ_2=−2dA−dS−τ(2l−r).
Le dual du carré physique s’obtient à partir du dual brut en ajoutant
2γ_j fois la forme linéaire raw et un prix constant de somme γ_j².
Ses incréments de marque sont donc ceux de λraw augmentés de
2γ_j fois les quatre contrastes (1,a,b,t), respectivement. Le terme
quadratique −3h² du sous-gradient doit lui aussi utiliser h physique.

Une dérivation NAÏVE sur le représentant brut (probablement incomplète)
propose D_S−D_A = 2X*P + X²*Rraw,
P=(1−fL)(1−b)−η+(1−fH)(t−a),
Z=1−b²+t²−2aη−a²,
Rraw=−3Z+uL1(λ1,2−λ1,5)+uH1(λ1,4−λ1,3)
        +uL2(λ2,2−λ2,4)+uH2(λ2,3−λ2,5).
Les λraw sont normalisés par X². Après restauration des jauges,
une correction candidate à vérifier est
Rphys−Rraw = 2(dA−dS)[1−a−2t+2b]
+ (4τm0²/3)[−(1−b)/l+(t−a)/r].
La partie linéaire P semble invariante sous ces trois décalages, à vérifier.
À stationnarité, avec le Rphys CORRECT et Rnum=3pqRphys, la condition
serait s[2pq*P*A+S0*B*Rnum]≥0. Vérifie chaque signe et facteur. Cette condition
est globale et contient les duals ; il serait faux de la remplacer par le
seul ordre des contrastes. Un vrai optimum connu peut avoir X=bX et aX=tX,
avec résidus de signe opposé dans les deux couches.

QUESTION : d’abord dérive proprement la contrainte PB avec les potentiels
physiques centrés (et dis si la correction candidate est exacte). Puis
cette condition PB, jointe à la stationnarité et aux signes des
masses, exclut-elle une sous-famille restante ? Trouve de préférence une
factorisation/combinaison positive qui fonctionne pour tous l,r entiers,
ou une identité réduisant la difficulté. Si elle est automatiquement
impliquée par d’autres contraintes, prouve-le. Sinon indique exactement
l’obligation non résolue, sans convertir une recherche finie en théorème.

## Cartes douces restantes (numéros seulement identifiants)

48: hard(eh,lh,ordre)=(0, 0, 0), fibre=(0, 1), paire=(1, 1), ordre=free; cube001; cube010; cube100; cube101; line11; line20; line21.

49: hard(eh,lh,ordre)=(0, 0, 0), fibre=(0, 1), paire=(1, 1), ordre=free; cube001; cube010; cube011; cube101; line11; line20; line21.

51: hard(eh,lh,ordre)=(0, 0, 0), fibre=(0, 1), paire=(0, 1), ordre=a_le_b; cube001; cube010; cube011; cube101; line01; line11; line20.

109: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(0, 1), ordre=a_le_b; cube010; cube100; cube101; cube110; line01; line11; line20.

110: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(0, 1), ordre=a_le_b; cube010; cube011; cube101; cube110; line01; line11; line20.

111: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(1, 0), ordre=a_le_b; cube010; cube100; cube101; cube110; line01; line10; line20.

112: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(1, 0), ordre=a_le_b; cube010; cube011; cube101; cube110; line01; line10; line20.

113: hard(eh,lh,ordre)=(0, 1, -1), fibre=(0, 0), paire=(0, 0), ordre=free; cube000; cube001; cube010; cube100; line00; line01; line10.

126: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(1, 0), ordre=b_le_a; cube010; cube100; cube101; cube110; line10; line11; line20.

127: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(1, 0), ordre=b_le_a; cube010; cube011; cube101; cube110; line10; line11; line20.

128: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(0, 1), ordre=b_le_a; cube010; cube100; cube101; cube110; line01; line10; line11.

129: hard(eh,lh,ordre)=(0, 1, -1), fibre=(1, 0), paire=(0, 1), ordre=b_le_a; cube010; cube011; cube101; cube110; line01; line10; line11.

144: hard(eh,lh,ordre)=(0, 1, 1), fibre=(1, 0), paire=(0, 0), ordre=free; cube001; cube010; cube100; cube110; line00; line01; line10.

145: hard(eh,lh,ordre)=(0, 1, 1), fibre=(1, 0), paire=(0, 0), ordre=free; cube001; cube010; cube011; cube110; line00; line01; line10.

161: hard(eh,lh,ordre)=(1, 0, -1), fibre=(1, 1), paire=(1, 1), ordre=free; cube011; cube101; cube110; cube111; line11; line20; line21.

162: hard(eh,lh,ordre)=(1, 0, -1), fibre=(1, 1), paire=(0, 1), ordre=a_le_b; cube011; cube101; cube110; cube111; line01; line11; line20.

164: hard(eh,lh,ordre)=(1, 0, -1), fibre=(0, 1), paire=(0, 0), ordre=free; cube001; cube010; cube100; cube101; line00; line01; line10.

165: hard(eh,lh,ordre)=(1, 0, -1), fibre=(0, 1), paire=(0, 0), ordre=free; cube001; cube010; cube011; cube101; line00; line01; line10.

188: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(1, 1), ordre=free; cube001; cube100; cube101; cube110; line11; line20; line21.

189: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(1, 1), ordre=free; cube001; cube011; cube101; cube110; line11; line20; line21.

190: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(0, 1), ordre=a_le_b; cube001; cube100; cube101; cube110; line01; line11; line20.

191: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(0, 1), ordre=a_le_b; cube001; cube011; cube101; cube110; line01; line11; line20.

192: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(1, 0), ordre=a_le_b; cube001; cube100; cube101; cube110; line01; line10; line20.

193: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(1, 0), ordre=a_le_b; cube001; cube011; cube101; cube110; line01; line10; line20.

206: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(1, 0), ordre=b_le_a; cube001; cube100; cube101; cube110; line10; line11; line20.

207: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(1, 0), ordre=b_le_a; cube001; cube011; cube101; cube110; line10; line11; line20.

208: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(0, 1), ordre=b_le_a; cube001; cube100; cube101; cube110; line01; line10; line11.

209: hard(eh,lh,ordre)=(1, 0, 1), fibre=(0, 1), paire=(0, 1), ordre=b_le_a; cube001; cube011; cube101; cube110; line01; line10; line11.

216: hard(eh,lh,ordre)=(1, 1, 0), fibre=(1, 0), paire=(0, 0), ordre=free; cube010; cube100; cube101; cube110; line00; line01; line10.

217: hard(eh,lh,ordre)=(1, 1, 0), fibre=(1, 0), paire=(0, 0), ordre=free; cube010; cube011; cube101; cube110; line00; line01; line10.

Les quatre identifiants113,161,164,165 sont compatibles avec H0:η=0 ou
H1:η=1−b−a+t, sans réalisation ni optimalité prouvée. Les26 autres ne le
sont pas dans leur domaine. Aucun de ces états documentaires n’est à
transformer en résultat mathématique sans preuve.
