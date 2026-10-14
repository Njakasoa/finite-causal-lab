# Protocole Luna — fidélité de la traduction scientifique FR→EN

**Objet.** Préparer l’audit final de la version anglaise sans traduire ni modifier les manuscrits. La source française est le principal 006 gelé et le supplément 003 épinglé. Les prochains avis scientifiques resteront rédigés en français et porteront chacun les empreintes réelles des fichiers anglais revus.

## Empreintes de référence françaises

- Principal 006 : `manuscripts/lab_review/main_v0_1.tex`, SHA-256 `9eed92d4fc96437eb2fa31ec0b7976d622090b52959d1fe39cabb8982abb32e4`.
- Copie de rédaction 006 : `experiments/lab_scientific_review_20261014/drafts/main006.tex`, même SHA-256.
- Supplément 003 : `experiments/lab_scientific_review_20261014/drafts/supplement003.tex`, SHA-256 `5f56200022aee923b186fd86b575875a32a2d1129023606d493b75fc1bd07a54`.
- Catalogue français : `experiments/lab_scientific_review_20261014/catalogue.json`, SHA-256 `bb5b9a1e1a39afcbf08007c7f605865641a41854e534e721bcb1da9e688f773b`.
- Figures épinglées : le générateur, le fragment TeX et le certificat ont respectivement les empreintes `98d994751b57a3913a14b67e5c763d8cabf5044f4c5439635964240768b8f63a`, `d66307cef2f5b268c9a17e0d87e5c81d993e83bbdfd5b1cf1f042beb6da0bdab` et `69f8326f0594148a6496782cd338968ffb26a78bffa8700e2ac41395d7c05f3f`.

Aucune empreinte anglaise n’est préattribuée. L’audit final commencera seulement quand les versions anglaises seront gelées, avec leurs chemins et SHA-256 communiqués; il vérifiera que la copie compilée est exactement celle examinée.

## Deux passes requises

1. **Intégrité structurelle automatisée.** Comparer les fichiers source et cible sans exiger de traduction littérale. Les labels `\label`, références `\ref`/`\eqref`, clés bibliographiques, ancres, ordre des résultats et correspondances de figures doivent rester stables. Compter les environnements sémantiques même si le nom TeX passe du français à l’anglais (`theoreme` → `theorem`). Vérifier que toutes les équations/constantes rationnelles, exposants, signes, domaines, labels d’énoncés et marques de statut sont conservés; seules les expressions de prose à l’intérieur des équations peuvent être traduites. La compilation anglaise et la revue visuelle des pages ne remplacent pas cette comparaison.

2. **Fidélité sémantique indépendante.** Construire une matrice source→cible pour chaque théorème principal, chaque application et les entrées catalogue sensibles. Pour chaque paire, comparer explicitement objets, hypothèses, quantificateurs, domaine, limite, conclusion, statut de preuve, contre-exemples et pointeurs de preuve. Ne pas valider sur la seule fluidité de l’anglais ou par rétrotraduction automatique. Résoudre toute ambiguïté avant le verdict final et consigner les lignes ou labels concernés.

## Invariants de comptage

- Principal : conserver 51 labels, 10 théorèmes, 6 propositions, 1 remarque, 16 blocs de preuve et 4 figures, ou documenter toute différence de mise en forme qui ne modifie pas le contenu logique. Aucun renvoi interne ne doit devenir orphelin.
- Supplément : conserver les 18 environnements d’énoncé et 17 de preuve du corps v0.19 archivé; préserver les 219 identifiants Lean distincts et leur correspondance exacte. Le décompte de 18/17 se rapporte au corps archivé, non à tous les énoncés nouveaux du supplément.
- Catalogue : conserver une entrée unique et ordonnée pour chacun des 262 identifiants FCL-001…FCL-262 et les 10 familles. Les formulations anglaises de `statement`, `hypotheses` et statut scientifique compact doivent rester traçables à leur entrée française. Préserver séparément les journaux historiques français d’origine dans l’archive JSON; la traduction compacte ne doit jamais les écraser. Conserver les 46 vérifications formelles déclarées dans la source et les distinguer des 219 identifiants Lean.
- Garder FCL-003 et FCL-007 comme conjectures réfutées/contre-exemples, pas comme résultats prouvés. FCL-235 (cartes finies rejetées) et FCL-261 (obligations ouvertes) sont deux objets distincts, même si leurs décomptes historiques contiennent tous deux 450. Les correspondances formelles explicitement historiques restent marquées comme telles.

## Matrice sémantique prioritaire

| Sujet | Conditions de fidélité à contrôler dans l’anglais |
|---|---|
| Contrats causaux | C1 garde la préparation fixée et la loi diagonale; C2 utilise une même machine choisie avant préparation et politique, pour toutes les préparations et politiques causales; la loi comparée est marginale en transcript. Action avant observation; état suivant privé; pas de graine persistante gratuite. |
| Contrôle GH | Les quatre degrés par indice et couche sont conservés. Le critère complet de divisibilité équivaut à l’atteinte entière pour tous les tenseurs entiers du domaine; l’ancienne construction cyclique demeure historique et distincte de la construction compilée. |
| IG, CP et asymptotique | `m,T,r` sont fixés avant `q→∞`; la limite est restreinte à une classe de congruence. L’existence d’une constante pour chaque classe d’une période suffisante est globale; la formule énergétique explicite dépend d’une vraie graine, d’un tenseur central entier, de pentes de degrés intégrales et d’un profil CP réalisable. Un profil centré abstrait ne prouve pas la réalisabilité. |
| Singularités | La formule d’énergie conserve la condition `δ ⟂ ker(L_B|_U)` et la valeur infinie sinon; ne supprimer ni supports déconnectés ni noyaux singuliers. Le coefficient `c²/(2m)` reste exact. |
| Degré algébrique | Distinguer (i) degré **exactement 6** pour l’instance D6 et sa classe compatible, (ii) degré **au plus 6** pour la valeur et un témoin joints de tout paramètre IG admissible à `T=3`, résultat analytique non Lean, et (iii) degré **au plus 32** dans le régime asymptotique IG/CP à paramètres fixés, également analytique. Le troisième résultat n’est pas une borne pour tous les optimiseurs à `q` fini ou toutes les classes quadratiques abstraites. La compatibilité D6 utilise un témoin commun `q0`; ne pas ajouter la condition `45 | P`. |
| Capacité C1 | `C_dyn` et `C_stat` sont des coûts de masse initiale non normalisée, avec noyaux normalisés; `N` coupures donnent `N+1` symboles. La mémoire dynamique est mise à jour; la mémoire statique est un mélange latent fixe d’au plus `m` lois produits. La séparation de coûts n’implique pas une séparation TV uniforme. |
| Statuts de preuve | Séparer preuve analytique, calcul fini exact, découverte numérique, Lean compilé dans sa portée précise et correspondance historique. Ne pas traduire revue interne comme revue par les pairs; ne pas présenter les exemples ou le vérificateur fini comme preuves universelles. |
| Applications et figures | Trois labels sous deux états : Dirac exige préparation ponctuelle **et** politique déterministe; les mélanges relèvent du pont causal. GH `q=4` atteint, `q=5` a seulement un écart strict sans taille calculée. `n=12,T=3,m_min=10` reste analytique FCL-054, comparaison statique FCL-033. Arrondi des noyaux : `1/1000+3/5000=1/625`, zéros joints préservés, portée universelle associée à G042. Les points log flottants ne deviennent pas des preuves. |
| Nouveauté et applications | Garder la formulation d’antériorité ciblée/non exhaustive et l’absence de revendication de priorité. Les quatre cas sont des applications mathématiques exactes, pas des validations empiriques. Toute source inaccessible reste non vérifiée. |

## Critère d’acceptation

Avis favorable seulement si les empreintes anglaises sont gelées, les invariants et la matrice sémantique ne montrent aucun delta de mathématiques ou de statut, l’archive des journaux français est conservée, et les compteurs sont justifiés. Toute différence de formulation touchant un quantificateur, une classe de congruence, une condition CP, le sens « exactement »/« au plus », une hypothèse de graines, une portée Lean ou un statut ouvert/réfuté est une anomalie à résoudre, même si la phrase anglaise paraît naturelle. L’avis final restera en français et citera les SHA exacts de la source anglaise et de son supplément/catalogue.

Le contrôle de compilation et de mise en page PDF vient après ce contrôle de fidélité : une bonne pagination ne valide pas la traduction scientifique.
