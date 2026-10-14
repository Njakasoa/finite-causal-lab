# Contrôle ciblé — courbure au bord et majorant en q⁻³, 13 octobre 2026

Les deux blocs demandés étaient déjà compilés au jalon009 et inclus dans le rejeu intégral017. La reprise recompile les sources inchangées `TensorGlobalCurvature`, `TensorIntegerNormUpper` et `GlobalCurvatureAudit`. Les 57 signatures et dépendances logiques sont auditées ; aucun avertissement, `sorry`, `admit` ou nouvel axiome. Dépendances logiques autorisées : `propext`, `Classical.choice`, `Quot.sound`. Il s’agit d’un contrôle ciblé, sans nouvelle affirmation scientifique ni nouveau jalon formel.

## Courbure globale et bord

Le tenseur A est une fonction réelle sur (Fin16)³, non négative partout. Chaque cellule centrale (un ou deux labels hauts parmi les trois modes, avec six labels bas et dix hauts par mode) est minorée par un même a≥0. Aucun support central exclusif de A n’est requis pour ce théorème. Le paramètre de référence vérifie 1≤t≤7/6. Pour trois vecteurs indépendants p_r≥0 satisfaisant chacun Σ_i p_ri³=1, et y=normalizedReference(t), Lean prouve

    evaluate(A,p) + (a/14155776) Σ_(r,i) (p_ri³−y_ri³)² ≤ amgmTangent(A,y,p).

Le dénominateur plus faible 83165184 du manuscrit est également certifié. Toutes les coordonnées nulles de p et les deux extrémités de l’intervalle de t sont incluses. Le cas a=0 reste valide, mais donne un coefficient de courbure nul. Le profil de référence y est strictement positif, déduit de t≥1 ; les divisions portent sur y. Le défaut AM–GM polynomial et la coercivité du graphe prouvent cette inégalité sur le domaine fermé. Aucune dérivabilité au bord n’est postulée.

## Majorant de norme

Pour q naturel ≥6 et deux couches B réelles non négatives à support central, les hypothèses intermédiaires explicites sont : marges totales q+highIndicator, chaque cellule autorisée ≥q/7200, et erreurs de degrés de première couche ≤R avec R≥0. Alors

    ν(mergedTensor B) ≤ λ_q + (64·1800·16²·48²·47·R²)/q³.

La tangente exacte a un résidu ≤2R/(3q). Compléter les carrés contre la courbure globale donne la majoration sur tous les profils, bord compris, donc sur leur vrai maximum.

Le constructeur entier universel fournit ces hypothèses avec R=2880 pour chaque q≥7200. Il construit réellement un tenseur naturel de masse16q+10. Par comparaison avec le minimum relaxé, Lean obtient sans autre hypothèse

    ∀ q:ℕ, q≥7200 ⇒ 0≤M_q−λ_q≤26488523603312640000/q³.

M_q minimise la vraie norme sur les tenseurs naturels de masse16q+10 ; λ_q la minimise sur les tenseurs réels non négatifs de même masse et de marges à un indice entières. Aucune congruence, symétrie, existence de couplage ou positivité de toutes les cellules d’un minimiseur n’est supposée dans cet énoncé final.

## Conservation et portée

Le rapport `curvature_upper_recheck_20261013.json` conserve les commandes, les trois tentatives333–335, leurs sources, journaux, objets et empreintes. Les278entrées gelées du rejeu017 et les4976fichiers historiques protégés sont inchangés. Registre inchangé :262affirmations scientifiques et20jalons formels. Manuscrit/PDF et HEAD conservés. Aucun réseau, commit, publication ou sous-agent.

La limite tensorielle D6 complète reste celle du jalon017 déjà compilé. Le raccord causal, la correspondance explicite des dérivées/hessienne sur l’intérieur positif et le rattrapage intégral historique restent ouverts. Les modules supplémentaires en développement ne sont pas couverts par ce contrôle ciblé. La clôture de cette demande ne clôt pas l’objectif intégral du laboratoire.
