# Audit contradictoire — profil global et support constant

10 octobre2026. Cible principale : portée précise de PB, puis conséquence
constructive CS (un optimum sur16orbites). La rationalité du profil canonique
noncommensurable reste la question déléguée. Les outils généraux ne sont pas
revendiqués comme nouveaux ; ni absence de résultat ni accès manquant ne
constitue une preuve de nouveauté.

## Trois antécédents effectivement examinés

| Texte primaire et localisation | Objets, quantificateurs et portée | Comparaison précise avec PB/CS |
|---|---|---|
| Giovagnoli–Pukelsheim–Wynn, *Group invariant orderings and experimental designs*, JSPI17(1987),159–171, DOI10.1016/0378-3758(87)90109-1. [Texte intégral DNB](https://d-nb.info/1275986579/34), §§2–5 lus, notamment théorèmes3–5 pp162–169. | Majorisation par groupes, matrices d'information, paramètres estimables et modèles linéaires. Le théorème5 améliore la matrice des contrastes d'un plan en moyennant les permutations de sa matrice de poids. | Couvre les outils de symétrisation et de comparaison convexe. PB doit encore justifier ses populations, la dilation et le retour aux degrés entiers sous deux marges de couche. Ce passage n'est pas un énoncé du théorème5. Aucun contrat causal, mémoire de transducteur ou limite IG n'est formulé ici. Comparaison de l'application entière : à approfondir. |
| Sagnol, *Computing optimal designs of multiresponse experiments reduces to second-order cone programming*, JSPI141(2011),1684–1708, [arXiv0912.5467v3](https://arxiv.org/pdf/0912.5467), §4.2 théorème4.3 pp14–16, relu avec l'audit16. | Minimise cᵀM(w)†c sous contraintes linéaires sur les poids, y compris les matrices singulières estimables. | Couvre exactement notre programme continu à profil fixé par la correspondance de literature/round16.md. Ne détermine pas le profil entier canonique. CS spécialise ensuite une réduction classique de support à une dimension rendue uniformément bornée par PB. Pas de nouvelle dualité SOCP revendiquée. |
| Pukelsheim–Rieder, *Efficient rounding of approximate designs*, Biometrika79(1992),763–770, [PDF auteur](https://www.math.uni-augsburg.de/htdocs/emeriti/pukelsheim/1992c.pdf), introduction et §§2–3 pp763–765 lus en28. | Arrondit les poids d'un plan approché sur support fixé ; contrôle d'efficacité selon les critères. | Un arrondi approché avec perte contrôlée ne donne pas à lui seul PB, comparaison exacte de tous les profils CP. CS conserve des marges rationnelles sur un support d'orbites et distingue optimum algébrique et approximants rationnels. Différence de problème explicitée, priorité historique non démontrée. |

Les plans statistiques ci-dessus ne sont pas des protocoles adaptatifs à mémoire
bornée. Leur utilisation dans IG est une réduction mathématique du programme
limite ; elle ne leur attribue aucune garantie de composition causale.
Le travail GPW est publié en1987 ; le dépôt Augsburg est daté2017 et les dates
récentes des moteurs sont des dates d'indexation, pas de publication scientifique.
Le [dépôt institutionnel](https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/year/2017/docId/14770)
identifie le fichier comme postprint. Sa récupération directe a échoué ; la
copie DNB complète a permis la lecture. Aucun corrigendum vérifié dans ce lot.

## Algorithmes et borne de support : outils classiques

[Basu–Pollack–Roy, deuxième édition](https://www.cs.umd.edu/~gasarch/COURSES/752/S26/slides/AlgorithmsInRealAlgGeom.pdf),
algorithme13.2 pp513–514, théorème13.11 p514, théorème14.16 pp549–550 et
algorithme14.9 p556 : passages lus. Les représentations univariées de sampling
ont un degré borné en dimension et degré d'entrée fixés ; la suppression des
infinitésimaux fournit des points réels. CS applique ce sampling sur Q(E) à
l'ensemble des maximiseurs, après UD. L'extension du corps reste de degré
absolument borné. Les algorithmes sont connus et ne sont pas exécutés ici.

La suppression d'une colonne par dépendance linéaire positive/négative est
l'argument classique des solutions basiques non négatives (forme conique de
Carathéodory). CS en donne la courte preuve, sans lui attribuer de nouveauté.
L'apport candidat est le lien entre profil canonique IG, rang≤12des marges,
potentiel≤5dimensions et témoin global≤16orbites après complémentarité. La constante16 n'est pas
prouvée minimale parmi tous les supports optimaux.

## Accès incomplets, non utilisés comme preuves

Kiefer1961 *Optimum Experimental Designs V*, pp381–405 : nouvel essai des
liens officiels ProjectEuclid PDF et accountAjax, puis Berkeley nanna ;
erreurs internes ou pageHTML. Seuls les extraits indexés et la notice déjà
consignés en28 sont disponibles. Kiefer1971 *The Role of Symmetry and
Approximation in Exact Design Optimality*, pp109–118 : résumé éditeur seul.
La page Springer de ses *Collected Papers III* identifie l'édition1985 et
le retirage2015 mais ne donne pas ici le chapitre intégral. Les expressions
averaging et patchwork de sa préface ne suffisent pas à identifier un théorème.

Giovagnoli–Wynn1980, *A majorization theorem for the C-matrices of binary
designs*, JSPI4,145–154 : accès ScienceDirect en échec. Giovagnoli–Wynn1981,
*Optimum continuous block designs*, Proc.Roy.Soc.A377,405–416 : résumé et
extraits indexés auteur, ouverture intégrale en échec. Le théorème5de GPW1987
étudié ci-dessus sert de source directement examinée, sans prétendre avoir lu
le théorème7du texte1981 qu'il cite. Kiefer1975 patchwork identifié via DOI
10.1214/AOS/1176343002 : corps non audité. Ces lacunes restent explicites.

Requêtes bornées : titres exacts Kiefer1961/1971 ; Kiefer collected papers
symmetry ; optimal design population majorization replication ; C-matrices
binary designs ; group invariant orderings experimental designs ; optimum
continuous block designs ; patchwork exact design ; Sagnol support ; BPR
sampling minimizer. Pas d'accès privé, paiement ou contact externe.

Conclusion : PB/CS constituent une différence mathématique précise dans le
corpus directement examiné, mais l'audit des antécédents proches reste incomplet.
Aucune nouveauté historique ou percée majeure externe n'est annoncée.

NX utilise seulement les lois disjointes de trois événements lorsque la somme
de leurs probabilités est≤1, puis des programmes quadratiques rationnels sur
un recouvrement polyédrique. Ces outils ne sont pas nouveaux. Le critère sous
les deux marges de couche est un résultat de cette session ; sa priorité n'a
pas été établie par un audit exhaustif. L'arête nonfactorisée de Sol est un
obstacle à une méthode, non une preuve de nouveauté ou d'irrationalité globale.
