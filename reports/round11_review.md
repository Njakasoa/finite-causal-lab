# Revue de la onzième boucle — mémoire exacte et obstruction à trois tours

10 octobre 2026. Le tour précédent a enregistré un progrès vérifié au
commit 30fda07. Cette boucle étend l’étude aux horizons généraux, puis
exclut une méthode naïve d’extension dans deux cas denses. L’objectif de
percée majeure reste actif ; aucun blocage n’est constaté.

## Résultat universel et portée opérationnelle

Pour n>m et T>=2, noter D=T(n−m). Dans le contrat robuste, avec un encodeur
et un simulateur communs à toutes les préparations et politiques, le succès
exact est

    s=1/[4cos²(pi/(L+2))], L=ceil(n/(n−D)), lorsque D<n.

Le signe de s−1/4 est exactement celui de n−D. La formule s’inverse en un
nombre minimal d’états pour toute erreur TV epsilon entre 0 et 3/4 : pour
epsilon<3/4, poser K=max{a>=1:sigma_a>=1−epsilon}, puis

    m_min=ceil(((T−1)n+ceil(n/K))/T).

Au bord epsilon=3/4, m_min=ceil((T−1)n/T). Exemple : n100,T10 nécessite
93 états pour epsilon2/3, et 95 pour epsilon1/2. Ces nombres concernent les
états persistants avant et après chaque émission ; le temps est externe.
Pour une tolérance rationnelle, les réalisateurs peuvent être rationnels.

Le label préparé i n’est lu qu’une fois, par E(s|i). Les mêmes noyaux
Q_t(y,s'|s,u) sont choisis avant la préparation et la politique. À chaque
tour, l’action précède l’observation et la source répond i+u modulo n.
Les actions adaptatives utilisent le transcript accessible ; aucune graine
persistante extérieure ne complète les m états. Le succès est la probabilité
du transcript cible entier, et l’erreur TV vaut 1−s. La garantie s’étend
à toutes les lois de préparation par le même canal E#p.

## Preuve contrôlée et attribution

Texte stable : `proofs/sparse_memory_threshold.md`. Rédaction par
three_round_construction, puis relectures par root, counterexamples et
three_round_literature. Aucun défaut identifié dans ces revues internes.
Les cas limites, les plafonds, les probabilités et les quantificateurs
ont été contrôlés ; aucune formalisation compilée.

Après raffinement à exactement m blocs, un cycle d’incidence impose un
succès au plus 1/4 par multiplication des deux poids adjacents à chaque
bloc. Cet argument inclut les multiplicités et les blocs de taille supérieure
à deux. Sinon, l’incidence est une forêt de n−D composantes. Le théorème
connu de Zhang–Li–Guo impose le chemin lâche comme minimum spectral connexe.
Des chemins aux tailles équilibrées atteignent la borne ; leurs jonctions
coloriées cycliquement réalisent exactement les m blocs à chaque tour.

Au bord, des cycles donnent le succès 1/4. L’inégalité
k log(k)>=2(k−1)log(2) donne s<=2^(-2D/n), strictement inférieur à 1/4
quand D>n. Une réduction auxiliaire, valable à tous les paramètres, domine
chaque bloc par des collisions centre–feuille et donne
s(n,m,T)<=s(n,n−1,T(n−m)). Elle change explicitement mémoire et horizon.

`literature/round11.md` compare trois textes primaires et localise les
passages lus : Zhang–Li–Guo 2018/2020, Lu–Man 2014/2016 et
Cha–Liu–Shan 2026. Le minimum spectral et le calcul du chemin sont des
antécédents couvrants. La réalisation des parts et le transfert au modèle
sont des applications démontrées ; cette extension ne doit pas être
présentée comme une nouvelle découverte spectrale. La priorité opérationnelle
et l’importance scientifique restent non établies par cet audit borné.

## Contre-exemples exacts dans le régime dense

À T3,m2,n5 et n7, l’énumération couvre les 4 224 tenseurs entiers d’incidence,
soit 146 types sous 48 symétries. Un témoin rationnel dans chaque orbite
gagnante dépasse respectivement 59/1000 et 9/400 ; chacun des 144 autres
types est strictement exclu par le dual entropique et des puissances entières.

Les gagnants, dans l’ordre 000,...,111, sont
(0,0,0,2,1,1,1,0) et (0,0,1,2,1,2,1,0). Le calendrier P,Q,P obtenu en
répétant une partition d’un optimum T2 est exclu même après réoptimisation
complète des lois d’émission. L’ajout libre d’une troisième partition
différente n’est pas réfuté. Les calendriers gagnants sont équilibrés ;
aucune conclusion universelle sur l’équilibre n’est tirée de ces deux cas.

La valeur optimale réelle des gagnants n’est pas donnée par les certificats.
Ils classent leur orbite, pas leurs noyaux. La découverte flottante est
conservée séparément. Le vérificateur réénumère par étoiles et barres, sans
importer la couverture ni l’optimiseur du générateur. Root a contrôlé la
borne duale et demandé le rejet des flottants, seuils négatifs et schémas
incorrects ; ce durcissement est testé sans modifier les archives initiales.

## Validation exécutée

Douze modèles rationnels réalisent les chemins et les cycles ; 189 lois
conditionnelles de mots et 89 lois sous une politique adaptative sont
recalculées, soit 278 lois complètes. Leurs noyaux, encodeurs, marges et
transitions utilisent exactement les budgets annoncés. Les tests adaptatifs
sont finis ; la couverture de toutes les politiques est analytique.

Les racines des chemins sont encadrées à 2^−80 par des mineurs positifs
ou semi-définis. Générateur : récurrence de déterminants et propagation
de lois. Vérificateur : somme combinatoire des matchings et récursion de
lois, avec réutilisation du vérificateur indépendant antérieur. Le code a
été relu par three_round_construction, sans défaut de solidité identifié.

Commandes exécutées :

```bash
python3 -B -m unittest tests.test_sparse_memory_certificates -v
python3 -B -m experiments.round11.reproduce --report experiments/round11/reproduction.json
python3 -B reproduce.py
```

Pour rejouer le manifeste existant, omettre `--report`. La reproduction
régénère les deux certificats en répertoire temporaire, compare leurs
octets et lance les vérificateurs séparément. Aucun ancien certificat
n’est écrasé. Les empreintes de toutes ses sources et archives sont
contrôlées avant et après ; les flottants des mesures ne servent pas à
la preuve.

**156 tests PASS en 9,632 s ; reproduction complète en 19,855 s.** Les 16
nouveaux tests comprennent deux contrôles complets et 14 corruptions
rejetées. Journal `reports/round11_validation.log` ; détails, commandes et
empreintes dans `experiments/round11/RESULTS.md` et son manifeste.
Un enfant de calcul à la fois, timeout de 600 s par commande, Python
standard, aucune installation. Le noyau src est inchangé.

## Livraison et prochaine question

Registre FCL-052 à FCL-056 ; README, STATE, question et notes de session
actualisés. Les 56 identifiants sont uniques et ordonnés ; les 185 chemins
du registre existent. Les empreintes de round11 et `git diff --check`
sont conformes. Patch local `reports/tenth-milestone.patch`, basé sur 30fda07.
Aucun push, publication, contact, paiement ou licence nouvelle.

Le régime d’erreur au plus 3/4 n’est plus ouvert dans ce contrat. Pour
progresser au-delà de l’application spectrale connue, la prochaine question
précise porte sur T3,m2,n impair. Les deux gagnants suggèrent une famille
à six cellules, aux multiplicités équilibrées ; son optimalité globale
reste une conjecture qui exige d’exclure tous les autres supports et marges.
