# Premier jalon : approximation contrôlée à mémoire minimale

10 octobre 2026 — résultat analytique, reproduction exacte, nouveauté non établie.

## Ce qui est obtenu

Le laboratoire dispose d'une sémantique finie contrôlée avec probabilités
rationnelles, préparations explicites et transcript action/observation complet.
La DP exacte est justifiée pour toutes les politiques adaptatives, y compris
randomisées via réduction à des politiques déterministes. Un programme séparé
vérifie les optima des exemples archivés et l'atteinte par les politiques témoins.

Pour la source qui mémorise un bit équitable et répond à ses lectures, l'erreur
optimale avec un seul état est exactement
`epsilon_T=1/2-(1-2^(-1/T))^T`, T>=2. C'est un minimum sur noyaux réels et un
infimum non atteint sur noyaux rationnels. La preuve inférieure utilise un
test constant et l'inégalité de Hölder ; la construction supérieure fonctionne
pour chaque politique grâce à une bijection causale. Deux états donnent
l'exactitude. Ces énoncés comprennent l'horloge externe et excluent une graine
persistante non comptée.

Le témoin rationnel `(2/3,3/4,1/4)` réfute l'affirmation erronée selon laquelle
l'erreur doit être au moins 1/2 sans contrainte de première marginale. Sous cette
contrainte exacte, la borne 1/2 est en revanche vraie pour tout T>=2. Cette
différence sépare deux notions de compression qu'une hypothèse implicite aurait
confondues. Les optima ouverts et adaptatifs coïncident pour cette famille ;
aucune séparation adaptative artificielle n'y est revendiquée.

En parallèle, les défis successifs certifient une séparation adaptative et un
échec de composition d'une garantie ouverte. Un adaptateur à deux états suffit
à amplifier le rapport d'erreurs comme `2^(T-1)`. La règle corrigée compte les
états du contrôleur et de l'adaptateur par leur produit. Le petit calcul
sémantique prouve identité, substitutions avec somme d'erreurs et changement
d'interface causal ; il ne revendique ni complétude ni théorie générale.

## Antériorité et décision

La boucle initiale a écarté la seule borne locale/globale comme contribution
nouvelle : Bian–Abate et Haesaert–Soudjani–Abate fournissent des antécédents
directs. Vaudenay et Maurer décrivent déjà les normes de distinction et le
contexte de systèmes aléatoires. Le facteur adaptatif sert de contrôle et de
contre-exemple à une règle invalide, sans priorité revendiquée.

La valeur `epsilon_2=sqrt(2)-1` a été retrouvée explicitement dans
[Aaronson et al. (2013), Eq.(19)](https://arxiv.org/pdf/1307.3953v2) et
[Ganardi (2022), Th.3.3](https://group.paterek.info/assets/phd_ganardi.pdf).
Le résultat contrôlé se réduit à leur approximation produit, et cette réduction
est conservée. Le pivot a porté sur les lectures répétées dans la même famille.
Pour T>=3, le problème implique T facteurs indépendants ; regrouper les derniers
facteurs en un seul autoriserait une mémoire corrélée absente du modèle.
L'audit multipartite demeure incomplet : **aucune découverte annoncée**.

Décision : conserver ce jalon comme base exacte et approfondir d'abord
l'antériorité du problème de tenseur produit en distance L1. Si la formule
tous T est déjà couverte, documenter la réduction complète, puis étudier
une interface qui masque partiellement X ou limite les lectures. Ce dernier
problème n'est pas déclaré résolu ici. La branche quantique reste fermée.

## Vérification et périmètre exhaustif

Archive principale : 14 cas, dont 5 approximants rationnels pour T=2..6 ;
encadrements des racines par puissances rationnelles exactes. L'expérience
annexe énumère les 16 tables binaires terminales après révélation d'un bit
équitable, soit 256 paires ordonnées. 32 ont gain adaptatif strict, ratio
maximal 2. Cela n'énumère pas tous les noyaux stochastiques ni toutes les tailles
de systèmes ; aucun contre-exemple n'est qualifié de globalement minimal.

Les tests couvrent validation des probabilités, changement d'initialisation,
renommage, réduction exacte, perte de corrélations, états inaccessibles,
histoires nulles, aléa de politique, graine persistante illégitimement gratuite,
horloge, budgets, post-sélection et falsification de certificats. Les tests
pseudo-aléatoires portent sur neuf couples supplémentaires et ont la graine
fixe 20261010. Les certificats principaux sont déterministes, sans seed.

Commandes effectivement utilisées :

```text
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src timeout 600 python3 -m experiments.run
timeout 600 python3 certificates/verify.py
python3 reproduce.py
```

Les résultats finaux et durées sont conservés dans `validation.log`,
`experiments/results/run.json` et `experiments/results/verification.json`.
Chaque expérience a duré moins d'une seconde lors du premier enregistrement ;
la validation complète inclut en plus les tests adversariaux. La reproduction
compare également les octets du certificat et les empreintes des sources.

## Limites de preuve

La formule universelle est prouvée analytiquement et relue par plusieurs agents
de la même session. La machine vérifie les instances finies et les certificats,
pas une formalisation de Hölder et de toute la sémantique. Aucun Lean installé
ou exécuté, aucune expertise indépendante externe. Les preuves mentionnent
toutes les restrictions de ressources ; le biais réel optimal n'a pas été
échantillonné exactement par un programme prétendu.

Le catalogue OpenAI a été consulté à un commit fixé, avec lecture ciblée de
deux manuscrits voisins et de l'historique des corrections. Aucun audit intégral
des centaines de manuscrits ni aucune compilation de leurs preuves n'est
revendiqué. Les autres sources manquantes et la profondeur de lecture sont
explicites dans `literature/`.
