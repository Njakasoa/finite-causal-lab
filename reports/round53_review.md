## Jalon53 — limites des constructions additives fixes

NP53/FCL-220–221 déduit de D6 une obstruction quantitative : aucun incrément
entier fixe de calendrier n'atteint le coefficient asymptotique optimal de
la classe m16,T3,r10,q≡7mod45. À dénominateur N fixé, la perte est minorée
par une constante explicite fois N^-270, borne conservatrice non pratique.
Le corps collectif des coordonnées de tout optimum algébrique contient
celui de la valeur, de degré6 ; les matrices singulières sont incluses.

Aucune partie infinie du graphe des calendriers exactement optimaux n'est
semilinéaire ni définissable en arithmétique additive de Presburger.
Il s'agit de leur construction en fonction de q, pas de mémoire temporelle
ou d'indécidabilité. Les arrondis variables restent possibles.

Preuve analytique contre-relue et contrôles exacts ciblés séparés ; pas de
formalisation compilée. Nouveauté spécifique et portée majeure externe
non établies. Voir proofs/nonperiodic_sharp_integer_gap.md et
literature/round53.md. Validation finale consignée dans reports/round53_validation.json.

Un Sol6.1Max et un ClaudeOpus5.5High : l'appel Claude unique porte sur
un lemme générique, a terminé en70,459s sans limite de durée, et ne transmet
aucune donnée interne. Sa réponse est auditée dans experiments/round53/claude_review.md.
Le cas singulier de Sol a720cellules,96marges,48stationnarités et rang44
sur U ; l'énergie1438/355 est rationnelle et strictement sous-optimale.
La mutation de charges non estimables est rejetée. La référence connexe
root a2880cellules et énergie4238/1065. Deux expériences ciblées se
rejouent séparément ; les lots historiques restent gelés.
