# Contrelecture79 — avis favorable sous contrat de strate

Avis : **favorable à la proposition conditionnelle de R79**. La preuve
stable `experiments/round79_reduction/proof.md` et le code `verify.py` ont
été lus indépendamment. Aucun bug bloquant n'a été trouvé avant le contrôle
unique du constructeur. Son canonique `verification.json` est ensuite lu :
PASS en0,08628071399289183s. Ce contrôle n'a pas été exécuté par le relecteur.
Aucun fichier78 n'est modifié et aucun calcul mathématique propre n'est lancé.

## Portée approuvée

Fixer un profil canonique entierCP/A2S1, T=3,k=1, huit populations positives,
c,h>0 ; conserver IG/PB, action avant observation, un encodeur/transducteur
commun, label seulement initial, m états persistants, horloge externe et
aucune graine persistante gratuite. Supposer hard1000 strict, un vrai motif
dur SP51, et le support doux113,161,164 ou165. Toutes les cellules déclarées
restent tendues dans le même dual de leur couche, même à masse nulle.

S'il existe une selle complète de cette strate, les contrastes, potentiels
physiques, masses et énergie appartiennent à un même corps réel de degré≤6,
et les prix complets peuvent être choisis dans ce corps. La normalisation
est Mp=b ; une division ultérieure par une racine carrée n'est pas couverte.
Cette assertion ne construit pas de selle et ne prouve aucune borne de degré
sur tous les motifsCP. Elle n'ajoute aucun alignement à164/165.

## Points de preuve contrôlés

Les quatre circuits doux donnent respectivement2zy,2zY,2z(y-w),2z(y-w),
Y=y-x+z+u-w. Comme z>0, leur exposition impose un hyperplan rationnel W.
Le noyau marginal est de dimension1, sans direction douce supplémentaire.
La même variation de coût est conservée après la projection physique : les
termes de décalage s'annulent par les marges. Les signes énergétiques sont
Dh=-(c/3)EH et Ds=-(h/3)ES, conformément à l'énergie primaire.

Le polytope des seules masses est le produit de deux intervalles rationnels
fermés ; les masses de direction nulle sont contrôlées. Sa projection enθ
reste donc rationnelle, y compris au singleton. Cette propriété ne porte pas
sur l'ensemble ensuite filtré par les coûts réduits et la stationnarité.
Sur W, la polarisation du circuit doux donne LᵀDsL=0. Pour chaqueθ dans la
projection marginale, un relèvement faisable permet d'appliquer SG77 ; ainsi
le pinceau4D G(θ) est PD sur tout l'intervalle, bords compris.

La stationnarité restreinte laisse un résidu normal r=a n. Puisque ny=1 et
DsLv=-(h/3)z n, la formuleτ=ry/((h/3)z) restitue de façon unique la cinquième
équation. Le dénominateur est strictement positif. C'est seulement après ce
raccord que SG77.13c restitue les huit équations catégorielles. La formule ne
garantit pas à elle seule queτ appartienne à son intervalle de masses.

Cramer donne det G de degré≤4 et quatre numérateurs de degré≤3 ; le circuit
dur fournit NᵀHN=0 de degré≤6. Si ce polynôme était nul identiquement, la
convexité donnerait Hv=0. Or Dhp normal àW impose u=z=0 pour W=ker y ou
ker(y-w), et u=z=x pour W=ker Y. Ces alternatives violent la branche stricte,
indépendamment des six motifs durs. Cela exclut le cas plat dans les24
compressions et justifie le polynôme non nul. Une projection singleton
fixeθ rationnel et rend aussiτ et les potentiels rationnels. Le circuit dur
reste une égalité aux bords, issue de l'exposition déclarée, sans argument
d'Euler intérieur abusif.

Enfin, chaque matrice de prix7×8 a rang6. Ses deux directions libres sont
les jauges globales γ et3χhaut-j1, nulles contre les14 cellules de la couche.
Fixer ces jauges dans K conserve tous les coûts réduits ; aucun prix doux
physique libreζ n'est caché dans ces quatre cartes. Le prixζ des supports
indépendants de rang5 reste une question distincte et doit conserver son
intervalle si la proposition est étendue à leur strate.

## Réserves de portée et suite79

Aucune réserve bloquante sur la proposition écrite. Les conditions suivantes
restent requises pour une conclusion plus large :

- Une racine du polynôme ne suffit pas : masses, branche, stationnarité
  complète et tous les coûts réduits doivent être validés. La PD seule
  n'apporte ni exposition ni optimalité causale.
- Le traitement des seules masses positives ne conserve pas automatiquement
  les circuits du support déclaré. Toute suppression de colonne demande sa
  propre classification de face, notamment aux bords et singletons.
- La borne sur les136 supports indépendants doit recevoir son propre énoncé
  uniforme à profil fixé, avec compatibilité et intervalle de prix en rang5.
  Elle ne doit pas être présentée comme déjà intégrée dans le gel78.
- Une borne universelle demanderait le raccord exhaustif des autres motifs,
  des populations vides, des branches s=0 ou c/h nuls, des secondes paires,
  et des autres régimes hors hard1000 strict. Aucune inclusion de supports
  ne remplace ce raccord ; aucune optimisation sur les profils n'est faite ici.
- La preuve générique d'un pinceau plat ne donnerait qu'un témoin rationnel,
  et non l'algébricité de tous les paramètres d'une famille continue. R79 évite
  précisément cette réserve par l'exclusion analytique du plat dans sa strate.

Le contrôle lu vérifie les identités de coefficients, noyaux de marges,
24 compressions et jauges ; la borne de degré et son transfert causal sont
analytiques, non une inférence tirée d'une grille. Formalisation compilée et
priorité historique ne sont pas établies. Cette feuille est gelée sur
autorisation explicite de la racine au statut
`FROZEN_AUTHORIZED_ANALYTIC_DEGREE_REVIEW79`. Avant ses empreintes, aligned78
a confirmé les trois sources finales ; seul l'en-tête de statut de sa preuve
a changé depuis l'avis, sans changement scientifique. Aucun nouveau calcul.
Le manifeste est écrit en dernier ; aucune écriture ne suit l'annonce du gel.
La racine conserve l'intégration et les éventuels rejeux.
