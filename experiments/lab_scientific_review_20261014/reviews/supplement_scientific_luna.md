# Revue scientifique du supplément — version 003

**Décision de revue :** l’index scientifique est cohérent avec ses sources et les corrections de portée annoncées sont présentes. Je ne relève pas de contradiction scientifique résiduelle dans le périmètre vérifié. Le fichier reste un brouillon de soumission : il faut rendre les pièces de provenance accessibles hors du dépôt local, décider du traitement des références non citées et adapter les mentions de processus au régime éditorial visé.

Cette appréciation porte sur la fidélité, la portée des énoncés, la traçabilité et la préparation éditoriale du supplément. Ce n’est ni une relecture ligne par ligne des preuves analytiques, ni une compilation Lean, ni un audit d’antériorité externe indépendant.

## Cible et provenance

- TeX : `experiments/lab_scientific_review_20261014/drafts/supplement003.tex`, SHA-256 `5f56200022aee923b186fd86b575875a32a2d1129023606d493b75fc1bd07a54`.
- Catalogue : `experiments/lab_scientific_review_20261014/catalogue.json`, SHA-256 `bb5b9a1e1a39afcbf08007c7f605865641a41854e534e721bcb1da9e688f773b`.
- Source de l’archive 0.19 : `manuscripts/degree_six/main_v0_19.tex`, SHA-256 `b104d55daf68d7d729c37449596b29770259e8a3df32fe06c388de8da494d73f`.
- Registre et inventaire : `reports/claims.json` (`ef26b550e1212695c62cd77cb421354a50e2257c7fd98e146ec7d18399190320`) et `experiments/lab_scientific_review_20261014/scope/inventory_sol.json` (`b6b90b69dd75d3e901268d8d7b211a649374240d0b5134c7b1fdbbaf0b477e32`).

## Résultats vérifiés

Le segment archivé de la première section du manuscrit 0.19 jusqu’au début de sa bibliographie est identique à la source et possède l’empreinte publiée dans le catalogue, `aba26c71ce6fe3a720080630b98cd9ba295f30806d91925bbb5755632ac3e6a4`. Les décomptes annoncés sont cohérents : 262 notices distinctes réparties dans dix familles (SEM 10, DIAG 20, ROB 30, MAT 5, GH 10, IG 38, PB 44, CART 96, D6 5, DEG 4), 18 environnements d’énoncé et 17 preuves dans le segment archivé, 72 labels LaTeX uniques sans référence non résolue, 219 identifiants `DegreeSix.*` dans le corps 0.19 et 46 vérifications formelles répertoriées. Ces deux derniers nombres comptent des objets différents.

La comparaison des champs repris avec les 262 notices de l’inventaire source ne trouve aucun écart sur les énoncés, hypothèses, statuts historiques, preuves citées, familles, pointeurs, notes de lecture, contre-exemples, corrections et correspondances formelles présentes. Les 1 350 racines de provenance référencées existent dans le dépôt local. Cela vérifie leur présence locale, pas leur disponibilité pour un lecteur externe.

La taxonomie évite de présenter les 262 notices comme des théorèmes validés. Les 196 tags « aucune portée compilée identifiée dans ce statut historique » sont accompagnés d’une note qui précise qu’ils ne prouvent pas l’absence d’un résultat Lean lié. Les six objets qui ont une correspondance formelle sont explicitement marqués comme historiques dans le JSON. FCL-003 et FCL-007 gardent uniquement le tag « CONJECTURE RÉFUTÉE »; les autres contre-exemples ne sont pas automatiquement qualifiés de conjectures fausses. Aucun écart de compte ou de famille n’a été trouvé.

Les deux annotations révisées sont correctement circonscrites. Pour FCL-062, G032 couvre le critère entier et l’écart strict dans le domaine indiqué, et G041 couvre le raccord au minimax causal sous le contrat d’action neutre et de machine commune; la construction cyclique historique reste non identifiée à cette réalisation compilée. L’ancien champ `OPEN` demeure dans la correspondance historique, désormais balisée comme telle, ce qui évite de l’interpréter comme le statut courant. Pour FCL-180, la portée générale à trois tours reste analytique, couvre les quatre branches indiquées et n’est pas présentée comme compilée. La note distingue correctement cette portée de la borne analytique de degré 32 pour les constantes asymptotiques avec paramètres fixés et classe CP, qui ne porte pas sur les optimiseurs à taille finie.

FCL-235 et FCL-261 gardent des sujets distincts malgré le même nombre 450 : FCL-235 rapporte des cartes finies rejetées pour marges impossibles, alors que FCL-261 conserve 450 obligations signées sans plafond parmi les obligations restantes. Les statuts et les identifiants ne sont pas confondus dans le catalogue.

## Points à régler avant soumission

1. **Rendre la provenance portable.** Le supplément cite de nombreux chemins relatifs au dépôt local, dont 1 350 pointeurs d’artefacts. Ils sont valides ici, mais ne constituent pas une référence durable dans un PDF envoyé seul. Joindre une archive versionnée des sources et certificats, ou remplacer les chemins par un dépôt pérenne et un DOI/identifiant d’archive; conserver les empreintes et les ancres nécessaires à la vérification.
2. **Vérifier la politique d’anonymat et de métadonnées.** Le champ auteur est vide, sans chemin absolu trouvé. Le texte expose cependant des noms de rôles de revue et des détails de processus internes (p. ex. Claude, Sol6.1Max, Luna Max et `root`). Ce ne sont pas en eux-mêmes des identités humaines établies, mais ils sont à neutraliser ou à déplacer dans un dépôt de provenance si la revue impose une évaluation en double aveugle.
3. **Décider du sort de six entrées bibliographiques non citées dans ce TeX.** Les 21 clés de bibliographie sont toutes présentes et les 15 clés citées ont une entrée; `aaronson`, `glasser`, `kubjas`, `maurer`, `vaudenay` et `zhang` ne sont pas appelées par une commande de citation dans le fichier. Les citer là où elles étayent le texte ou les retirer si la bibliographie doit être autonome. Elles peuvent rester si l’éditeur accepte une bibliographie commune avec le manuscrit compagnon.
4. **Aider le lecteur à distinguer les deux comptes de 450.** Les entrées détaillent déjà leurs objets respectifs. Une brève note de renvoi entre FCL-235 et FCL-261 réduirait le risque de lecture rapide qui les assimilerait.

## Limites de la revue

Je n’ai pas compilé le PDF, exécuté Lean, reconstitué les certificats exacts, ni relu intégralement les démonstrations. Les contrôles ci-dessus portent sur les empreintes, la copie du bloc archivé, l’index, les références, les étiquettes de portée et les pointeurs de provenance. La nouveauté externe des résultats demeure non établie par cette revue; les notes bibliographiques et audits d’antériorité du projet restent à lire et à citer selon les exigences de la revue.
