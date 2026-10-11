Ce lot fournit trois séparateurs rationnels exacts pour114−, A=a0=1,
k=r−b0∈{2,3}, dans le contexte hard10,t>1. Ils utilisent θ≥0 ; la
première boîte utilise aussi l'exposition t≤1+a−a². Les trois candidats
sont contre-vérifiés par deux agents indépendants. Le gel scientifique
final est décrit par manifest.json.

Le certificat canonique est certificate.json. check.py ne lance aucune
recherche : il reconstruit les compatibilités depuis le modèle catégoriel
gelé68_review, substitue les profils par expansion binomiale directe,
contrôle les divisions exactes en q, les trois couvertures rationnelles,
les2340coefficients stricts et les six identités inverses de base.

Reproduction avec sortie temporaire, sans réécrire les archives :

```bash
python3 -B -m experiments.round71_construct.check --output /tmp/round71_construct_check.json
```

audit.md expose les nécessités, les facteurs positifs et les limites.
session.md conserve les commandes, paramètres, échecs et durées. Les
quatre pilotes et leurs données restent archivés : exposure_pilot,
compatibility_pilot, elimination_pilot et separator_candidates. Le dernier
fixe les petits témoins utilisés par curate.py ; ce dernier exporte le
certificat sans recherche. Aucun script de découverte n'est importé par
le checker final.

Le résultat de cette feuille porte sur A=1,k2/3. La réduction des autres
branches et le raccord aux neuf cartes pures ligne relèvent des deux
preuves finales du dépôt.42cartes mixtes,158sans circuit,populations
absentes et raccord global restent distincts. Aucun noyau optimal à taille
finie, formalisation compilée, priorité historique ou percée majeure
externe n'est revendiqué.
