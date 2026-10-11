# RB37 — catégorie singleton absente

Le lot indépendant certifie8 numérateurs génériques,24 ré-expansions et
33 630 coefficients rationnels non négatifs, dont6 312 nuls. Il rejette33
mutations et vérifie directement les trois identités stationnaires M3p=b3
après omission de la catégorie de population nulle. Aucun inverse4×4
artificiel ni division par la population absente n'est utilisé.

Domaine s=+1,a=1,l≥3,r≥4,c,h≥0,f=2/(3l),
g∈[4/(3r),(1−f)/2]. Le miroir traite s=−1 ; le complément couvre
dense/dense. Les degrés triangulaires3 ou4 sont enregistrés par bloc.
Le triangle auxiliaire conserve une variable inactive, ce qui couvre
tout le segment de fractions g en prenant v=0.

```bash
python3 experiments/round37_boundary_review/reproduce.py
```

La reproduction vérifie les empreintes, construit dans un dossier temporaire
et compare les octets du certificat et de la vérification sans écraser les
archives. Un seul enfant de calcul à la fois, délai inférieur à600secondes.
Python standard et Fraction exacts ; aucun module du constructeur root
n'est importé. Le générateur utilise une conversion binomiale directe ; le
checker reconstruit Cramer, homogénéise et ré-expanse les tables enregistrées.

Preuve : `proofs/rare_boundary_feasibility.md`, avec corollaire de rationalité
pour toutes les moyennes extérieures par RC32/RP. Aucune localisation sur V
n'est déduite lorsque A a une catégorie absente. Les témoins root restent
séparés de la preuve universelle. Nouveauté et importance majeure non
établies ; aucune formalisation compilée.
