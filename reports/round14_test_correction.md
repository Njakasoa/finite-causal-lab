# Correction d'un test d'altération

Commande initiale :

    python3 -B -m unittest discover -s tests -p test_binary_four_round_models.py -v

Résultat : 14 tests en 0,066 s, dont un échec de
`test_wrong_probability_is_rejected` : « ValueError not raised ».
Le test remplaçait par1 la probabilité du seul label d'un bloc singleton
du cas n3. Cette probabilité valait déjà1 : le certificat n'était donc
pas altéré. Le vérificateur l'acceptait à raison.

Le test remplace désormais cette probabilité par1/2. Aucun générateur,
certificat, vérificateur ou énoncé mathématique n'a été modifié pour
corriger cet échec du test. La nouvelle exécution a confirmé le rejet :
14 tests PASS en 0,068 s.
