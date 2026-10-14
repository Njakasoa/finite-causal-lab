# Contre-vérification indépendante de G033

Date : 13 octobre 2026. Revue locale de lecture et d’empreintes, sans compilation ni relance du vérificateur. Ce rapport est indépendant de la revue conceptuelle Claude ; il contrôle le certificat, son périmètre déclaré, les snapshots, le registre et les limites de fermeture. Aucun fichier Lean ni goal partagé n’a été modifié.

## Certificat et conservation

Le certificat `experiments/lean_global_20261012/validation_033/verification.json` a le SHA-256 `91c5dea84840bcb18efb7fe1863b9085ba01b64f454bcc1c2b6c8ac69c10d96b`. Il annonce `PASS_LEAN_GENERAL_EVENTUAL_INTEGER_STRUCTURE`, sur le commit `bc21ff368d744a3890b8d0074ed60391d2708aed`, identique au `HEAD` local examiné. Il enregistre Lean 4.34.1, 364 modules compilés, 2 348 déclarations auditées dont 167 nouvelles, 345 modules préservés et 19 recompilés, ainsi que 576 entrées antérieures G032 conservées. Les 638 SHA de sources gelées ont été recalculés sur leurs snapshots : aucune entrée manquante ou divergente. Les 364 résultats de build et les 40 vérifications de génération archivées ont un code de retour nul. Le temps annoncé est de 136,902 secondes.

L’audit des 2 348 déclarations n’emploie que `Classical.choice`, `Quot.sound` et `propext`, les trois axiomes logiques autorisés. Le manifeste `experiments/lean_general_eventual_20261013/development_attempt_manifest.json` archive 193 essais, 579 fichiers, 109 succès et 84 échecs ou expirations. L’échec de génération d’audit `1791902138375656132` est conservé avec ses empreintes ; il signale l’identifiant inconnu `DegreeSix.GeneralTensor.applies`. L’essai corrigé `1791902308403428342` est également conservé et termine avec le code 0. Les empreintes de ces artefacts concordent avec leur manifeste. Le générateur final enlève les commentaires avant de compter les déclarations, ce qui évite de traiter la phrase documentaire « theorem applies » comme une déclaration Lean.

## Portée mathématique certifiée

La portée G033 concerne tous les tenseurs à entrées naturelles sur `(Fin m)^T`, de masse totale `m*q+r`, sans imposer au départ équilibre, symétrie ou support. La norme est le maximum multilinéaire réel sur `T` vecteurs indépendants non négatifs de norme `lT` égale à un, frontière comprise. Les paramètres `m,T ≥ 2` et `0 < r < m` sont fixés avant `q`; les constantes et le seuil éventuel dépendent du format. Pour tout `C ≥ 0` fixé, le certificat rapporte un seuil `Q` tel que, pour `q ≥ Q`, tout tenseur dans la bande de gap `C/q³` satisfait la structure de marges `q/q+1`, le support central et les masses de couches annoncés. La référence GH est la référence littéralement constante par cellule ; l’optimalité, la complétion naturelle sans divisibilité séparée des couches et la proximité bornée par cellule figurent dans la portée. La coercivité couvre les couches dominantes complètes, les chemins construits, le transfert pondéré et les compétiteurs de frontière réels.

Le cas matriciel `T=2, m=2r` est distingué : GH.5 est dérivé, et le minimum entier réel égale le minimum relaxé pour tout `q ≥ 1`. Cette portée couvre bien FCL-072 dans le domaine tensoriel à format fixé : tous les vrais minimiseurs entiers, leurs marges, leur support et leurs masses, avec la borne `q^-3` dérivée sans prémisse `hupper` ou `hgraph`. Elle ne prétend pas fournir une matrice cyclique explicite dans le cas exceptionnel.

FCL-071 reste partiel. Le certificat maintient comme obligation séparée la correspondance exacte du coefficient et du seuil historiques EC.1, ainsi que les détails de construction correspondants. Les nouvelles constantes grossières et le majorant asymptotique ne ferment pas cette obligation historique.

## Registre et état du labo

Le snapshot de registre précédant G033, préservé sous `validation_033/sources/experiments/lean_general_eventual_20261013/registry_before.json`, a le SHA-256 `34f3559211de617d38eafc2e9f417dc210a78871c2bc6595a400d0785d5eea97`. Le registre courant contient 262 affirmations et 35 vérifications formelles. Par comparaison, seuls les champs de premier niveau `audit_date`, `formal_verifications` et `note` ont changé ; parmi les affirmations, seules FCL-071, FCL-072 et FCL-218 ont changé. La nouvelle ligne G033 cite le SHA du certificat et conserve `goal_complete`, `novelty_established` et `external_publication` à `false`. La note générale a été corrigée : elle distingue maintenant les portées Lean compilées des résultats encore analytiques et des obligations ouvertes. Cette correction élimine l’ancienne phrase générale « aucune formalisation compilée » sans altérer le snapshot pré-G033.

Les résumés actuels en tête de `README.md`, `STATE.md` et `RESEARCH_QUESTION.md` s’accordent avec ces statuts : FCL-072 est fermé dans la portée certifiée, FCL-071 reste partiel, et le goal global n’est pas achevé. Les passages plus anciens qui décrivent ces affirmations comme ouvertes restent des entrées historiques antérieures à G033.

## Limites et vérifications non effectuées

Le certificat ne clôt pas les obligations restantes qu’il énumère, notamment le raccord opérationnel général FCL-062, les limites d’écart entier hors D6, le pont causal/spectral, les obligations NP53.2–NP53.6, les exigences pondérées, les correspondances historiques exhaustives et l’audit d’antériorité. Il indique explicitement `goal_complete=false`, `novelty_established=false` et `external_publication=false`.

La revue consultative `experiments/claude_lab_full_review_20261013_128k/review_assessment.md` est antérieure à G033 ; son ancienne remarque sur l’absence de certificat G033 est donc périmée. Sa correction sur `Θ(q^-3)` reste pertinente : un majorant universel `O(q^-3)` ne donne pas un `Θ(q^-3)` sans minorant positif, et certaines classes, dont le cas matriciel, ont un gap exactement nul. Cette revue n’est ni une preuve, ni un audit des sources primaires, ni une attestation de nouveauté ; la validation Lean G033 reste l’évidence de compilation pour sa seule portée.

Cette contre-vérification n’a pas relancé Lean ni exécuté `verify.py --check`. Le statut terminal de cette exécution, annoncée en cours après la mise à jour du registre, n’est donc pas certifié ici.
