# Famille de covariances forcées — contrôles exacts

La preuve analytique `proofs/forced_covariance_family.md` traite toute la
famille T=3, m=2r+1, r pair>=2, q=1+3r/2 modulo
3r(r+1)/gcd(r+2,6). Elle donne un profil minimal unique à symétries près,
une face réalisable de variance minimale et un défaut propre positif
indépendant des poids. Le cas r=2 est VO ; aucune nouvelle priorité,
importance majeure ou formalisation compilée n'est établie.

`build.py` construit les objets finis. `verify.py` ne l'importe pas et
recalcule les degrés et covariances par Fraction, en développant chaque
cellule physique du témoin rationnel. Il vérifie également toutes les
cellules centrales incidentes au bas marqué, même si elles n'appartiennent
pas au témoin. Les graines entières et incréments sont contrôlés séparément
de la face rationnelle ; aucune optimalité énergétique de ce témoin n'est
annoncée.

Les huit valeurs r=2,4,6,8,10,12,14,20 couvrent 92 332 cellules rationnelles
positives, 1 465 cellules de graines et d'incréments comprimés, et les deux
branches g=2,6 de la période. Les chiffres concernent des cellules, non des
lois conditionnelles complètes ou des noyaux optimisés.

Le contrôle négatif m=5,T=3,r=2,q=2 modulo9 a le même type de forçage local,
mais un défaut nul ; ses 84 cellules vérifient l'équation propre complète.
L'exclusion des r impairs concerne seulement les fractions proposées.
Les échecs et l'erreur de lecture initiale sont conservés dans `failures.json`.
`check_mutations.py` rejette cinq corruptions ciblées. L'une est un véritable
échange de quatre cellules qui conserve tous les degrés par couche et la
variance, mais détruit l'équation propre ; ses poids et son résidu 1/180
sont archivés dans `mutations.json`.

Commandes locales, bibliothèque Python standard uniquement :

```bash
python3 -B experiments/round20_family/build.py --output experiments/round20_family/certificate.json
python3 -B experiments/round20_family/verify.py experiments/round20_family/certificate.json
python3 -B experiments/round20_family/reproduce.py --report experiments/round20_family/reproduction.json
python3 -B experiments/round20_family/check_mutations.py --output experiments/round20_family/mutations.json
```

La première commande exige que le fichier de sortie n'existe pas : elle
préserve les archives. La troisième régénère dans un dossier temporaire
de ce sous-répertoire, compare les octets, puis exécute le vérificateur
distinct. Un seul processus enfant est lancé à la fois, avec échéance totale
de 590 secondes. Paramètres, empreintes et commandes figurent dans
`manifest.json` ; la validation finie ne remplace pas la preuve universelle.

Validation locale : vérificateur PASS ; reproduction PASS en 1,725 seconde,
209 935 octets identiques, SHA256
`7c98f7a075571f51cb787673acedd30db368f0cf7b7649e54a14c3ea631655d2` ;
cinq corruptions rejetées. Aucun test global du dépôt ni formalisation
compilée n'est attribué à ce lot.

