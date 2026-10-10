# Canonique T3 à deux groupes — lot29

Deux résultats exacts ciblent des réductions structurelles, sans prétendre
résoudre la rationalité globale générale :

- m14,T3,r5,q93mod135 : minimum global55473/20123, coefficient
  1010995425/86581058816. Son unique potentiel optimal a des contrastes
  différents selon les groupes, d'écart57/40246.
- m9,T3,r4,q6mod10 : minimum global56/27, coefficient2800/177147.
  Son polytope canonique possède néanmoins une arête de transport exposée,
  à14colonnes et7actives, avec transition irréductible xy+zu=0 et14projections
  distinctes. Le fan linéaire EP ne s'étend donc pas aux deux groupes.

La preuve `proofs/canonical_two_group_rationality.md` ajoute une rationalité
conditionnelle lorsque les deux couches sont restreintes à au plus un marqué
ou au plus un non marqué. Elle sépare cette hypothèse des optima globaux.
Le second contrôle m14 échoue à NX par46/45 : son certificat ne découle donc
pas de cette nouvelle classe suffisante proposée séparément par Claude.

```bash
python3 -B experiments/round29_canonical/reproduce.py
```

Python standard et Fraction, un enfant de calcul à la fois,460s maximum par
commande. `build.py` génère le certificat exact. `check.py` est autonome et
n'importe aucun constructeur, solveur ou checker. Il reconstruit2430cellules,
contrôle les arbres de connexité, les marges et équations inverses, puis
rejette18mutations. `freeze.py` produit le manifeste déterministe.

Les explorations conservées emploient des flottants uniquement pour découvrir
les contraintes actives ; leurs bornes finales sont rationnelles. Elles ne
sont pas nécessaires à la preuve ni relancées par la reproduction. L'archive
`failed_projection.json` conserve un échec de conversion dans un solveur ancien ;
le checker final rejette cette archive. Paramètres et commandes : `runs.md`.

Ni formalisation compilée, ni irrationalité globale, ni nouveauté historique
établie. Aucun fichier partagé ou antérieur modifié ; aucun commit.
