# Audit ciblé du 10 octobre 2026 — irrationalité d'un profil fixé

Cible unique : IP, réalisation exacte d'une énergie irrationnelle dans le
polytope spécifique IG à trois tours. La nouveauté historique reste non
établie. Le degré algébrique supérieur à un en optimisation conique est
antérieur ; l'application aux profils minimisant globalement IG reste ouverte.

## Textes primaires examinés

| Source, version et passage | Énoncé utile et comparaison | Statut |
|---|---|---|
| Guillaume Sagnol, *Computing Optimal Designs of multiresponse Experiments reduces to Second-Order Cone Programming*, [arXiv0912.5467](https://arxiv.org/abs/0912.5467), PDFv3 du25novembre2010 ; Journal of Statistical Planning and Inference141(5)(2011),1684–1708 ; §4.2, théorème4.3 et preuve, pp14–16duPDF | Minimisation de cᵀM(w)†c sous w≥0,Rw≤b ; cas singulier sous condition d'image. Réduction SOCP et estimateur optimal. Avec M=L_B et les égalités de marges converties en deux inégalités, notre énergie à profil fixé entre dans ce cadre. Le formalisme continu n'est pas nouveau. Le passage lu ne donne pas notre profil quartique ni sa faisabilité CP. | Outil antérieur couvrant le programme continu ; pas un audit complet de tous les exemples de design. |
| Jiawang Nie, Kristian Ranestad, *Algebraic Degree of Polynomial Optimization*, [notice SIAM](https://epubs.siam.org/doi/10.1137/080716670), SIAM J. Optimization20(1),485–502, publication en ligne29avril2009 ; [texte auteur](https://mathweb.ucsd.edu/~njw/PUBLICPAPERS/polyoptdeg_siopt5.pdf), introduction, §2, §3.2–3.3 et exemple3.3 | Degré des équations critiques sous hypothèses de généricité, spécialisation aux programmes quadratiques et SOCP. Les contraintes très structurées d'IG ne sont pas des données génériques ; ces formules ne calculent donc pas directement le degré de notre exemple. Le phénomène algébrique et les outils d'élimination sont antérieurs ; exemple3.3 : SOCP de degré48. | Antécédent général proche ; aucun argument de nouveauté fondé sur le seul degré4. |
| Erling D. Andersen, [*Complexity of solving conic quadratic problems*](https://erlingdandersen.blogspot.com/2013/11/complexity-of-solving-conic-quadratic.html), billet auteur novembre2013 | Rappelle explicitement que l'optimum conique quadratique peut être irrationnel, contrairement au programme linéaire rationnel. Source primaire d'explication, pas article de validation d'IP. | Contexte connu, aucune priorité attribuée au labo sur l'irrationalité conique. |

La notice de Sagnol doit être distinguée du cartouche technique du PDF qui
porte un horodatage de génération2018 : la version arXiv citée est celle de2010.
Le cadre causal d'IG (préparations et politiques universelles, mémoire finie,
action avant observation) n'est pas un quantificateur de ces textes de design.
L'identification au programme d'énergie et la récupération entière appartiennent
aux preuves du labo ; elles ne rendent pas nouveaux les outils de design.

## Recherche bornée et limites

Requêtes exécutées : `c optimal design multiresponse irrational weights rational
matrices square root Sagnol`, `"c-optimal" "irrational"`, `"optimal design"
"irrational weights" rational`, `Nie Ranestad algebraic degree polynomial
optimization second order cone programming 2009 pdf`.
Des notices de *Removing inessential points in c-and A-optimal design* et de
*Constructing optimal designs with constraints* ont été repérées sans examen
de leur texte complet : elles restent non vérifiées pour notre cible.
Une recherche sans correspondance n'est pas une preuve de priorité.

IP est une réfutation interne vérifiée de la rationalité de tous les profils
CP, avec certificat global sur54cellules. Le contraste T2/T3 a une preuve
interne (TR puis IP). La portée majeure du résultat et son originalité restent
ouvertes. Six tentatives équilibrées m8T3r3 donnent des optima rationnels ;
ce lot fini n'exclut aucun exemple irrationnel global dans une autre classe.


## Complément RT–K proposé par Claude

Maurice Sion, *On general minimax theorems*, Pacific Journal of Mathematics8(1)
(1958),171–176, [texte primaire](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-s.pdf).
Théorème3.4 et corollaire de la page174 lus : convexité, semi-continuités
appropriées et compacité d'un des deux domaines autorisent l'échange minimax.
Dans RT, P est compact, f affine en B et concave continue en h. L'atteinte
du maximum utilise en plus la coercivité fournie par B0, démontrée séparément.
Ce minimax est un outil classique, pas une nouveauté du laboratoire.
Le critère de factorisation prolonge MF/AO/SQ ; sa conséquence en dimension
invariante≤2, ou3avecmodfixé, est prouvée dans invariant_profile_rationality.md.
Aucun audit complet de la priorité de ce corollaire spécifique n'est annoncé.
