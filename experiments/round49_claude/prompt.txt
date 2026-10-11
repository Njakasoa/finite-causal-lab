# Revue mathématique49 — support extrême

Claude Opus5.5High, effort high. Aucun outil ni accès aux fichiers. Aucun délai maximal demandé pour la revue. Fournir des dérivations manuelles, jamais de fausses affirmations d'exécution. Aucun document du dépôt ne sera joint : ce prompt contient le problème à examiner.

Objectif : exclure ou résoudre le support doux extrême twoA (prix2λ), triangle haut, motif1000/P10. Deux signes s=±1. Un autre agent traite p10 bas/s−, root traite p01 : rester sur le support extrême. Chercher une contradiction signée générale ou une obstruction exacte à un critère précis, pas une reformulation sans conclusion.

Acquis spécifiques au support extrême : toute stationnarité physique imposeλ<1/4. ST exclutν≤λ. Reste0<λ<1/4 etλ<ν<1. Aucune positivité universelle du déterminant projeté n'est acquise. La rationalité quand les deux moyennes sont hors(1,2) est démontrée ; un régime nouveau doit avoir au moins une moyenne centrale. Ne pas transférer les certificats d'autres supports.

CONTRAT : action avant observation, encodeur/transducteur commun pour toutes préparations et politiques, m états persistants, label seulement initial, horloge externe, pas de grainepersistantegratuite. Les équations concernent un programme limite IG, pas un noyau fini optimal. T3,k1,l=m−r, c=2l−r>0,h=2r−l>0. Entiersl,r,a,b,s±1. Les huit populations(l−a,a,r−b,b,l−a+s,a−s,r−b−s,b+s) sont strictement positives. Poser
 α=a/l,ρ=b/r,αS=(a−s)/l,ρS=(b+s)/r,
 f=(a−s/3)/l,g=(b+s/3)/r,
 μ1=2f+g,μ2=f+2g,t1=c/3,t2=h/3.

POTENTIELS : v=(x,y,z,u,w), huit valeurs brutes(0,x,y,y+z,0,u,0,w).
Branche dure1000/P10 : x=w=X>max(z,u)>0,
 λ=z/X,ν=u/X dans(0,1),λ≠ν,y=X(1−λν).
Deux ordres sont permis. Contraintes nécessaires ST : X,z,u≤1/2,
 u≥1/2−z−c(X−z)/(3l),
 X≥1/2−X+h(X−z)/(3r).
Ne déduis aucune exposition globale des seules rangées de stationnarité.

SUPPORT DUR, masses normalisées par t1 : cubes100,010,001,011 de masses
 2−2ρ−2αS+θ, 2ρ−θ, 2αS−θ, θ.
Lignes10,20,01,11 de masses
 1−ρS−η, η, ρS−v0+θ+η, v0−θ−η,
avec v0=3μ1−3. Toutes≥0,massesnullesadmises. Les paramètres libres sontθ,η.

SUPPORT DOUX EXTRÊME twoA, triangle haut, masses normalisées par t2 :
 cube110 : 2−2ρS ; cube101 : 2−2α ; cube011 : 4−4ρ ;
 cube111 : −6+2α+4ρ+2ρS ; ligne20 : 1−αS ; ligne21 : αS.
Toutes≥0. Solution unique des marges, rang6, aucun paramètre libre doux. Sous-supports contenus et masses nulles admis. Collisions avec des colonnes supplémentaires distinctes.

MODÈLE PHYSIQUE EXACT, sans ambiguïté de normalisation :
Catégories0..7 et vecteurs
 e0=e4=e6=(0,0,0,0,0), e1=(1,0,0,0,0), e2=(0,1,0,0,0),
 e3=(0,1,1,0,0), e5=(0,0,0,1,0), e7=(0,0,0,0,1).
Pour un triplet(i,j,k),B=Σdes3paires(e_i−e_j)(e_i−e_j)ᵀ, répétitionscomprises.
Durs :cube100→(1,2,4),010→(0,3,4),001→(0,2,5),011→(0,3,5) ;
 ligne10→(1,0,6),20→(1,1,6),01→(0,0,7),11→(1,0,7).
Doux :cube110→(3,1,6),101→(3,0,7),011→(2,1,7),111→(3,1,7) ; ligne20→(3,3,4),21→(3,3,5).
Poser v0vec=(a,r,b,−(a−s),−(b+s)) (sa composante y est BIEN r),
 w0vec=(−2α,2,2ρ,−αS,ρS),
 M(θ,η)=t1Σmassesdures B+t2Σmassesdouces B−2/(l+r)v0vec v0vecᵀ−2(l+r)/9 w0vec w0vecᵀ,
 b5=(2a(1−f),−2s/3,2b(1−g),(a−s)(1−f),(b+s)(1−g)).
StationnaritécomplèteM(θ,η)v=b5, toutesmasses≥0, formesdebrancheetST. PSD deM se justifie au vrai couplage ; ne présume pasPD.

IDENTITÉ CRITIQUE SANS DIVISION, déjà démontrée :
Pν(X,Z)=(X,X−νZ,Z,νX,X), M=M0+θMt+ηMe,
PνᵀMtPν=PνᵀMePν=0. K=PνᵀM0Pν,d=Pνᵀb5,D=detK,
(NX,NZ)=adj(K)d,N=d0NX+d1NZ,R=M0Pν(NX,NZ)−b5D.
Cν=N′D−ND′=2(NZ Ry−NX Ru).
Toute stationnarité imposeD(X,Z)=(NX,NZ) etCν=0, mêmeD=0 : l'adjugée impose alorsNX=NZ=R=0. NZ>0 n'est pas nécessaire pour une contradictionCν>0.

Pour les polynômes normalisés : p=1/l,q=1/r,T=p+q,Mhat=9pqT M,bhat=3pq b,τ=3T(2q−p). AlorsD(X,Z)=3T(NX,NZ), tandis queCν=0 demeure inchangé. ST donneν≥T(1−λ)/(3q). Avecλ<1/4,ν>T/(4q)>3/8 puisque2p>q.

La direction de masseθ estt1Bθ, Bθv=(w−y,−x,−u,−z,x), celleη estt1Bη, Bηv=(w−2x,0,0,0,x). Au candidat,t1NXθ=Ry ett1NXη=−Ry−Rw ; ne pas diviser parNX sans justification. La somme physique positive avant les deux corrections de rang1 ne prouve pasM>0.

Livrable : exploiterλ<1/4, les masses douces particulières et la stationnarité. TraiterD=0 et les masses nulles. Exposer explicitement les nouvelles identités et leurs signes, étiqueter les calculs manuels non contrôlés. Aucun calcul exécuté allégué, pas de grande grille, pas de nouveauté historique affirmée.
