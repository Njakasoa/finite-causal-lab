# PB79 — contrelecture historique avant la réponse terminale

Statut : lecture analytique et documentaire, sans nouveau calcul. Le prompt
74 a été lu, ainsi que PB75 et la preuve globale PB28. Aucune sortie,
partielle ou terminale, de la consultation79 n'a été consultée. Attente du
signal explicite de la racine avant sa lecture. Aucun fichier gelé≤78
n'est modifié ; aucun nouvel appel Claude ou contact n'est effectué ici.

## Contrat conservé

IG/CP/PB : un encodeur et un transducteur communs à toutes préparations et
politiques adaptatives ; action avant observation ; label accessible
initialement seulement ; m états persistants ; horloge extérieure ; aucune
graine persistante gratuite. Fixer m,T,r et une classe CP avant la limite.
Les transports sont des couplages limites ; aucun optimum à quotient fini
n'est déduit. Le prompt spécialisé fixe T=3,k=1,A2/S1,huit populations
entières positives,c,h>0,hard1000strict,une paire dure,sept colonnes douces
tendues pour le même dual. Masses nulles, singularités et a,b indépendants
doivent être conservés.

## Ce qui était déjà établi avant79

| Question du prompt74 | Résultat historique disponible |
|---|---|
| Pourquoi une inégalité PB globale ? | PB28, convexité en populations à charges fixes, homogénéité et invariance par permutation des modes. |
| Peut-on atteindre le profil canonique minimal globalement ? | PB28, mélange rationnel, dilation, équilibrage BR et retour exact ; existence d'un optimum canonique, pas unicité de tous les profils. |
| La correction physique proposée est-elle exacte ? | Note74 : identités exactes sur60contextes signés, sans exclusion. PB75 les reconstruit indépendamment. |
| Quel est le bon signe PB ? | PB75 : s(D_S−D_A)≥0, avec dual inférieur du carré PHYSIQUE. |
| Est-elle indépendante de KKT ? | PB75/FCL-251 : non, après stationnarité complète, masses non négatives et tous les coûts réduits valides ; identité avec résidu explicite hors stationnarité. |
| Une exclusion supplémentaire en résulte-t-elle ? | PB75 : aucune. Une expression PB peut servir de séparateur sur une relaxation, mais sa redondance au point-selle ne ferme aucune carte. |

PB75 a archivé un contrôle polynomial rationnel sur47contextes signés,
28étiquettes, ainsi qu'un compagnon primaire sur1316représentations
orbitales. Ce sont les contrôles historiques ; aucun des47contextes n'est
recalculé ici. Le prompt74 contient30cartes et un état documentaire plus
ancien, distinct de cette liste47.

## Sous-gradient et sens de la permutation

Fixer δ=(−fL,1−fL,−fH,1−fH) et e=(1,−1,−1,1). On a δ·e=0,
nS=nA+s e. Échanger les modes A1 et S permute populations et transport
sans changer δ,fL,fH,les types,les deux couches ni leurs marges.

Avec μ dual inférieur du carré physique et des colonnes tendues pour ce
même μ,

    G_(t,c)=2δ_c h_(t,c)−3h_(t,c)²+Σ_j u_type(c),j μ_(t,c),j.

La dualité faible donne une minorante affine de Fhat en populations,
tangente au point-selle. Par invariance Fhat(πn)=Fhat(n), donc
Σ(πn−n)G≤0. Or cette somme vaut s(D_A−D_S), d'où le signe correct.
Il s'agit de convexité des populations à charges FIXES, pas d'une
modification des fréquences ni d'une convexité en contraste seulement.

La décomposition PB75, avec d_c=hS,c−hA,c et
R_(t,c)=n_(t,c)δ_c−3n_(t,c)h_(t,c)+Σ_(e:e_t=c)β_eΣ h_e, est

    s(D_S−D_A)=Q_(πβ)(πh−h)+Σ_e (πβ)_e r_e(h,μ)
                +2Σ_c(R_S,c−R_A,c)d_c.

Elle se dérive par expansion quadratique et complémentarité ; aucun
inverse énergétique n'intervient. À stationnarité complète, les deux
premiers termes sont non négatifs. La version coercive est

    s(D_S−D_A)≥Σ_c(nA,c+nS,c)d_c²
      ≥[(2l−2a0+s)(2a0−s)/(2l)] X²(1−b)²>0

pour huit populations positives,X>0,0<b<1. Cette stricte positivité ne
constitue pas une nouvelle exclusion. Hors stationnarité, le terme en R
ne peut pas être supprimé.

## Corrections de jauges et de portage74

Le représentant raw A=(0,1,η,η+a),S=(0,b,0,t) décrit les contrastes.
Il n'est pas généralement le potentiel stationnaire physique. Après
soustraction des moyennes dA,dS, on enlève la projection sur
ξ=(−r,−r,l,l) commune aux modes. Sa norme pondérée est3lr(l+r) et le
coefficient est exactement

    τ=(2η+2ρa+ρS t−2dA−dS)/(3l).

On retrouve donc les potentiels physiques du prompt, avec +τr en bas et
−τl en haut. Ce recentrage n'est pas une invariance plate universelle
de PB.3. Les carrés et les duals doivent être transformés ensemble :
pour une couche, raw devient raw+γ_j, et son prix reçoit2γ_j raw+γ_j².
Ainsi TOUS les coûts réduits restent inchangés, y compris hors support.
La partie linéaire P est invariante parce que la différence S−A ne reçoit
qu'une constante commune et δ·e=0. La partie quadratique ne l'est pas :

    Rphys−Rraw=2(dA−dS)(1−a−2t+2b)
      +(4τ(l+r)²/3)[−(1−b)/l+(t−a)/r].

Cette correction était déjà exactement contrôlée74 puis75. Le témoin74
non stationnaire48− donne une correction−23893/258048 ; il ne constitue
ni un optimum ni un contre-exemple aux conclusions PB.

Le portage de six prix orbitaux aux huit prix catégoriels doit aussi
conserver l'ordre des coordonnées. Les incréments AL/AH/SL/SH sont
(λ1,2,λ1,3,λ1,5,λ1,4) en couche dure, et
(λ2,2,λ2,5,λ2,4,λ2,3) en couche douce, indices à base0.
Les bases peuvent être AL0=AH0=0,SL0=λ1,0,SH0=λ1,1 pour la dure et
SL0=λ2,1,SH0=λ2,0 pour la douce. Leurs sommes reproduisent exactement
col·λ ; les libertés de bases restantes n'affectent pas e·G.

Enfin distinguer Rnum=3pqRphys du prompt et sa version débarrassée des
dénominateurs de jauge Rnum*=3pqL0²Rphys, L0=3q(p+q)>0, employée75.
Les numérateurs PB correspondants diffèrent par L0² positif. Le défaut
polynomial75 est explicitement

    Def=(aL0²/2)[(ab−t)Ga+(b²+b−2)Gb].

Son annulation ne donne une selle que si toutes les masses reconstruites,
toutes les marges et tous les coûts réduits requis sont conservés. Les
huit résidus catégoriels ont été vérifiés dans la reconstruction75 ;
Ga=Gb=0 isolés d'un transport physique ne suffisent pas.

## État documentaire des30cartes et limites de la future lecture

Le prompt envoyé79 est volontairement celui préparé74. Ses30cartes ne
sont plus30obligations actuellement ouvertes :26étiquettes ont été
exclues au cours des tours74–77, et113+ est le témoin D6 déjà établi52,
raccordé au catalogue78. Restent113/161/164/165 non exclues ;113+ est
réalisée et optimale, six autres obligations signées n'ont pas ce raccord.
164/165 imposent seulement y=w, pas H1 sans x=z+u. Le complément D6
réalise soft161 avec hard1110 ; il ne réalise pas161/hard1000.

Une réponse79 redérivant PB, sa correction physique ou sa coercivité sera
donc une nouvelle contrelecture d'un résultat ancien, pas un théorème
scientifique nouveau. Toute exclusion revendiquée devra être comparée
au contrat actuel, aux phases complètes, aux diagonales et aux mêmes
colonnes tendues ; aucune fermeture ne découle de la seule liste du prompt.
Aucun texte primaire externe n'est consulté ici ; aucune nouveauté,
priorité, formalisation compilée ou modification de la borne32 n'est
établie. Aucun avis sur la réponse Claude79 n'est présumé avant TERMINAL.

## Sources internes effectivement lues

- AGENTS.md,README.md,STATE.md,RESEARCH_QUESTION.md courants.
- experiments/round74_claude/prompt_prepared.md, texte exact autorisé.
- proofs/population_balancing_global.md, PB28.
- experiments/round74/pb_gauge_notes.md et portions pertinentes du checker.
- experiments/round75_pb/pb_swap_decomposition.md et session.md.
- reports/round75_review.md, portée FCL-251.

Les preuves et données gelées78 ne sont ni recalculées ni modifiées.
