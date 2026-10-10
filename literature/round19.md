# Audit ciblé : variance scalaire et énergie inverse sous contraintes

10 octobre 2026. Textes primaires accessibles, versions et passages vérifiés.
L’audit prolonge round18 ; il ne remplace pas une recherche exhaustive et
n’établit ni priorité ni percée majeure.

| Source primaire et version | Passage examiné | Ce qui est déjà couvert | Différence avec VO et SC |
|---|---|---|---|
| Guillaume Sagnol, [Computing Optimal Designs of multiresponse Experiments reduces to Second-Order Cone Programming](https://arxiv.org/pdf/0912.5467), v3 du 25 novembre 2010, v1 du 30 décembre 2009 | §4.2, théorème4.3 et preuve, pages PDF15–17 | Minimisation d’une forme quadratique inverse sur des matrices d’information avec contraintes linéaires ; singularité admissible si la cible appartient à l’image ; formulation conique et dualité | La méthode de VO.5 est un outil connu de c-optimalité. Les incidences centrales, les profils entiers et la récupération dans une classe de q sont des données additionnelles de notre problème. Aucun théorème général nouveau d’optimisation n’est revendiqué. |
| Hélène Cossette, Etienne Marceau, Alessandro Mutti, Patrizia Semeraro, [Extremal negative dependence and the strongly Rayleigh property](https://arxiv.org/pdf/2504.17679), v2 du 7 mai 2025, v1 du 24 avril 2025 | §4.1, théorème4.1, propositions4.1–4.2 et preuves, pages PDF11–13 | Caractérisation des sommes de Bernoulli minimales pour l’ordre convexe, support sur deux niveaux voisins et polytope correspondant ; lien à la contre-monotonie des sommes | Ces énoncés concernent une somme scalaire et ses marginales. Ils ne permettent pas de supprimer l’équation propre dans notre énergie inverse. VO garde même la variance minimale à l’optimum énergétique ; il réfute la suffisance du seul minorant scalaire pour atteindre AC. |
| Roberto Fontana, Patrizia Semeraro, [High dimensional Bernoulli distributions: algebraic representation and applications](https://arxiv.org/pdf/2205.12744), v1 du 25 mai 2022 | Proposition5.2 et preuve, pages PDF21–22 ; examen conservé depuis round18 | Loi de somme minimale pour l’ordre convexe sur les entiers voisins de la moyenne | La variance minimale de AC relève de cet outil connu. SC ajoute les covariances orthogonales nécessaires à la direction propre ; cette reformulation linéaire utilise des outils standard et n’est pas annoncée nouvelle. |

Les dates ci-dessus sont celles des versions arXiv ; aucune date de publication
en revue n’est inférée. Les pages de notices ont été contrôlées à nouveau dans
cette boucle. Pour les deux premières sources, les passages complets ont été
relus avant la construction finale. Fontana–Semeraro reste une dépendance
auditée de round18, dont le passage et la version ont été retrouvés ici.

## Objet précis encore candidat

VO traite m5,T3,r2,q≡4 modulo9 : toutes les distributions limites du profil
minimal échouent à rendre le profil propre sur la face de variance minimale,
alors que cette face est non vide. Une borne duale sur les90cellules et un
réalisateur rationnel donnent C=11502/978125. La récupération entière donne
la constante asymptotique du problème opérationnel sous le contrat IG.

L’argument repose sur une incidence marquée dont la covariance est forcée
à une valeur incompatible avec l’équation propre. Ce fait est plus fort que
le contre-exemple antérieur d’un mauvais témoin particulier. Aucun passage
examiné ne donne cette constante ou ce cas d’incidence. Cela ne prouve pas
leur absence de la littérature, ni leur intérêt majeur. La symétrisation,
Farkas et la dualité sont des outils attribués, pas des contributions nouvelles.

Le contrat reste : un encodeur et un transducteur communs à toutes préparations
et politiques, action avant observation, m états persistants, horloge externe,
pas de graine extérieure persistante. Aucun de ces textes n’est utilisé comme
preuve d’une garantie de composition adaptative nouvelle.

Prochaine cible d’audit : critères d’équivalence de c-optimalité avec contraintes,
symétrisation de plans et rigidité des couplages extrémaux, au voisinage précis
de l’incidence forcée VO.3. Pas d’extension quantique à ce stade.
