# Audit primaire — profils échangeables et grilles planes

10 octobre2026. Recherche bornée ; aucune preuve de priorité ni de portée
majeure. Les outils arithmétiques AF et de monotonie GN sont élémentaires.
Les preuves du dépôt distinguent profils fixés, minima globaux et seuils
entiers éventuels. Aucune formalisation compilée.

| Source primaire consultée | Passage lu et outil connu | Comparaison exacte |
|---|---|---|
| Kaibel–Ziegler, *Counting Lattice Triangulations*, [arXiv math/0211268v2](https://arxiv.org/pdf/math/0211268), 13décembre2002 | Introduction p.1 : triangulations fines d’une grille plane, triangles unimodulaires ; §2 p.4 : flips sur quadrilatères convexes. | La géométrie entière utilisée dans EP est classique. EP inclut une preuve élémentaire du lemme du triangle vide ; son application à la loi de moments et au dual IG est explicitée séparément. Ce texte compte les triangulations, pas les constantes IG. |
| Sion, *On general minimax theorems*, Pacific J.Math.8(1958), [texte éditeur](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-s.pdf), théorème3.4 et corollaire p.174 | Échange minimax sous convexité et semi-continuités, avec un domaine compact. | Même outil que RT–K ; P est compact. L’atteinte du potentiel vient en plus de la coercivité B0. Aucune nouvelle dualité annoncée. |
| Sagnol, *Computing Optimal Designs of multiresponse Experiments reduces to Second-Order Cone Programming*, [arXiv0912.5467v3](https://arxiv.org/pdf/0912.5467), §4.2, théorème4.3 pp.14–16 | Optimisation cᵀM(w)†c avec contraintes linéaires sur w ; traitement singulier sous condition d’image. | Le programme continu d’énergie est couvert par le cadre connu. EP identifie une sous-classe où une décomposition plane rationnelle suffit ; aucune rationalité générale du SOCP ne suit de ce cadre. |

L’original de Pick, *Geometrisches zur Zahlenlehre* (1899), a été repéré à
https://www.zobodat.at/pdf/Lotos_47_0311-0319.pdf mais son ouverture a retourné
403 : **texte non vérifié**, aucun contenu supposé. Le lemme élémentaire
intégré et le texte primaire Kaibel–Ziegler accessible suffisent à l’attribution
de l’outil de triangulation ; on ne revendique pas le théorème de Pick.

Requêtes ciblées : « empty lattice quadrilateral parallelogram unimodular
triangulation quadratic form integer grid rank one », « Pick1899 Geometrisches
zur Zahlenlehre original pdf », « rank one quadratic lattice triangulations »,
« rational c-optimal design second order cone Sagnol2011 ». Aucun résultat
absent de ces recherches n’est présenté comme preuve de nouveauté.
Les sources de Gale et de mixabilité déjà lues en boucle26 restent celles
des constructions de marges ; elles ne résolvent pas la rationalité générale.

La contribution candidate actuelle est la réduction EP à un éventail fini
de secteurs rationnels et son application aux profils IG échangeables.
La méthode calcule un profil fixé ; l’hypothèse que le minimum global
possède cette symétrie reste non établie. AF et GM-ext ferment d’autres
régimes globaux, sans résoudre les classes intérieures asymétriques.
