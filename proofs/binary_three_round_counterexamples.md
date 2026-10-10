# Trois tours binaires : recherche exhaustive à neuf, onze et treize labels

10 octobre 2026. Boucle douze, à partir du commit `ebe732b`. Résultats finis
certifiés par rationnels, sous la forme normale et le dual entropique déjà
prouvés. Aucune nouveauté établie, aucune formalisation compilée. Les anciens
programmes et certificats de la boucle onze ne sont pas modifiés.

## 1. Contrat et conjecture attaquée

Un même encodeur E(s|i) transmet la préparation i dans deux états comptés.
Un même transducteur produit T=3 observations ; le temps est public, les
tirages sont frais et aucune graine persistante extérieure n'est disponible.
Le label préparé n'est ensuite plus lu. Toutes les lois initiales p utilisent
E#p. Le transfert contrôlé a action avant observation et couvre toutes les
politiques modulaires avec ce même modèle. Le succès est
min_i Pr_Q(i^3|E(i)) ; l'erreur TV est un moins ce succès.

Pour n=2q+1, la forme normale autorise tous les tenseurs entiers non
négatifs A de format 2×2×2 et de somme n. Les partitions à un seul bloc,
les arêtes multiples et les noyaux dissymétriques restent couverts.
Dans l'ordre 000,001,...,111, la famille proposée impose

    A000=A111=0,
    A_(e_i)=a_i, A_(1-e_i)=a_i+1,
    sum_i a_i=q−1,

avec les trois a_i aussi équilibrés que possible. L'expérience cherchait
un tenseur strictement meilleur ou une autre orbite optimale, spécialement
dans la classe q congru à un modulo trois où les trois a_i sont égaux.

## 2. Résultat exact : aucun contre-exemple dans les trois cas

| n | q | Tenseurs bruts | Orbites | Orbites équilibrées | Orbite optimale |
|---:|---:|---:|---:|---:|---|
| 9 | 4 | 11 440 | 336 | 25 | (0,1,1,2,1,2,2,0) |
| 11 | 5 | 31 824 | 862 | 41 | (0,1,1,3,2,2,2,0) |
| 13 | 6 | 77 520 | 1 987 | 64 | (0,1,2,3,2,3,2,0) |

Les représentants sont minimaux sous les 48 symétries : permutations des
trois tours et échanges indépendants des deux blocs de chaque tour. Les
permutations des labels sont déjà absorbées par les multiplicités du tenseur.
Il s'agit d'une orbite optimale unique dans chaque cas, sans assertion
d'unicité des probabilités optimales ni de tous les transducteurs équivalents.

Les seuils et témoins exacts sont :

| n | Succès rationnel réalisé par le gagnant | Borne stricte de chaque autre orbite |
|---:|---|---|
| 9 | 18131336300511/1686597704817419 | <10747/1000000 |
| 11 | 836775686147337/141174332827831171 | <14817/2500000 |
| 13 | 14896011945778/4131850859230625 | <2253/625000 |

Dans chaque ligne, le témoin est strictement supérieur au seuil. Les
335+861+1986=3182 exclusions classent donc l'orbite optimale parmi tous
les calendriers, avec 120784 tenseurs bruts couverts au total. En particulier,
aucune orbite de support différent ne partage l'optimum à n=9, q=4.

Les valeurs flottantes proposées pour les trois optima sont respectivement
0,010750349353226 ; 0,005927303413084 ; 0,003605207558819. Ce sont des
indications de découverte, pas les valeurs exactes certifiées. La réduction
scalaire de `binary_three_round_construction.md` définit séparément la valeur
réelle exacte de la famille gagnante ; sa combinaison avec les exclusions
finies identifie celle du problème global pour ces trois paramètres seulement.

## 3. Principe du certificat exact

La méthode est la même que dans `three_round_counterexample_notes.md`.
Attribuer à chaque label d'une cellule e un poids entier k_e>=0, puis poser

    W=sum_e A_e k_e,
    M_(t,b)=sum_(e:e_t=b) A_e k_e,
    r_e=prod_t k_e/M_(t,e_t) pour k_e>0.

Le dual entropique, avec poids par label w_i=k_e/W, implique pour toute
loi d'émission de ce calendrier

    s^W <= product_e r_e^(A_e k_e).

Le vérificateur compare le membre de droite à threshold^W en rationnels,
sans logarithme. Une inégalité stricte exclut toutes les probabilités du
calendrier, et pas seulement celles proposées numériquement. Des poids nuls
sont autorisés ; ils ne créent aucun dénominateur nul pour les termes utiles.

Pour le gagnant, les poids sont positifs sur toutes les cellules occupées.
Les nombres k_e/M_(t,e_t) définissent alors directement des lois de bloc
normalisées et leur minimum de produits donne le témoin exact annoncé.
Les probabilités des labels partageant une cellule sont égales dans cette
construction, mais aucune telle restriction n'est imposée aux concurrents.

Le certificat utilise seulement des entiers, chaînes, listes et dictionnaires.
Le vérificateur refuse explicitement flottants, booléens et null. Il contrôle
les champs, les huit entiers non négatifs de chaque tenseur, leur somme,
les seuils exacts prédéfinis dans (0,1), la couverture et les probabilités.

## 4. Calculs bornés, archives et reproduction

Les trois découvertes ont été lancées successivement, un processus à la fois,
avec une alarme de 590 secondes dans chaque programme. Les mesures précédentes
ont été inspectées avant d'augmenter n. Durées de découverte : environ
0,275 s à n=9, 0,798 s à n=11, 1,856 s à n=13. Aucun dépassement de budget.

```sh
python3 experiments/round12_search/explore.py 9
python3 experiments/round12_search/explore.py 11
python3 experiments/round12_search/explore.py 13
python3 experiments/round12_search/certify.py --build
python3 experiments/round12_search/certify.py
```

La découverte importe le moteur flottant inchangé de la boucle onze. La
vérification utilise sa génération indépendante par étoiles-et-barres et
ses opérations rationnelles, sans appeler l'optimiseur. Le mode de construction
lit les découvertes archivées ; le mode de vérification n'en dépend pas.
`--build --output-dir PATH` permet aussi de reconstruire les certificats dans
un répertoire séparé, sans écraser les archives.

La construction et sa vérification complète initiale ont pris 25,584 s.
Les poids duaux arrondis à l'échelle initiale 1000 ont tous réussi leur
comparaison exacte ; aucune tentative d'arrondi n'a échoué. Les échelles
de repli prévues, mais non utilisées, sont 3000,10000,30000,100000. Les
témoins primaux utilisent une échelle d'arrondi de 1000000. Ces paramètres
de découverte ne sont pas des restrictions mathématiques sur les noyaux.

Le dossier `experiments/round12_search/` conserve :

- `exploration_n9.json`, `exploration_n11.json`, `exploration_n13.json` :
  tous les types, valeurs flottantes, paramètres, compteurs et empreintes ;
- `certificate.json` : probabilités rationnelles des trois témoins et poids
  entiers des 3182 exclusions ;
- `build_diagnostics.json` : toutes les tentatives de poids, y compris leur
  résultat, afin de conserver aussi les échecs éventuels ;
- `manifest.json` : durée, couverture exacte et empreintes SHA-256 des
  sources et dépendances, dont les fichiers inchangés de la boucle onze.

Empreinte SHA-256 de `certificate.json` :
`875551c6b26d8b5b853479fe907edd73fd9fd86c6b1236ab16de308cb8b519fd`.

## 5. Ce que cela suggère et ce que cela ne démontre pas

La conjecture proposée survit à ces trois nouveaux cas et sa classe
symétrique q=4 ne présente pas de non-unicité cachée à l'échelle des orbites.
Les calculs ne prouvent pas cette conjecture pour tout q.

La preuve de construction établit déjà que, lorsque les marges sont
équilibrées et A000=A111=0, les contraintes forcent exactement les relations
A_(1-e_i)=A_(e_i)+1 et sum a_i=q−1. La convexité de Lambda en a, son
invariance par permutation et un équilibrage entier deux à deux donnent
alors un minimum dans la famille proposée. Cela isole les vrais obstacles
globaux : écarter les marges déséquilibrées et les cellules antipodales
occupées, sans les interdire au départ.

Les preuves analytiques complémentaires de cette boucle examinent ces
obstacles. Les présents certificats les excluent à n=9,11,13 seulement.
Ils ne fournissent ni un taux asymptotique, ni un seuil universel, ni une
classification en mémoire ou en horizon arbitraires.
