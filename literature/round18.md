# Audit ciblé — correction arithmétique et cas ternaire à quatre tours

10 octobre 2026, UTC vérifié. Cible : AC et TF, n=3q+1,m=3,T=4.
Les versions et passages ci-dessous sont consultés en texte intégral ;
aucun audit exhaustif de la littérature ou des versions publiées n’est annoncé.

| Texte primaire et localisation | Résultat examiné | Comparaison et statut |
|---|---|---|
| [Sagnol, arXiv:0912.5467v3](https://arxiv.org/pdf/0912.5467), §4.2, théorème4.3, pp.14–16 | C-optimalité avec contraintes linéaires, y compris information singulière quand le contraste est estimable | Couvre l’optimisation continue de l’énergie inverse de IG. Les matrices d’incidence donnent les contributions positives et les marges sont linéaires. Ne donne pas dans ce passage le coefficient ternaire entier. Outil couvert. |
| [Fontana–Semeraro, arXiv:2205.12744v1](https://arxiv.org/pdf/2205.12744), §5, propositions5.1–5.2, pp.18–20 | Minimum d’ordre convexe des lois entières de moyenne fixée, support sur les deux entiers adjacents | Couvre le sous-problème scalaire utilisé dans AC. La preuve élémentaire par z(z−1)≥0 n’est pas présentée comme nouvelle. Les degrés par couche, l’équation propre et la récupération entière sont des contraintes supplémentaires de TF. |
| [Cossette–Marceau–Mutti–Semeraro, arXiv:2504.17679v2](https://arxiv.org/pdf/2504.17679), §4.1, théorème4.1 et propositions4.1–4.2, pp.11–13 ; proposition5.1 et théorème5.1, pp.24–25 | Lois Bernoulli de marges prescrites, dépendance négative extrémale, support sur couches adjacentes ; comparaison avec ordre supermodulaire | Donne une famille voisine et des contraintes de dépendance. Le compte haut de B/3 a marges1/3, mais TF fixe également des degrés conditionnels et des contrastes entre deux états bas. Aucun transfert automatique d’une variance scalaire à l’énergie inverse. Famille ambiante partiellement couverte. |

La [notice arXiv](https://arxiv.org/abs/2504.17679) donne dépôt24avril2025,
v2 du7mai2025 ; le titre du PDF porte8mai2025. Aucune édition de revue
n’est vérifiée ici. Pour les deux autres textes, les historiques de versions
et limites d’accès déjà consignés dans `round17.md` restent applicables ;
les PDF et passages indiqués ont été rouverts durant cette boucle.

Les objets de ces passages sont statiques. Le contrat TF impose un encodeur
et un simulateur communs, toutes préparations et politiques adaptatives,
action avant observation et toute mémoire persistante comptée dans3états.
Le lien au succès opérationnel provient des preuves antérieures du labo.
Ces différences ne constituent pas à elles seules une preuve de nouveauté.

La contribution locale est une formule explicite pour une nouvelle classe
de paramètres du programme IG, avec graines et contrôle propre exact.
L’audit attribue la variance entière et la c-optimalité à leurs antécédents.
La priorité et l’importance scientifique majeure restent non établies.
