# Round38 — exclusion universelle de la branche CH

Résultat : la branche dur1000/P10 en couche1, triangle110/101/011/P10 en
couche2, u=z,w=x,x>z>0,y=x−z²/x, avec huit catégories entières positives,
ne contient aucun point-selle global. Voir
[CU38](../../proofs/central_branch_universal.md).

L'obstruction est J=λC−2B(1−λ)²Q, où C=2B′A−BA′ et
Q=2[2λ+c(1−λ)/(3l)]B−A. La condition ST impose Q≥0 et le point-selle
impose C=0 ; le certificat prouve J>0 pour min(l,r)≥15. Il couvre les
deux signes, deux orientations de tailles et quatre triangles de marges.
Les 199 800 coefficients sont non négatifs, dont 189 676 positifs. Une
tranche strictement positive assure les bords utiles. Le complément fini
contient 44 616 profils entiers formels, dont 2 983 supports faisables :
leurs 14 915 coefficients de Bernstein de C sont strictement positifs.

Le constructeur utilise les normes/produits de paires ; check.py n'importe
aucun constructeur et reconstruit depuis les quinze orbites. Il contrôle
les marges séparées, les identités de changements de base, la liste entière
finie et 26 mutations. certificate.json.gz est du JSON rationnel exact
compressé avec gzip standard. Le manifeste protège sources, résultats,
échecs et prémisses historiques.

```sh
python3 -B experiments/round38_central/reproduce.py
```

Options : --report chemin.json pour déplacer le rapport, --check-only pour
le contrôle indépendant complet sans régénérer le constructeur. Le mode
normal régénère aussi le certificat et exige une identité octet par octet.
Durées observées avant gel : construction 123 s, vérification 29 s. Chaque
programme a une alarme interne de 570 s ; aucun calcul parallèle.

Les diagnostics et tentatives négatives sont conservés séparément. Le
contre-exemple au seul signe C>0 concerne des profils entiers formels ;
leur réalisation CP n'est pas établie. CU38 couvre volontairement ce domaine
plus large que les classes CP. Il n'exclut aucun autre support par
localisation implicite et ne résout pas la rationalité centrale générale.
Nouveauté historique et formalisation compilée non établies.

cc38_review.md conserve la revue conceptuelle des témoins centraux distincts
construits par le parent ; ces témoins ne sont pas des prémisses de CU38.
