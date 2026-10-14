# Préparation — transport contrôlé et égalité du minimax original

13 octobre 2026. Plan local préparé pendant le rejeu spectral. Aucun nouveau théorème de transport n’est compilé ou revendiqué dans cette note. Les primitives citées ont été lues dans les sources locales. Le prochain jalon doit conserver le rejeu021 et toutes ses entrées.

## Machine proposée et contrat de mémoire

Pour un calendrier f et ses lois normalisées b, construire une machine commune sur le même type S d’états. L’encodeur du label i est pure(f_0(i)). Au tour0, le noyau dans l’état s et sous l’action a tire une proposition z selon b_0(s,·), émet response(z,a) et passe dans f_1(z). Le tour1 utilise b_1 et f_2 ; le tour2 utilise b_2 et un état final explicite sFinal. La préparation n’est jamais un argument du noyau. Le noyau reçoit uniquement le temps externe, son état courant et l’action actuelle. La proposition courante est un tirage du noyau, sans mémoire persistante ajoutée. L’historique et la graine privée indépendante appartiennent exclusivement au testeur.

Une version générique peut utiliser des types finis L,S,A,O et une réponse L→A→O, avec hypothèse explicite d’injectivité en L pour chaque action fixée. Le label/proposition L est fini pour ses distributions ; S est fini pour la machine ; sFinal:S est fourni. A et O sont finis pour les lois de transcript. La spécialisation D6 garde labels/actions/observations Fin(16q+10), S=Fin16 et sFinal=0.

## Identité causale du transcript

Définir l’historique généré par une table déterministe π et les trois propositions z_0,z_1,z_2 :

    h_0 = emptyHistory
    a_t = π(t,h_t)
    h_(t+1) = snoc(h_t,(a_t,response(z_t,a_t))).

La loi originale `transcriptLaw` de la machine contrôlée doit être exactement

    bind b_0(f_0(i)) z_0 =>
      bind b_1(f_1(z_0)) z_1 =>
        map (z_2 => h_3(z_0,z_1,z_2)) b_2(f_2(z_1)).

L’égalité est une identité des lois normalisées, obtenue en dépliant `initialLaw`, `advance`, `firstLaw`, `secondLaw`, `thirdLaw`, puis en réassociant `bind` et `map`. Les actions de π doivent rester calculées sur l’historique émis, sans remplacer d’avance un historique erroné par l’historique idéal.

Prouver ensuite h_3(z_0,z_1,z_2)=idealTranscript(response,π,i) si et seulement si z_0=z_1=z_2=i. `Fin.snoc_inj`, déjà utilisé dans `CausalConstantExecution`, identifie les préfixes et les dernières paires. Une fois les préfixes égaux, leurs actions π sont égales ; l’injectivité de la réponse à cette action impose l’égalité de la proposition avec i. Aucun conditionnement ni division par une probabilité de préfixe n’est requis.

La probabilité du transcript idéal se réduit alors exactement au produit b_0(f_0(i),i)b_1(f_1(i),i)b_2(f_2(i),i). Dans l’expansion de `pure`, l’égalité apparaît dans l’orientation « cible=historique généré » ; prévoir explicitement le lemme réciproque, comme au jalon020.

## Injectivité modulaire D6

`d6Response q i a` a pour valeur (i.val+a.val)%(16q+10). Les contenus locaux lus offrent deux pistes :

- `Mathlib/Algebra/Group/Fin/Basic.lean` donne `Fin.instIsCancelAdd` pour tout Fin n, même n=0. La réponse coïncide définitionnellement avec l’addition Fin. Si cet import compilé est disponible, `add_right_cancel` peut fournir directement l’injectivité.
- `Mathlib/Data/Nat/ModEq.lean` donne `Nat.ModEq.add_right_cancel'`. Une égalité des valeurs de réponse est une congruence i+a≡j+a, dont l’annulation donne i≡j. Les bornes i.val<n et j.val<n réduisent ensuite les deux restes à leurs valeurs. Cette preuve ne requiert pas une instance de groupe supplémentaire.

Les signatures ont été lues ; ni le choix d’import ni la preuve D6 ne sont encore compilés. La positivité du modulus16q+10 vaut aussi à q=0 et doit être dérivée par arithmétique exacte.

## Atteinte opérationnelle et ordre des choix

`Tensor.integer_minimum_attained q` fournit un vrai A dans `integerDomain q`, avec ν(A)=M_q. `d6_integer_tensor_spectral_realization` fournit ensuite f et b supporté, dont tous les produits sont au moins M_q⁻³. Construire la machine contrôlée à partir de ces données, avant de choisir le label ou la politique. Aucun optimiseur de machine ou choix de calendrier dépendant de la politique ne doit apparaître dans les hypothèses finales.

Pour toute table déterministe et tout label, `d6_deterministic_error_is_failure` et l’identité de transcript proposée donnent une erreur au plus1−M_q⁻³. `d6_worst_case_attained_deterministically` permet alors de borner le vrai supremum comportemental en appliquant cette garantie au label et à la table qui l’atteignent. La réduction des graines du jalon019 donne également la garantie pour chaque espace probabilisé indépendant à fibres de tables mesurables, sans changer la machine. `d6_preparation_error_le_worst` couvre les mélanges de préparations.

Joindre cette majoration au théorème `d6_worst_case_spectral_lower_bound` pour obtenir une machine dont le pire cas vaut exactement1−M_q⁻³. Pour le minimax, utiliser l’infimum original sur toutes les machines, sa borne inférieure spectrale et l’inégalité `csInf_le` justifiée par la borne0 du pire cas. Conclure à la fois l’égalité ε_q=1−M_q⁻³ et, si les étapes précédentes sont compilées, l’atteinte de cet infimum par une seule machine commune. Tous les q naturels, y compris0, sont visés.

Ce n’est qu’ensuite que les limites `Tensor.relativeInverseCubeGap` et `Tensor.absoluteInverseCubeGap` pourront recevoir leur interprétation en succès opérationnel. La comparaison avec le minimum relaxé λ_q reste une expression tensorielle, tant qu’aucun modèle causal relaxé correspondant n’est défini.

## Obligations distinctes conservées

La courbure au bord et le majorant universel q⁻³ sont compilés, de même que la vraie limite D6 et la formule calendaire. Les dérivées/hessienne explicites, les autres conséquences arithmétiques/de rigidité et la formalisation exhaustive des affirmations historiques restent distinctes de ce prochain raccord causal. Aucune priorité scientifique, publication ou vérification de texte primaire externe n’est ajoutée ici.
