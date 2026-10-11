# Revue indépendante du tour59

Verdict favorable à O59 : la restriction universelle y=0 est fausse,
même avec huit catégories strictement positives. Deux certificats rationnels
connexes sont vérifiés indépendamment ; VO19 est aussi contrôlé pour mémoire.

Commande depuis la racine du dépôt :

```sh
python3 -B experiments/round59_review/check.py --output /tmp/round59_review_replay.json
```

Le vérificateur lit uniquement les certificats JSON des tours58et59 et utilise
Python standard. Il ne charge aucun constructeur, vérificateur antérieur ou
solveur. `verification.json` conserve la sortie de référence ;
`complement_certificate.json` donne le témoin dérivé de NS58. Le relèvement
cartésien couvre les cellules étiquetées sans les énumérer individuellement.

Voir `review.md` pour la portée globale et l'unicité, `complement_notes.md`
pour les congruences et le changement de coordonnée. Aucune nouveauté
historique, formalisation compilée ou amélioration de DG54 n'est annoncée.
