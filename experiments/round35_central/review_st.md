# Revue indépendante ST — Sol6.1Max

Preuve relue : `proofs/singleton_stationarity_bounds.md`, ST.1–4.
Cette revue est analytique ; aucun nouveau calcul de classe IG ni aucune
formalisation compilée n’a été effectué. Le fichier root n’a pas été modifié.

Les bornes de ST.1 sont correctes. Les probabilités conditionnelles du
singleton haut sont c/(3r),2h/(3r), et les étendues des sommes des partenaires
sont respectivement 2x,x+z. Pour S bas, les poids sont 2c/(3l),h/(3l)
et les étendues x+z,2z. L’équation de contraste et le majorant d’étendue
donnent exactement les deux inégalités écrites. Aucune invariance B0 ni
domination transport couche par couche n’est utilisée.

Dans ST.2, x≤1/2 et h>0 donnent w≥h(x−z)/(3r)>0 sous dureté stricte.
Si les deux catégories S haut ne sont pas présentes, deux paires de lignes
UTILISABLES ne peuvent pas exister. Cela distingue correctement une colonne
dualement tendue à masse forcément nulle et une colonne de la face utilisable.

Les huit expressions de ST.3 sont exactes et strictement entre des entiers
consécutifs pour 0<z/x,u/x<1. Elles excluent les liaisons mixtes fibre/paire.
Les circuits tétraèdres doux sont exclus par la domination nécessaire
de FD ; les seuls nouveaux hyperplans purs possibles sont ceux indiqués.
Les rangs de la quadrique dure sont 4, puis3 après u=z. Ils ne prouvent
pas l’impossibilité d’une valeur quadratique fortuite.

Une réserve de formulation a été signalée puis intégrée par root : même si
u=z est accidentel au potentiel optimal, on peut choisir cet hyperplan
rationnel contenant le potentiel. Les deux inégalités du point-selle
projeté FD restent valables. La restriction n’a pas besoin d’être imposée
par un circuit pour le corollaire de degré≤4. Le catalogue des restrictions
FORCÉES par la face reste distinct de cet ajout permis après connaissance
du potentiel.

ST.4 a été relue après son ajout. Lorsque K=Lh, le terme (w/x) s’annule
et les expressions de ST.3 sont translatées par l’entier εh−1. Aucune ne
vaut J. Toutes les liaisons douces ont donc K=1−Lh si une seule valeur Lh
est disponible. Soustraire deux équations donne ΔJx=ΔLu+Δεz ; avec
0<z,u<x et coefficients dans {−1,0,1}, les seules relations non triviales
sont u=z ou x=u+z. Les deux relations conjointes donnent x=2z=2u.
La preuve ne conclut pas à la réalisabilité marginale ni à une rationalité
générale sur cette base.

Le renforcement final de ST.4 est également validé : chacune des
restrictions u=z ou x=u+z laisse au plus trois variables effectives dans
la forme dure, donc rang≤3 et corps de témoins de degré≤4 par FD/AW.
Sous les deux relations, u=z=x/2 et la forme devient x fois la forme
linéaire rationnelle écrite, avec coefficient x/4 pour1000 et3x/4
pour1110. Comme x>0, ajouter le noyau de ce facteur annule la variation
dure ; les autres variations étant éliminées par FD, AW fournit alors
des témoins rationnels. Cette conséquence reste conditionnelle aux
égalités effectives, sans prétendre qu’elles sont imposées universellement.

Verdict : ST.1–4 validées analytiquement dans leur portée écrite. Les
restrictions d’exposition et celles de stationnarité sont bien séparées.
