# Audit Claude47 — propositions et provenance séparées

Un appel Opus5.5High, effort high,1144,168s sous plafond1800s, terminé
sans relance. Le modèle est confirmé par modelUsage. La tâche était autonome,
sans document joint et avec outils CLI désactivés.

La réponse prétend avoir exécuté des calculs corrompus et écrit
NOTE_round47_claude.md, model47.py, polygon.py, check_identity.py ainsi que
out_polygon_*.txt. Aucun de ces fichiers n'est présent dans le dossier et
aucune trace d'exécution correspondante n'est disponible. Ces affirmations
ne sont pas acceptées comme faits. Le calcul local5714−4773 vaut bien941 ;
aucune corruption de notre environnement n'est établie. Seuls les fichiers
réels et les contrôles root ci-dessous constituent les pièces du dossier.

## Lemme analytique sur L, pas sur M

Pour le triangle bas/s+, avec toutes les masses non négatives et
α,αS,ρS>0, la somme brute L des carrés de différences est définie positive.
Le poids doux110=2α impose x=0 et y+z=0 dans son noyau ; le poids
101=2ρS impose alors w=0 ; la ligne douce01=αS impose u=y. Le noyau
possible est donc engendré par e=(0,1,−1,1,0). Si la ligne douce10
est positive, elle impose y=0. Sinon sa masse4−4ρ−2αS est nulle.
Sur e, l'énergie dure normalisée vaut4−4ρ+2θ=2(αS+θ)>0, donc e
n'appartient pas au noyau. Cette preuve par sommes de carrés inclut les
masses nulles. Elle ne prouve PAS M>0, puisque M retranche deux rangs un.

Avec G=(v0,w0), K=diag(2/(l+r),2(l+r)/9), le complément de Schur donne
M=L−GKGᵀ>0 si et seulement si K⁻¹−GᵀL⁻¹G>0. Son noyau est
L⁻¹G ker(K⁻¹−GᵀL⁻¹G). C'est une réduction conditionnelle exacte ;
aucun signe universel du complément2×2 n'a été certifié dans ce tour.

## Coupe convexe : conditions indispensables

Sous la dualité46, φ(pc) est un minimum global et φ est convexe.
Si M(p*)>0, ∇φ(p*)≠0 et ∇φ(p*)·(q−p*)≥0 à tous les sommets de P,
la convexité force φ(pc)=φ(p*) et fait de p* un minimum global situé
dans l'ouvert où M>0 ; son gradient devrait être nul. Le critère est
correct, même pour p* extérieur à P. Il ne fournit pas un p* universel.

Pour la version Farkas, préciser les contraintes a_j·p+c_j≥0 et exiger
λ_i≥0, μ_j≥0, AU MOINS UN λ_i>0, ainsi qu'une coupe stricte validée pour
chaque λ_i positif. Les égalités proposées seules admettent tous les
multiplicateurs nuls et ne constituent donc pas un certificat. L'affirmation
sur une « lunule » laissée par deux points et la suffisance habituelle d'un
point extérieur restent non établies.

## Contrôles exécutés par root

`python3 -B experiments/round47/audit_claude.py` passe en9,554s :

- cinq identités polynomiales de résidu reconstruites depuis le modèle45,
  avec dénominateurs explicitement éliminés ;
- les six masses douces du profil(37,43,9,31,+1) et les cinq sommets de
  son polygone, reconstruits par toutes les intersections admissibles ;
-25 pivots LDL rationnels strictement positifs aux cinq sommets ;
- cinq gradients exacts et le minimum de chaque coupe sur le polygone.

Aucun des cinq sommets ne satisfait le critère d'exclusion à un point.
La PD est donc vérifiée sur ce polygone particulier par convexité, mais
aucune nouvelle région de paramètres n'est exclue par ces coupes.

En unités physiques et sous NX D≠0, la formule de résidu proposée est
correcte : Mv−b=−C/(2NX D)(−λ,0,1,0,0). Notre vérification emploie les
quantités normalisées ; le résidu physique a alors le facteur1/(3pq)
supplémentaire, soit−Ĉ/(6pq N̂X D̂). L'annulationC=0 ne dispense pas des
contraintes physiques X>0, ST, dominance, masses, ni de l'exposition
complète pour conclure à un optimum global.

L'expansion du gradient peut être écrite exactement : si M est inversible,
v*=v+εM⁻¹e et h(v)=J(v)=0, alors h(v*)=ε∇h(v)·M⁻¹e+ε²h(M⁻¹e),
et de même pour J. Elle ne donne aucun signe sans contrôle supplémentaire.
Aucune formalisation compilée, nouveauté historique ou percée générale.
