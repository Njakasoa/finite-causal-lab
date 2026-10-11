# Échecs et rectifications conservés72

1. L'inventaire initial affirmait à tort t_order==implied_t_order pour
   chaque contexte abstrait SC51 après le filtre de seconde paire dure.
   L'assertion a échoué. initial_inventory.py,initial_model.py et
   initial_inventory_failure.json conservent le programme, ses empreintes,
   la commande et la cause. La correction garde ces contextes dans la
   sur-couverture mais marque10 contextes bruts comme contradictoires
   avec le t forcé. Il ne s'agit pas d'un échec des identités du circuit.
2. before_canonical_check.py,son résultat et son log conservent la
   reconstruction indépendante antérieure au comparateur des données
   racine. Le raccord ultérieur compare1 920 empreintes après reconstruction ;
   il ne remplace pas le calcul par une importation racine.
3. before_canonical_co_check.py,son résultat et son log conservent le
   contrôle CO avant ajout de l'explication explicite des12 diagonales.
   Les115 bornes,176 coefficients et36 identités restent les mêmes.
4. before_metadata_inventory.json conserve le premier inventaire PASS,
   dont la dépendance model.py précédait l'ajout local du projecteur exact
   de marges. Le replay final actualise cette empreinte, sans changer
   l'inventaire, les contextes ou les témoins. Aucun diagnostic scientifique
   antérieur n'est effacé.
5. Quatre mutations du résultat canonique sont rejetées : retrait d'un
   cas, mauvaise empreinte de masse, mauvaise empreinte de polynôme source,
   inversion du statut d'ordre physique. Elles restent enregistrées dans
   verification.json. Aucun certificat mutable modifié n'est écrit par
   ces tests : les mutations sont des copies en mémoire.

Les24 contextes signés sans témoin de marges dans la borne l,r≤12 restent
conservés comme absences de témoin borné. Aucune impossibilité n'en découle.
Les témoins de cartes désormais fermées par CO12 vérifient seulement
exposition et marges ; ce ne sont pas des contre-exemples stationnaires.
La borne générale Slow−2z n'a pas été promue en borne−z : seule cette
seconde borne, prouvée cellule par cellule pour cinq cartes, est utilisée.

Aucun échec flottant n'a été converti en preuve. Aucun pilote nouveau n'a
été lancé après les avis favorables finaux. Les archives≤71 et les autres
feuilles72 n'ont été modifiées par cet agent.
