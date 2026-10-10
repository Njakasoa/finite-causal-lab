# Revue contradictoire du premier jalon

Date : 10 octobre 2026. Relecteur : agent chargé du noyau, distinct des auteurs
des exemples, du générateur, du vérificateur et des preuves relues. Cette revue
interne n'est ni une expertise externe ni une formalisation compilée.

Périmètre : `src/finite_causal/examples.py`, `experiments/run.py`,
`certificates/verify.py`, `proofs/memory_minimax.md`, `proofs/adaptivity.md` et
le certificat effectivement produit. Les modifications de revue portent sur
`tests/test_certificates.py` et le présent rapport ; les corrections du code
étranger ont été transmises à son auteur.

## Conclusion scientifique

Aucune erreur mathématique bloquante identifiée dans les énoncés examinés,
sous l'interface et la comptabilité de mémoire expressément annoncées.

Pour la famille à lectures répétées, la borne inférieure à un état est établie
par un seul mot d'actions constant. Le décodage transforme alors toute loi du
simulateur en produit de Bernoulli : cette étape traite bien **tous** les noyaux
à un état, et pas seulement la famille complémentaire choisie pour l'atteinte.
Le lemme de Hölder borne exactement le recouvrement de ce produit avec les deux
chaînes constantes. Son cas d'égalité justifie la non-atteinte rationnelle.
La construction supérieure est uniforme sur toutes les politiques, au moyen
d'une bijection causale ; elle ne choisit pas un nouveau simulateur après la
politique. Le minimum réel est ainsi

`epsilon_T = 1/2 - (1 - 2^(-1/T))^T`, pour `T>=2`.

La preuve différencie correctement les deux états de la source, l'horloge
externe, la mémoire du contrôleur et une éventuelle graine persistante. Sous
préfixe uniforme imposé, le minimum `1/2` est justifié séparément. Le contrôle
à trois états concerne deux préparations adverses a/b et **un** pas après
l'observation initiale C=0 ; aucune extension de cette valeur à un autre
problème d'initialisation n'est présumée.

La borne auxiliaire adaptative et la construction par défis concordent :
le facteur `min(m,|U|,|Y|)^(T-1)` borne les mots d'actions distincts d'un
contrôleur fixé ; la famille saturante emploie une mémoire réellement comptée.
La contraction après adaptation utilise le produit des tailles des états du
contrôleur et de l'adaptateur. L'enregistreur final complet reste hors du budget
m : l'énoncé précise cette restriction essentielle.

La rédaction identifie T=2 comme reproduction d'un antécédent retrouvé.
L'extension en T ne revendique aucune nouveauté ; cette revue ne remplace pas
l'audit des textes primaires.

## Ce que certifie le vérificateur

Le vérificateur n'importe ni le noyau ni le générateur. Il calcule les masses
de transcripts par sommes de produits sur les chemins cachés, puis parcourt
l'arbre complet actions/observations avec maximisation aux nœuds d'action et
sommation aux nœuds d'observation. Il recalcule ainsi l'optimum adaptatif,
recalcule l'optimum ouvert, puis vérifie que la politique archivée atteint
l'optimum. Il certifie donc davantage qu'un témoin de séparation.

L'indépendance est celle de l'implémentation et de la propagation des masses.
La justification de la décomposition causale reste mathématique. Le test
exhaustif des petites politiques du noyau fournit un troisième contrôle borné.
Aucun de ces contrôles n'est présenté comme une preuve Lean.

Le fichier vérifié contient exactement 14 cas, dont cinq encadrements pour
T=2,...,6. L'espace exhaustif annexe contient 16 tables binaires terminales et
leurs 256 paires ordonnées ; 32 paires présentent un gain adaptatif strict, avec
ratio maximal 2. Ces 256 paires n'épuisent pas les transducteurs stochastiques.

Empreinte SHA-256 du certificat examiné :

`6a1554f070c2943bc418e12132cfe2033f980423bf3b252345b1a32e6feb171e`.

Les bornes inférieures globales sur **tous** les simulateurs à un état viennent
du texte analytique. Le certificat fini contrôle les instances rationnelles,
les racines encadrées et les valeurs numériques exactes annoncées ; il ne
remplace pas le lemme universel de Hölder.

## Constats et corrections

1. **Complétude de campagne — corrigée.** Initialement, supprimer les cas non
   obligatoires et vider `memory_frontier` pouvait laisser un certificat
   partiel accepté après recalcul du hash. Le rapport indiquait le vrai nombre
   de cas, donc ce défaut ne créait pas de faux optimum, mais ne garantissait
   pas l'intégralité du jalon. Le vérificateur exige désormais les 14 noms
   exacts et les cinq horizons. Une régression teste ces deux suppressions.
2. **Contrat du constructeur a/b/c — corrigé.** `abc_control('c')` était accepté
   alors que sa documentation fixe C=0 pour les seules préparations a et b.
   Aucun cas archivé n'utilise c. Le constructeur restreint maintenant
   explicitement la préparation à a/b.
3. **Validation des dimensions — corrigée.** Python considère `bool` comme
   `int` ; `repeated_bit(True)` et `challenge_pair(True,2)` étaient donc admis.
   Les 14 cas utilisent des entiers ordinaires. Les exemples rejettent maintenant
   les booléens, conformément à la validation stricte du noyau.
4. **Rédaction de la bijection — corrigée.** Dans le §7, le prochain choix de
   π dépend du préfixe complet du transcript, pas nécessairement de sa seule
   observation précédente. La démonstration récursive utilise déjà le préfixe
   complet ; le texte le dit maintenant explicitement.
5. **Domaine des erreurs locales — corrigé dans la revue croisée.** La borne
   de couplage `1-prod_t(1-epsilon_t)` de `proofs/semantics.md` requiert
   `epsilon_t in [0,1]` et, pour l'erreur initiale, `eta in [0,1]`.
   Ces domaines et la troncature des bornes brutes à 1 sont maintenant explicites.
   Sans cela, une borne brute supérieure à 1 pouvait rendre le produit invalide.

Les empreintes des sources enregistrées dans `run.json` concordaient avec les
fichiers lors du test de revue. Cette cohérence est testée dans la suite ; elle
ne constitue pas une signature d'authenticité du producteur du certificat.

## Attaques exécutées et commandes

La suite ajoute des attaques sur les optima adaptatif/ouvert, une politique
valide sous-optimale, une politique manquante, un historique dupliqué, une action
inconnue, les noyaux et préparations mal normalisés, les flottants, le hash,
les bornes de racine et l'erreur atteinte après recalcul du hash, ainsi que le
résumé exhaustif et la complétude de campagne. Les falsifications sont rejetées.

Commandes exécutées, séquentiellement, en Python standard :

```text
python3 certificates/verify.py
PYTHONPATH=src python3 -m unittest discover -s tests -p test_certificates.py -v
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Résultats de revue : 14 cas et 256 paires vérifiés en 0,368 seconde ; première
suite d'attaques, 11 tests réussis en 1,153 seconde ; suite après régression de
complétude, **29 tests réussis en 1,346 seconde**. Chaque calcul est resté très
inférieur à dix minutes ; un seul processus de calcul a été lancé à la fois.
Les tests pseudo-aléatoires préexistants utilisent la graine fixe 20261010 ;
le générateur des certificats est déterministe et ne tire aucun nombre aléatoire.
