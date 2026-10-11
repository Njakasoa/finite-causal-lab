# Tour39

Base40addfc propre. Le tour38 est classé progrès vérifié : CC38 et CU38.
Objectif majeur actif. Sol6.1Max généralise les branches à deux paires
dures ; ClaudeOpus5.5High traite une paire ou un argument global distinct,
un seul appel1800s, seulement tâche mathématique et deux documents autorisés.
Root audite la structure complète des branches restantes. Aucun nouveau
résultat universel encore retenu. Tous les lots≤38 restent gelés.

Référence root : reference_reduction.py réutilise la matrice CH38 gelée puis
remplace uniquement les orbites douces. Premier diagnostic incluait λ=ν :
les deux paires douces imposent alors u=z, et leur liberté ne s’annule PAS
sur toute la variété w=x seule. Le fichier initial est conservé et aucune
stationnarité à deux variables n’en est déduite. La référence corrigée
traite uniquement λ≠ν ; les poids signés restent des représentants affines,
pas des couplages admissibles. Il reste à contrôler les signes et les prix.

La proposition exploratoire U_num−X_num≥0 sur toutes les phases douces
faisables est FAUSSE. gap_falsification.py s’arrête au deuxième profil :
l3,r4,a1,b3,s−1,λ3/8,ν1188231/1205386,X21696948/55102049,
U−X=−308790/55102049. Les six poids doux sont positifs et le prix de phase
est46752729/77144704. Les fractions4/9,2/3 correspondent à q12mod18
pour m7,T3,r4 (K=2q−4). Le candidat n’est PAS stationnaire en λ :
le polynôme critique de sa phase possède sept coefficients Bernstein
strictement positifs. Aucune irrationalité ni nouveau point-selle global.
Les racines et milieux sur trois profils antérieurs sont archivés ; les
représentants affines signés et les phases hors domaine restent diagnostics.

Cette réfutation a arrêté immédiatement la tentative de preuve du signe
simple. La prochaine obstruction doit utiliser le polynôme critique ou
une autre condition de stationnarité, et conserver la contrainte de phase.


Audits indépendants : phase_table_audit.json (120 phases,720 identités,
7 mutations) et reduction_cross_checks.json (50 références,99 compléments).
Le comptage correct est72 phases de rang5 et48 de rang6. Claude a terminé
son unique appel après703,709s ; voir son assessment.md pour les erreurs
rejetées et les lemmes partiels conservés.

Contrôle reconstruction :38 phases,342 substitutions rationnelles(λ,ξ),
contre la matrice gelée dont toutes les orbites sont remplacées par les
masses reconstruites ; marges par couche et cinq résidus concordent.
Les masses peuvent être signées : ce contrôle porte sur des identités.

Les dix profils ne restreignent pas exhaustivement les phases à A/p10/p01.
Le profil formel l=r100,a60,b2,s+1 admet exactement les deux orientations
à prixπ=0,trianglebas ; aucune racine critique dans(0,1). Réalisation CP
non contrôlée. Fichier asymmetric_rare_profile.json.

Lemme local de marges pour1000,π=0 : avec p=1/l,q=1/r, les masses douces
imposent α+3ρ+sq≤1. Ainsi μ2≤1−ρ−s(p+q)/3<1. Pour s+1 l'inégalité est
immédiate ; pour s−1, huit populations entières positives donnentρ≥2q,
et r/l<2 donne p<2q, donc(p+q)/3<q<ρ. Ce lemme local ne suffit pas à
exclure la phase énergétiquement, puisque μ1 peut être centrale.


La positivité de d0 dans1000 est contrôlée séparément :
d0=bx+by+λbz+bw. Pour s−1, by=2/3 et les autres termes sont positifs.
Pour s+1, by=−2/3 mais bx=2a(l−a+1/3)/l≥16/9 sous a≥2,l−a≥1 ;
bz,bw>0. Donc d0>0 sur0<λ<1. Le diagnostic fini Hκ contrôle aussi ses
coefficients Bernstein de degré1. Pour une vraie selle non dégénérée,
D>0 etNU<NX impliquent Dd0(NU−NX)<0 ; Hκ>0 avecκ≥0 exclut Pcrit=0.

L'extension deHκ à dix simplexes du domaine1000,s−1,trianglebas,A>B,p10
échoue pour chacun avec unκ constant. Plusieurs coefficients deS sont
nuls tandis que ceux dePcrit sont négatifs. Cela n'établit ni signe négatif
du polynôme ni point stationnaire. Tous les rapports sont conservés.
La tentative suivante ajoute les conditionsNU>0 etNU<λNX par deux
multiplicateurs non négatifs ; une seule carte est testée initialement.
