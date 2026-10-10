# Audit primaire31 — transport implicite et faisabilité de V

11 octobre2026. Lecture bornée, aucune conclusion de priorité historique.

## Transport multimarginal : antériorité explicite

Altschuler et Boix-Adserà, *Polynomial-time algorithms for Multimarginal
Optimal Transport problems with structure*, version4 du16juillet2022,
[texte primaire](https://arxiv.org/pdf/2008.03006), §4.1, théorèmes4.1/4.3,
pp15–17 : équivalence entre résolution du transport et oracle de coût
réduit ; récupération d'un sommet primal creux. Les auteurs attribuent
explicitement ce cadre aux résultats antérieurs. La génération de colonnes
est discutée séparément, sans garantir un nombre polynomial d'itérations.

Comparaison : la séparation du transport dans BX relève de ce cadre
classique. La formulation citée compte le nombre de marges et leurs
supports ; elle ne démontre pas à elle seule une complexité dans log(T).
La compression PB en huit comptes, l'oracle KP et la reconstruction de la
valeur extérieure sont des étapes supplémentaires de notre preuve.
Cela délimite la comparaison ; cela ne prouve pas la nouveauté de ces étapes.
Les autres sections et le papier associé de dureté n'ont pas fait l'objet
d'un audit intégral dans cette boucle.

## Sources proches toujours non vérifiées intégralement

Kiefer1961, *Optimum Experimental Designs V*, [notice Berkeley](https://digicoll.lib.berkeley.edu/record/112899?ln=en).
PDF direct refusé403 ; route nanna renvoie202 et zéro octet HTML. Les
fragments indexés ne remplacent pas la lecture. Kiefer1971 : résumé éditeur
seulement. Giovagnoli–Wynn1981, DOI10.1098/rspa.1981.0131 : accès ResearchGate
refusé403. Giovagnoli–Wynn1980 : éditeur403. Aucun contenu supposé.

## VF

La preuve utilise enveloppes convexes de comptes, inclusion-exclusion et
congruences élémentaires. Ces outils ne sont pas nouveaux. L'obstruction
porte sur les marges particulières IG, après réduction canonique PB.
L'audit présent ne tranche pas l'antériorité de cette classification ni son
importance externe. Les six exemples numériques et les facettes exactes
ne remplacent pas la preuve universelle de la famille CRT.

Nouvelle tentative ProjectEuclid pour Kiefer1961 : la route PDF renvoie
un iframe de protection ; son ouverture échoue. Aucun texte intégral obtenu.
Ce résultat négatif ne constitue pas une vérification du contenu.

## SA — un singleton porte toutes les variations internes

La réduction SA à un unique couplage invariant utilise la symétrisation
convexe déjà attribuée dans PB/UR et des marges orbitales. Le calcul
spectral est celui de B0 dans UR. La nouvelle conclusion interne est
l'optimalité globale de ce point uniforme dans les classes canoniques
extrêmes réalisables, y compris lorsque V est vide. Aucun audit primaire
couvrant cette formule particulière n'est disponible : nouveauté non établie.
