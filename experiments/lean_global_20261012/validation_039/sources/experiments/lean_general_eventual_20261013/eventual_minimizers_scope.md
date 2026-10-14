# FCL-072 : tous les minimiseurs entiers — 13 octobre2026

Module GeneralTensorEventualMinimizers.lean gelé, SHA f05e132db01ba39919b761ad48075a2f0b56ced40050805bfdae5ba628e17e9f. Dernier essai eventual_minimizers_attempt_1791901995768082492, retour0, journal vide, source inchangée.

Le théorème finite_gh_eventual_integer_minimizers fixe m,T≥2 et0<r<m AVANT q. Il construit C≥0 et Q≥1 dépendant de ce format, puis pour TOUT q≥Q prouve 0≤integerMinimum−relaxedMinimum≤C/q³. Pour TOUT tenseur naturel de masse mq+r qui atteint le vrai minimum entier, il construit séparément dans chaque mode un groupe haut de cardinalr, prouve les marges naturelles q/q+1, annule toutes les cellules hors des couches k/k+1 avec k=floor(Tr/m), et identifie leurs masses n−b,b oùb=Tr(q+1)−kn.

Le domaine initial comprend tous les tenseurs naturels de cette masse ; aucune balance, restriction de support, symétrie, connexité, stationnarité ou intériorité d’un maximiseur n’est supposée. Le majorant est obtenu par finite_gh_eventual_integer_upper, dont la branche régulière assemble référence constante, arrondi naturel, activité, bornes scalaires, Poincaré pondéré et résidu. Le cas T=2,m=2r est raccordé par l’égalité exacte des minima, sans supposer une activité linéaire de la couche de masse bornée. Aucune prémisse hupper ou hgraph n’apparaît dans ce théorème terminal.

Ce résultat ferme la structure éventuelle FCL072 dans son domaine tensoriel précis. Il ne fournit ni formule exacte de la valeur entière dans toutes les classes obstructives, ni classification des tenseurs à l’intérieur des deux couches, ni seuil minimal, ni uniforme en horizon. L’atteinte du vrai minimum entier était déjà compilée dansG032. Les constantes nouvelles sont grossières et distinctes de la formule EC.1 historique ; la correspondance exacte des anciennes constantes et certains détails de constructionFCL071 restent séparés.

Aucun pont causal général, limiteIG horsD6, conséquencearithmétiqueNP53 complète ou antériorité nouvelle n’est conclu. Tout local, sans commit ni publication ; objectif général inachevé.
