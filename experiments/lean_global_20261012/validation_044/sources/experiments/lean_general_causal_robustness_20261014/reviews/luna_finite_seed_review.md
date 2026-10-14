# Revue indépendante — graine privée finie

État de cette revue : **lecture statique indépendante; compilation finale vérifiée dans les traces de root, sans compilation lancée par Luna**. Les deux sources finales compilent avec code retour 0 et journaux vides, sans modification pendant leurs essais : `GeneralCausalFiniteSeed` en 3,019 s et `GeneralCausalFiniteSeedMinimax` en 2,869 s. Les reçus et instantanés sont archivés dans le nouveau lot. Cette validation établit la compilation de ces fichiers isolément; les contrôles globaux ultérieurs restent distincts.

| Fichier | SHA-256 examiné |
|---|---|
| `formal/degree_six/DegreeSix/GeneralCausalFiniteSeed.lean` | `7109759b0f42317918b3876fdf5c769ee2f5d0e45a5dd8a62f34b08cdfbd619e` |
| `formal/degree_six/DegreeSix/GeneralCausalFiniteSeedMinimax.lean` | `60c5edccc6f9e045796b98cee65cf1ed4e7a565f17ad262af143457c25c6bb6a` |
| `formal/degree_six/DegreeSix/GeneralCausalModel.lean` | `b0900f7e3c35f365917aa61103c306be3b922c5850ebe1ca5b3ca27a28db17bc` |
| `formal/degree_six/DegreeSix/GeneralCausalPreparationMinimax.lean` | `58979155dab805914df45bc07fe74fd930b999b69b080711d8943fc229e7c418` |

## Contrat modélisé

Le module générique conserve le contrat du modèle causal existant : `Machine.encode` lit l’étiquette de préparation et produit l’état initial; `Machine.transition` reçoit seulement l’horloge externe, l’état machine et l’action, puis émet l’observation et le nouvel état dans un tirage conjoint. Il ne reçoit ni la graine privée `K`, ni l’étiquette, ni l’historique. L’action est tirée à partir de l’historique observable avant l’appel à la transition. L’état `S` reste donc la seule mémoire persistante du simulateur.

La graine privée est tirée une fois suivant `ν`, puis gardée dans la composante `K` du couple récursif. La loi initiale est `bind ν (fun z => map ... (M.encode i))`; elle factorise donc la graine et le tirage de l’encodeur conditionnellement à la préparation `i`. Dans `finiteSeedPreparationLaw`, la loi de préparation `ρ` et `ν` sont ensuite mélangées indépendamment; `finite_seed_preparation_mixture` établit explicitement l’égalité après permutation des deux sommes finies. Je n’ai pas trouvé de chemin par lequel la loi de la graine pourrait dépendre de `i`.

À chaque tour, `finiteSeedAdvance` conserve le même `z`, sélectionne `policies z`, puis appelle l’`advance` ordinaire. Ainsi la graine peut coordonner les décisions futures via la politique privée et l’historique, mais elle n’est pas injectée dans le noyau machine. Les tirages comportementaux conditionnels de `Policy` restent possibles en plus de cette graine. C’est bien une mémoire privée persistante du testeur, séparée de la mémoire facturée au simulateur.

## Récursion et mélange

`finiteSeedPrefixLaw` est défini par une loi initiale et une vraie récursion de `bind` sur les états `K × (History × S)`. Il ne définit pas la loi comme un mélange pré-calculé. Le théorème `finite_seed_prefix_mixture` prouve ensuite, par induction sur toute longueur `k ≤ T`, que cette récursion jointe est égale au mélange des lois ordinaires `prefixLaw` indexé par `ν`. Les résultats de marginalisation de graine, de loi de transcript et de préparation suivent de cette identité.

Cette séparation entre définition et théorème de mélange est importante : le mélange n’est pas une hypothèse ni un alias qui remplace la dynamique. Il décrit après preuve la loi observable de la récursion effective. J’ai vérifié que le calcul de TV s’appuie ensuite sur `tv_common_mixture_bound` et une borne uniforme pour chaque politique `policies z`.

## Portée des suprema et du minimax

`FiniteSeedCase` quantifie sur une somme dépendante de **tout** `k : ℕ`; chaque cas contient une loi sur `Fin k`, une application `Fin k → Policy`, et une loi de préparation sur `L`. `finiteSeedWorstCaseError` prend le `sSup` de l’image de tous ces cas, sans plafond sur `k`; `finiteSeedMinimaxError` prend ensuite le `sInf` sur toutes les machines de type fixé. Ce sont bien des supremum et infimum, pas des maxima ou minima affirmés atteints. `k=0` est dans l’index formel, mais aucun `Distribution (Fin 0)` normalisé n’existe, donc il n’ajoute aucun cas réalisable.

Le passage à `Fin k` est la représentation canonique des tailles finies. En outre, la preuve d’égalité des valeurs n’a pas besoin d’un lemme distinct de transport pour chaque type fini arbitraire `K` : `finite_seed_error_le_worst` donne déjà la borne supérieure pour tout `K` fini, et la borne inverse utilise le cas réalisable d’une graine ponctuelle `Fin 1`. Cela suffit à identifier le supremum défini sur les `Fin k` avec la valeur que donnerait l’énumération de tous les types finis.

Pour chaque machine fixée, `finite_seed_worst_case_eq_point` a les deux directions attendues. La direction supérieure applique la convexité de la TV au mélange de stratégies `policies z`, avec la borne commune sur toute politique comportementale. La direction inverse encode toute paire `(i, π)` par une loi ponctuelle de préparation et une graine ponctuelle. La preuve ne commute pas l’ordre des extrema : l’égalité machine par machine entraîne ensuite l’égalité des deux infima sur les mêmes machines.

Cette égalité est une égalité de **valeurs de pire cas**. Elle ne prétend pas qu’une stratégie à graine persistante soit identique à une politique comportementale unique, ni que les transcripts conditionnels à chaque graine soient égaux entre eux. Il faut conserver cette distinction dans les énoncés et le manuscrit. Elle évite aussi de présenter l’égalité finie comme une réduction générale de toutes les stratégies à une politique comportementale particulière.

Le commentaire final de `FiniteSeedCase` précise que la graine initiale reste inchangée et qu’une représentation de mémoire privée mise à jour est une obligation séparée. C’est la portée correcte du code. Pour interpréter cette classe comme toute machine privée finie dont la mémoire se met à jour, on pourrait en principe pré-tirer dans la graine un plan complet des tirages futurs : horizon, états et alphabets finis impliquent un ensemble fini de plans déterministes. Cependant, aucun lemme de représentation de toutes ces machines privées par cette forme de graine n’est donné ici. Toute affirmation de cette réduction doit rester ouverte jusqu’à une construction et une preuve formelles. Le commentaire sépare aussi correctement les graines arbitraires mesurables, qui ne sont pas définies par ces types finis.

La formule spectrale et l’atteinte héritent des hypothèses du théorème G041 : horizon terminal `T ≥ 2`, budget `m > 0`, cardinalité `|L| = m q + r`, et action neutre `response i a₀ = i`. Elles appliquent la formule existante après l’égalité des infima; le constructeur de machine ne gagne aucun état par la graine du testeur. Elles ne couvrent ni horizon 0 ou 1, ni budget « au plus `m` », ni graines infinies ou mesurables.

## Limites et conclusion

Je n’ai pas identifié de défaut de quantificateurs, d’indépendance, de mémoire machine ou de définition des extrema dans les deux versions lues. Les affirmations restent limitées aux graines finies, à des lois finies à poids réels, et au contrat de réponse observée `L → A → L` du théorème minimax. Les graines arbitraires mesurables et leur extension ne sont pas traitées ici. Une égalité de minimax finie ne les ferme pas.

**Conclusion : aucun blocage mathématique repéré dans le périmètre examiné; compilation finale vérifiée.** Si root ou Sol modifie l’un des deux fichiers de preuve, cette revue ne couvre pas la version modifiée sans comparaison des nouveaux hashes et nouvel examen.
