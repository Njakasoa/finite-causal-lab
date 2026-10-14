# Portée — incrément canonique IG

Format fixé m,T≥2 et0<r<m ; k=floor(Tr/m), h=Tr modulo m. Le même ensemble `high : Fin m→Bool`, de cardinalr, est désigné dans chaque mode. Les modes, les coordonnées et les cellules restent indépendants. Aucune interface causale supplémentaire ou mémoire opérationnelle n’est introduite.

Lean construit littéralement P=M_k M_{k+1}>0 où M_j compte les cellules de couchej, B₀=constantTwoLayer(high,k,m−h,h) et H naturel sans division : valeur M_{k+1}(m−h) sur couchek et M_k h sur couchek+1. Il prouve H=P B₀ cellule par cellule, masse(B₀)=m, marges(B₀)=1, les vrais degrés inférieurs IG, puis masse(H)=mP, marges(H)=P, support central et degrés(H)=P×pente. P est suffisant, sa minimalité n’est pas revendiquée.

Les cas h=0,k=0,k=T−1 sont inclus. Quand h=0,H ajoute zéro sur toute la couche supérieure. Pas de connexité ni plancher strict sur les cellules requis. Le transport de cette construction à des ensembles hauts différents selon les modes n’est pas démontré par ce module ; ne pas l’ajouter à sa portée par convention implicite.

Compilation via le helper du lot, verrou `/tmp/finite_causal_lab_lean.lock`, Lean4.34.1/mathlib épinglé, j2, timeout540s, sources/journaux/paramètres exacts de chaque essai conservés. Le résultat accepté doit avoir source inchangée, rc0, aucun avertissement et audit des axiomes logiques usuels. Ni preuve numérique ni oracle Claude ne sert de prémisse.
