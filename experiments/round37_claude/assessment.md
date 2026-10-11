# Audit de la réponse Claude37

Un appel Opus5.5High, plafond1800s, terminé normalement en1573,223s.
Aucune relance. Claude indique explicitement ne pas avoir démontré le signe
universel ni trouvé de contre-exemple. La preuve RF37 est obtenue séparément
par root et vérifiée indépendamment par Sol ; elle ne dépend pas de cet avis.

R1 et identité centrale R2 : acceptées après12 identités polynomiales exactes,
pour les deux signes, dans check_identities.py. Les polynômes sont en l,r,f,g,
non évalués sur une grille. Le calcul réemploie uniquement l’arithmétique
polynomiale du vérificateur RF, pas son générateur de coins. La normalisation
centrale implique précisément Ry(2α+2σ,2ρ−2σ)=−G/3.

R2, recentrage : les bornes se vérifient directement. Par exemple
U1−2α−2σ=min(2(α−σ),2(1−μ1)) et
L1−2α−2σ=−min(2(α+σ),1−μ1). L’autre intervalle est le miroir.
L’affinité et les pentes −cx/3,+hz/3 donnent donc le critère annoncé.

R3 : argument analytique correct. Pour s=1 et a,b≥1,
3lr(α−σ)=3ra−m≥h>0 et3lr(ρ−σ)=3lb−m≥c>0.
Les autres termes sont positifs ; s=−1 se traite par miroir. Ceci fournit
une autre démonstration courte de non-vacuité du rectangle. R4 est valide
sous ses hypothèses x,z≥1/4 et m≥6 : la comparaison
(4/(3l)+1/(3r))/2>1/m se ramène à l²−lr+4r²>0 ; les
branches contenant1−μj sont dominées grâce à x≥1/m et2z≥1/m.
Comme0≤1−μj≤1, la partie principale P0 est bien encadrée.

R5 : le cas d=0 découle ainsi de R4 et des identités acceptées. Les listes
supplémentaires de facteurs de coins ne sont ni nécessaires ni adoptées
comme certificat. Aucune appartenance nouvelle d’un exemple à une classe CP
n’est déduite ; Claude lui-même la laisse non vérifiée.

R6/R7 : bornes et suggestions exploratoires archivées, sans utilisation dans
la preuve universelle. Les estimations décimales ne sont pas des preuves et
aucune nouvelle grille n’est lancée pour les confirmer. Le terme résiduel
κd n’est pas contrôlé universellement par la réponse Claude ; cette lacune
est résolue par les certificats indépendants RF37 et RB37, pas par une
interprétation plus forte de son texte.

Les régimes centraux, la priorité historique et la portée majeure externe
restent ouverts. Aucune formalisation compilée.
