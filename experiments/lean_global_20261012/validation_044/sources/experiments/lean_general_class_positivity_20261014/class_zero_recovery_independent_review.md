# Revue indépendante — récupération des classes d’énergie nulle et asymptotiques

Date : 14 octobre 2026  
Relectrice : Luna Max  
Portée : lecture statique de deux sources Lean, de leurs snapshots et de leurs enregistrements de compilation. Aucune source Lean n’a été modifiée et aucune compilation n’a été relancée.

## Verdict

Avis mathématique favorable sur les deux modules examinés. Je n’ai trouvé ni hypothèse de graine/minimum cachée, ni inversion de l’ordre des périodes, ni contre-exemple lié aux classes vides, aux tailles insuffisantes ou au cas de reste nul. Les résultats combinent correctement la récupération de G038 avec la limite de classe et les limites inverse-power de G039.

Les enregistrements finaux indiquent RC 0, source inchangée et journaux vides. Les empreintes des sources actives sont identiques aux snapshots archivés et aux valeurs source_sha256 des JSON d’essai. Il s’agit d’une vérification indépendante des preuves et des traces disponibles, pas d’une recompilation.

## Récupération des classes nulles

Dans [GeneralTensorGHClassZeroRecovery.lean](/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/formal/degree_six/DegreeSix/GeneralTensorGHClassZeroRecovery.lean), les six théorèmes et la définition de période portent la construction nécessaire :

- Si Q divise P, la classe de période P se projette dans la classe Q de reste s % Q. Le sens est cohérent : le domaine de graines s’agrandit lorsqu’on passe à Q, donc la valeur inférieure étendue de la classe grossière est au plus celle de la classe fine.
- Le théorème uniforme part d’une classe de valeur nulle, en déduit une vraie graine de profil centré exactement nul, puis choisit le représentant canonique et la cible rationnelle des résultats antérieurs. La récupération entière sur tout multiple de R fournit, pour chaque taille suffisamment grande dans la classe, un tenseur naturel dont le profil centré est nul. La structure obtenue est un minimiseur de la relaxation ; les inégalités entre minimum relaxé et minimum entier donnent alors l’égalité exacte. Aucune graine n’est postulée comme minimisante.
- Le critère « valeur nulle si et seulement si égalité éventuelle des minima » est correctement bidirectionnel. Dans le sens retour, la suite s + P·n fournit une taille au-dessus du seuil et dans le bon reste ; l’égalité à cette taille implique le critère arithmétique établi antérieurement.
- Pour raccorder les périodes Q de G039 et R de récupération, le produit P = Q·R est positif et divisible par chacune. La suite s + P·n diverge et reste dans les classes Q et P voulues. La borne par un amas de l’écart donne valeur(P,s) ≤ C ; la monotonie par raffinement donne C ≤ valeur(P,s). Le serrage établit l’égalité sans échange de limite non justifié. Une graine faisable de coût borné puis l’existence du minimum variatif donnent l’atteinte du minimum pour chaque classe retenue.

La définition de période seule n’impose pas P>0 ; ce n’est pas problématique dans les lemmes de divisibilité. Le théorème global choisit explicitement P>0 et ne conclut que pour 0≤s<P. Une classe générique vide peut donc encore avoir une infimum étendue égale à ⊤ ; le résultat global ne prétend pas que toutes les classes arbitraires sont non vides. Pour le P construit, chaque reste retenu reçoit une graine et une valeur finie atteinte.

## Critère arithmétique et asymptotiques

Dans [GeneralTensorGHClassAsymptotics.lean](/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/formal/degree_six/DegreeSix/GeneralTensorGHClassAsymptotics.lean), l’unique théorème conserve les mêmes D, famille finie, période P et constante C pour toutes les conclusions. Le critère de valeur nulle est exactement l’existence d’un q ≥ 2mT dans le reste s modulo P satisfaisant les deux divisibilités de G032 : T·r | finiteGHK·finiteGHA et T·(m−r) | (T−finiteGHK)·finiteGHA. Il n’y a pas d’hypothèse supplémentaire sur ces deux conditions arithmétiques. Le critère positif est leur négation, obtenue de C≥0 et de la caractérisation du zéro.

La même équivalence relie C=0 à l’égalité éventuelle des minima entier et relaxé dans ce reste. Pour toute suite de tailles divergente et finalement dans la classe, la limite de l’écart est C et les deux déficits inverse-power ont pour limite T·C. Le transfert utilise le théorème inverse-power déjà prouvé ; il n’ajoute pas d’hypothèse de minimisation de graine. Le reste nul est conservé via le théorème global antérieur.

## Traçabilité et portée

Les enregistrements finaux donnent RC 0 pour les deux modules, avec respectivement 3,470 s et 2,818 s, deux threads Lean, une borne enregistrée de 540 s et des journaux vides. Les sources actives ont les mêmes SHA-256 que les snapshots et que les valeurs source_sha256 des JSON d’essai.

Le root a depuis autorisé uniquement la génération locale de l’audit, qui a réussi avec 11 modules et 69 théorèmes. La source générée GeneralClassPositivityKernelAudit.lean a le hash aecbf3bc23419945674e638eaa9a631f02abb751f6598d6888d9fe2077fc3213 ; sa compilation est encore en cours au moment de cette revue. Les totaux attendus après compilation sont 446 modules et 2830 déclarations auditées. Le registre reste à 262 affirmations et 41 vérifications formelles. Aucune conclusion de nouveauté ou de fermeture générale de l’objectif n’est faite.

