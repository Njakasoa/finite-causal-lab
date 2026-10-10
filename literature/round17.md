# Audit ciblé : coefficient binaire impair et variance de sous-ensembles

10 octobre 2026. Date UTC vérifiée par outil au début de la boucle.
Cible unique : BO, coefficient de q³(M_q−lambda_q) pour m=2, T impair
fixé, n=2q+1. Aucun audit intégral de la littérature n'est annoncé.

## Textes primaires consultés et matrice de comparaison

| Source et passage effectivement lus | Objet et portée | Rapport précis avec BO |
|---|---|---|
| [Sagnol, arXiv:0912.5467v3](https://arxiv.org/pdf/0912.5467), §4.2, théorème4.3 et preuve, pages imprimées14–16 | Plans approximatifs ; information somme de matrices positives, poids sous contraintes linéaires ; c-optimalité avec matrice singulière si estimabilité | Couvre le programme continu de BO/IG : L_B est une somme de matrices d'incidence positives et les degrés par couche sont linéaires. Ne donne pas, dans ce passage, l'identification à un écart de normes tensorielles entières ni sa période en q. Statut : outil utilisable, continu couvert. |
| [Fontana–Semeraro, arXiv:2205.12744v1](https://arxiv.org/pdf/2205.12744), §5, propositions5.1–5.2 et preuve, pages imprimées18–20 (PDF20–22) | Lois entières de moyenne fixée et sommes de Bernoulli ; minimum d'ordre convexe porté sur les entiers voisins de la moyenne | Couvre le choix du nombre J et sa variance tau(1−tau). BO ajoute les degrés conditionnels par couche, l'identité propre du Laplacien et la récupération entière. Statut : sous-problème scalaire couvert. |
| [Mutti–Semeraro, arXiv:2309.17346v3](https://arxiv.org/pdf/2309.17346), §3.1, propositions3.1–3.3, théorème3.1 et preuves en appendice B, pages imprimées9–11,26–28 | Lois de Bernoulli de marges1/2, sommes minimales en ordre convexe, support dans les deux couches centrales et représentation palindromique | B/2 appartient à cette classe. Cela replace le support et le complément dans une théorie connue ; la sélection selon le profil delta et l'inverse du Laplacien ne sont pas l'objectif des passages lus. Statut : famille ambiante couverte, comparaison spectrale partielle. |

Les trois sources concernent des lois ou plans statiques. Le contrat BO
est celui du labo : encodeur commun, toutes préparations et politiques
adaptatives, action avant observation, deux états persistants et horloge
externe. Aucun de ces passages n'énonce une garantie de composition de
transducteurs sous cette comptabilité. Ce constat local ne prouve pas
l'absence d'une réduction ailleurs dans les textes ou la littérature.

## Versions et limites d'accès

- Sagnol : version arXiv v3 datée du25novembre2010 ; article publié en2011
  selon l'audit round16. Le pied de titre PDF affiche aussi29octobre2018 :
  cette date de mise en forme n'est pas traitée comme une nouvelle version.
  La présente lecture porte sur le PDF arXiv et son théorème4.3.
- Fontana–Semeraro : dépôt v1 du25mai2022, titre PDF daté26mai2022.
  La notice de revue vérifiée annonce Bernoulli30(1),2024,825–850,
  DOI[10.3150/23-BEJ1618](https://doi.org/10.3150/23-BEJ1618).
  La preuve détaillée examinée ici est la prépublication ; aucun
  contrôle ligne à ligne de la version publiée n'est revendiqué.
- Mutti–Semeraro : v1 du29septembre2023, v2 du11février2025,
  v3 du18juin2025 ; titre PDF daté19juin2025. La notice institutionnelle
  indexée annonce JMVA212(2026),105545. L'ouverture directe de cette
  notice a renvoyé403 ; l'édition de revue reste non examinée.
  Un essai d'URL HTML v4 a renvoyé404 ; aucune v4 n'est supposée.

Les résultats de recherche sur Kiefer1975 et les plans en blocs ont été
des pistes bibliographiques, pas des preuves primaires examinées. Aucun
contenu technique ne leur est attribué comme vérifié ici. La référence
2504.17679 signalée dans Mutti–Semeraro reste une piste à lire.

## Conséquence pour les revendications

La variance minimale et le passage au complément ne sont pas présentés
comme nouveaux. BO est une spécialisation explicite du programme IG.
Son étape à distinguer est le lien exact entre profil discret, direction
propre, coefficient asymptotique et graines dans toute classe modulo T.
Le contre-exemple conservant marges et variance mais perdant l'équation
propre montre pourquoi le seul sous-problème scalaire ne suffit pas.

L'audit borné n'a pas identifié de passage donnant BO.1, mais il ne
certifie ni sa priorité ni son importance majeure. La conclusion reste
« preuve locale obtenue ; nouveauté non établie ». Aucun contact,
publication, paiement, dépôt distant ou nouvelle licence.
