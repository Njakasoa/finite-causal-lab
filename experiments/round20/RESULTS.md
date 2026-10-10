# Boucle 20 — résultats et reproduction

La famille FC couvre tous les entiers pairs r>=2, T=3, m=2r+1 et
q≡1+3r/2 modulo3r(r+1)/gcd(r+2,6). Un sommet marqué force une covariance
incompatible avec l'égalité scalaire, malgré une face de variance non vide.
Les graines et incréments entiers sont construits explicitement.

La preuve FX calcule le minimum GLOBAL de l'énergie pour tous r pairs>=4 :

    C(r)=3r²(r+1)²(108r⁴+5r³−160r²−28r+48)
         /[16(2r+1)^5(12r⁴+13r³−12r²−18r−4)].

Un témoin sur neuf orbites, un inverse explicite et treize inégalités duales
excluent tous les concurrents, même non symétriques. Les autres profils sont
strictement plus coûteux. La limite entière requiert IG/FC et l'ordre des
limites epsilon fixé, q→infini, epsilon→0. r=2 conserve le résultat VO.

Le certificat symbolique contrôle 29 signes par coefficients translatés,
avec dénominateurs positifs. Un vérificateur indépendant établit les identités
par une borne de degré352 et353 évaluations exactes distinctes. Cette étape
est une preuve d'identité polynomiale universelle, pas une extrapolation.
Une seconde revue indépendante compare directement les coefficients de86
identités et contrôle16polynômes de signe ; son script est conservé dans
round20_family/review_coefficients.py et exécuté par la reproduction.
Les tests incluent huit corruptions rejetées, un contrôle valide et la
vérification de la contribution Claude. Aucune formalisation compilée.

Commandes, chaque calcul borné à590s :

```bash
python3 -B experiments/round20/explore_family_optimum.py /tmp/fresh-face-optima.jsonl
python3 -B experiments/round20/symbolic_face.py /tmp/fresh-symbolic-face.jsonl
python3 -B experiments/round20/symbolic_family.py /tmp/fresh-family.json
python3 -B certificates/forced_family_exact.py /tmp/fresh-family.json
python3 -B experiments/round20/audit_claude.py
python3 -B -m unittest discover -s tests -p test_forced_family_exact.py -v
python3 -B -m experiments.round20.reproduce
```

Les deux premières commandes sont exploratoires ; leurs journaux et résultats
restent archivés. Les candidats aux extrémités et au milieu de la face ne
passent pas le dual global pour r>=4. La construction intérieure résout ce
problème. Les coefficients de dérivée, y compris leurs discriminants, sont
conservés ; aucune conclusion d'irrationalité n'en est tirée.

Le lot Sol6.1Max est conservé dans round20_family, avec huit valeurs de r,
92332 cellules de face,3032 incidences marquées,1465 cellules de graines et
incréments,84 cellules du contrôle négatif et cinq mutations rejetées.
Ces instances seules ne prouvent pas la famille infinie : FC est analytique.

Claude Opus5.5High, via CLI WSL sans outils, fournit le lot quantitatif QC.
Son modèle servi est confirmé par modelUsage ; délai540,797s<590s. Seuls
la tâche et les deux documents explicitement autorisés lui ont été envoyés.
La borne réciproque et le gradient à cinq variables sont audités dans QC.5
et claude_verification.json. Le cas d'égalité incorrect est corrigé ; les
attributions non vérifiées ne sont pas utilisées. Réponse brute préservée.

Les premières commandes de reprise utilisaient `python`, absent sur cet hôte.
Aucun calcul n'a été exécuté par ces appels ; `python3` a ensuite produit
le rapport universel valide. L'argument de degré a été clarifié avant la
validation en réduisant explicitement N,D aux fractions élémentaires incluses.

Nouveauté et importance majeure non établies ; voir literature/round20.md.
