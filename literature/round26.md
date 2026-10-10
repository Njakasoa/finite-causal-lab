# Audit primaire — égalité de norme et tables binaires

10 octobre 2026. Recherche bornée, pas une preuve de priorité. Les textes
ci-dessous ont été ouverts et les passages indiqués lus. Aucune source
inaccessible n'est utilisée. Aucun assistant formel n'a compilé PG ou EF.

| Texte primaire et passage | Résultat lu | Rapport précis avec PG/EF |
|---|---|---|
| De Loera, Kim, Onn, Santos, *Graphs of Transportation Polytopes*, [arXiv:0709.2189v2](https://arxiv.org/pdf/0709.2189), introduction pp.2–4, §2.1 pp.7–8 | Définitions des transports axiaux à une marge par indice et planaires à deux indices ; tableau3 pour le cas axial 2×2×2 ; description des sommets par bases. | Le polytope PG est exactement axial 2×2×2, de dimension4. Énumérer ses bases est classique. La description de son enveloppe entière par les deux coupes est prouvée ici sans lui attribuer de nouveauté. Le théorème1.4 sur le cas PLANAR 2×2×n ne donne pas l'intégralité de notre cas axial. |
| Chen, Peng Liu, Yang Liu, Ruodu Wang, *Ordering and Inequalities for Mixtures on Risk Aggregation*, [manuscrit du 22 juin2021](https://sas.uwaterloo.ca/~wang/papers/2021Chen-Liu-Liu-Wang-MF.pdf), §8.2, proposition8.3 p.23 | Des Bernoulli de paramètres prescrits admettent une somme constante si et seulement si leur somme de paramètres est entière. | Cette mixabilité à une somme fixe ne garantit pas les incidences conjointes type/marquage de chaque mode. EF construit simultanément les deux cardinalités et les marges de catégorie. Le contre-exemple cube conservé montre pourquoi une simple condition de moyennes ne suffit pas. |
| David Gale, *A theorem on flows in networks*, Pacific J.Math.7(1957), [texte éditeur](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-p.pdf), remarque p.1078 et §3 pp.1079–1082 | Intégralité des flots à données entières ; faisabilité des matrices binaires à marges prescrites. | Outil classique du constructeur CP réutilisé pour les graines. Le certificat des graines ne remplace ni les couplages de couches ni la régularisation IG. |

La contribution démontrée dans le dépôt est l'application conjointe :
réduction PG à huit comptes, vérification analytique universelle des deux
coupes pour les paramètres IG, puis égalité globale EF. L'audit ne démontre
pas que cette application n'existe pas ailleurs. La rationalité de toutes
les constantes globales reste ouverte.

Requêtes utilisées : « 2 x 2 x 2 integer hull transportation », « 2×2×2 parity
polytope », « three-way one-marginals vertices 2 », « 2x2x2 axial polytope »,
« axial transportation half-integral », « Graphs of transportation polytopes
De Loera Kim Onn Santos pdf », « 2x2x2 Gomory ». Le survol de la synthèse
De Loera–Kim *Combinatorics and Geometry of Transportation Polytopes*
a servi d'orientation ; aucun résultat non lu dans un texte primaire n'est
présenté comme un antécédent vérifié. Les définitions et distinctions du
papier primaire suffisent à empêcher une attribution erronée d'intégralité.
