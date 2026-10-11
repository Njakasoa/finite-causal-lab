# Évaluation indépendante de l'appel44

Un seul appel Claude Opus5.5High, sans outils, a terminé en810,477s sous
la limite1800s. Aucun délai d'observation n'a provoqué de relance. Le modèle
et l'effort sont archivés dans command.json et provenance.json.

## Erreur du prompt et conséquences

Le vecteur physique v0 envoyé contenait l en deuxième composante au lieu
de r. La réponse reprend cette erreur dans R1 : v_X et v_U contiennent l.
Pour le vrai modèle, ils doivent être

    v_X = r+a−b−s+bλ,  v_U = a−s+rλ.

Aucune formule ou conclusion numérique issue de ce modèle erroné n'est
importée dans MD44. Celui-ci est reconstruit indépendamment par les
modèles39 et40. Les propositions R1/R2 ne sont pas déclarées ici intégralement
vérifiées symboliquement. Le contrôle borné du modèle corrigé est distinct
de la preuve universelle du déterminant.

## Résultats retenus avec portée restreinte

R4, profil (3,3,1,2,−1), ne dépend pas de l'erreur car l=r. Le contrôleur
check_claude_example.py reconstruit K,d,D,N, les coefficients de C et ceux
de la comparaison énergétique. Les fractions de la réponse concordent.
Il prouve C>0 sur[0,1] pour ce profil formel et confirme R<17/10 sur
cet intervalle, tandis que R(3/2)>17/10. Le reconstructeur CRT indépendant
classe cependant ce profil **INCOMPATIBLE** avec les fractions IG.
Ce n'est donc ni un témoin IG ni une nouvelle exclusion universelle.

R3 est un raisonnement conditionnel valide si M*=M(θ*,η*) est PSD et
M*v*=b. Sur Σ={x=w,xy−x²+zu=0}, les formes libres s'annulent, donc le
minimum global quadratique implique R(λ*)≥R(t) pour chaque t où D(t)>0.
Le filtre C′(λ*)≤0 suit. La contre-revue Sol précise :

- À D=0, l'existence du minimum impose d∈Im K ; NX=NU=0 en découle,
  mais au rang zéro l'adjugée seule ne suffit pas : d=0 est également requis.
- La positivité définie de Ψθ est une hypothèse supplémentaire. Le seul
  second ordre contraint et la PSD de M ne l'impliquent pas.
- Le test de signe aux bornes de l'intervalle Ψθ PD ne décide que l'équation
  h=0 dans cet intervalle. Les masses, η, l'ordre et la dominance restent
  à contrôler. Le cas singulier est séparé.

La comparaison exacte [N(1)D(λ)−D(1)N(λ)]/(1−λ) a été essayée sur les
seules deux cartes s+ du triangle bas. Une carte passe en représentation
Bernstein ; l'autre conserve260 coefficients négatifs au dernier indice.
L'essai est conservé, sans conclusion de signe général.

R5 sur un profil non symétrique n'est pas retenu : il utilise le modèle
mal transcrit. Aucune nouveauté historique ou formalisation compilée.
