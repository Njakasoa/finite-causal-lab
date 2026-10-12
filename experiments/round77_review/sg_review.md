# Revue indépendante SG77

Avis analytique favorable sur la version finale de
`experiments/round77_singular/classification.md`, y compris SG.13b/c et le
raccord aux pinceaux. Aucun code SG constructeur n'est importé par notre
`connectivity.py`. Les incidences proviennent de notre reconstruction indépendante
des huit catégories, copiée localement du lot76 gelé. Seul le petit conteneur
de polynômes rationnels62 est partagé comme infrastructure.

## Contrat et quantificateurs

IG/CP/PB garde un encodeur et un transducteur communs à toutes les préparations
et politiques adaptatives, l'action avant observation, le label à l'initialisation,
m états persistants, l'horloge publique, et aucune graine persistante gratuite.
Fixer m,T,r et la classe CP avant la limite. Le résultat porte sur T=3,k=1,
le profil invariant A2/S1, s=±1, les huit populations entières strictement
positives, c=2l−r>0,h=2r−l>0 et les marges séparées des deux couches.

Le graphe est celui des huit catégories agrégées. La forme définie positive
est le bloc invariant physique de dimension5. Aucune connexité du graphe
étiqueté non symétrisé, ni positivité définie de l'opérateur complet, n'est
importée. Aucune stationnarité, exposition ou hypothèse hard1000 n'est requise
pour la voie CP. Les masses des cellules peuvent être nulles.

## Reconstruction des composantes

Les28 cellules vérifient directement les comptages2A/1S et le nombre de hauts
égal au numéro de couche. Dans une composante K, les marges impliquent

    uL,j(AL−SL)+uH,j(AH−SH)=0, j=1,2.

Le déterminant est ch/(3lr)>0. Les deux bilans donnent AL=SL et AH=SH.
Le bilan haut/bas de la couche1 donne ensuite AL/l=AH/r>0. La stricte
positivité des marges garantit qu'une composante non vide contient une masse
de couche1 positive ; aucun sommet de population positive n'est isolé faute
de marge. Chaque composante rencontre donc les quatre blocs à deux catégories.
Une déconnexion a exactement deux composantes, chacune avec une catégorie
de chaque bloc. Il n'existe pas de troisième composante admissible.

Nous énumérons les127 coupures non orientées de huit sommets. Seules huit
rencontrent les quatre blocs des deux côtés. En choisissant la composante
contenant AL1, quatre échouent par AL−SL=s, deux par AH−SH=±s. Les deux
restantes imposent2a=l+s et2b=r−s. Le choix AH1 donne s(l+r)=0, impossible.
Le choix AH0 donne s(r−l)=0. Il ne reste que

    {AL1,AH0,SL0,SH1} | {AL0,AH1,SL1,SH0},
    l=r=L, 2a=L+s, 2b=L−s.

AR52 impose la première congruence CP
2(2l−r)Q≡2r+3a−s mod3l. Dans la partition restante, elle donne L|3a−s,
puis L|2(3a−s)=3L+s. Ainsi L|s, impossible pour |s|=1 et L≥3.
La seconde congruence CP n'est pas nécessaire à cette contradiction, mais
elle est conservée dans les contrôles de réalisation des profils.

Le balayage supplémentaire2208 profils positifs avec3≤l,r≤10, dont784CP,
retrouve huit échiquiers abstraits et aucunCP. Il contrôle l'implémentation ;
la preuve pour tous les profils est le raisonnement de composantes et de
divisibilité, pas ce balayage fini.

## Raccord à la vraie énergie physique

Noter W=diag(2nA,nS), m=l+r, ξ=(−r,−r,l,l) répété, et Qβ la matrice brute
de la somme des énergies de triangles. Notre reconstruction utilise

    Qβ = 3W − Σ β_e γ_e γ_e',
    γ_e = vecteur de comptage des trois catégories de e.

Les marges totales valent W. Chaque terme de l'énergie est une somme de
différences carrées à poids non négatif. Son noyau est exactement l'espace
des constantes par composante des cellules de masse POSITIVE. La connexité
ci-dessus donne donc ker Qβ=R·1, même avec des masses nulles.

Les trois directions de jauge1A,1S,ξ sont W-orthogonales, avec normes
2m,m,3lrm. Le sous-espace H5 de leurs orthogonaux a dimension5. La projection
de A=(0,x,y,y+z), S=(0,u,0,w) sur H5 conserve x,z,u,w et la différence
relative haut/bas y. Elle est donc injective et surjective sur H5.
Toute constante globale non nulle viole le centrage modal : Qβ est strictement
positive sur H5. Ceci prouve PD5 sur chaque transport admissible, aux
extrémités et sur les intervalles réduits à un point compris.

Le passage à la matrice historique n'est pas justifié par son seul nom.
Avec R les huit covecteurs bruts, U=ΣnA R−ΣnS R et V=ΣWξR, le calcul direct
des trois projections donne

    Mphysical = 3 Σ W_i R_i R_i' − Σ β_e (γ_e'R)'(γ_e'R)
                − 2 U U'/m − 2m V V'/(9l²r²).

Les deux moments sont
U=(a,r,b,−a+s,−b−s) et
V=(−2ra,2lr,2lb,−r(a−s),l(b+s)). En multipliant par
9pq(p+q)=9m/(l²r²)>0, on retrouve exactement la matrice MX72/IC76 :
le terme diagonal27(p+q), les poids des deux couches, puis les deux
corrections de rang1 −18 et−2(p+q)². Notre checker vérifie les25 entrées de
la correction après élimination des dénominateurs, sans interpolation.

Pour la stationnarité complète, W⁻¹Qβ est auto-adjoint pour W et vérifie
L1=0, L(1A−2·1S)=3(1A−2·1S),
Lξ=2m²ξ/(3lr). Les charges canoniques appartiennent à H5. Il en résulte
que les cinq équations projetées équivalent aux huit équations primaires,
et non seulement à cinq combinaisons nécessaires. Ces identités, la projection,
son injectivité, les charges et la contradiction CP totalisent102 identités
polynomiales exactes distinctes dans notre sortie canonique.

Pour un profil fixé, la compacité du polytope et PD à toutes ses faces
donnent aussi une borne positive qualitative sur la plus petite valeur
propre. Nous ne calculons aucune borne numérique uniforme lorsque le profil
entier varie.

## Contre-épreuves et frontières conservées

Le transport nonCP(3,3,2,1,+1), populations toutes positives, possède exactement
les deux composantes échiquier. Notre reconstruction donne rang6 en dimension8,
rang4 en dimension5 et une famille affine de solutions stationnaires ; elle
n'est pas remplacée par un pseudo-inverse choisi arbitrairement. Les20 masses
nulles sont explicites. Ce témoin réfute une extension générale sans CP.

Le profil CP(5,5,3,2,−1),Q≡2mod3, admet une couche dure seule déconnectée.
Une couche douce produit reconnecte le graphe. Ce contrôle montre pourquoi
les bilans séparés des DEUX couches sont nécessaires à la voie CP générale.

Un contrôle actif distinct a trouvé le profil CP(4,3,1,2,−1),Q≡7mod18,
contexte dur(1,0,−1), dont l'intervalle est exactement{1/3}. Les masses dures
normalisées sont(0,1,2/3,1/3,2/3,0,1/3). Une couche douce produit donne
rang7 brut, rang5 physique et une solution stationnaire rationnelle vérifiée
dans les huit équations. Deux masses s'annulent. Aucune faisabilité des duals
ou de la branche stricte n'est déduite de cette stationnarité.

La réserve initiale sur une possible septième masse forcée nulle a été
réexaminée et levée DANS le contrat positif : cette ligne est seule à porter
SH(1−Lh), sa masse vautρS ou1−ρS>0. Douze identités des six motifs/deux
signes le vérifient. Pour le circuit, seules les six masses variables sont
utiles. Au bord, si seules les colonnes positives sont tendues, aucune
égalité de circuit n'est ajoutée ; θ rationnel suffit au degré du potentiel,
mais les duals complets restent à vérifier. Le prix libreζ de rang5 concerne
les colonnes déclarées tendues du support, même lorsqu'une masse est nulle.

Le bridge SG final est contre-lu :153 pinceaux historiques,306 extrémités,
1071 évaluations rationnelles des polynômes critiques. Les bornes de degré
justifient la comparaison de polynômes par sept valeurs exactes ; il ne s'agit
pas d'une grille remplaçant les quantificateurs de la preuve. Les masses,
le rang4 de la variation et les critères de Sylvester sont reconstruits.
Ces153 dossiers viennent d'une recherche bornée ; aucun n'est promu en
exclusion de support.

## Sources et limites

Les primaires locaux ciblés sont AR52, MX72/IC76, la reconstruction des
incidences SC51 et la preuve SG77 elle-même. Le lien classique entre noyau
et composantes est aussi contrôlé dans Chung, chapitre1 révisé2006,
lemme1.7(iv) et §1.4 sur les poids, via le
[PDF auteur](https://fanchung.ucsd.edu/research/cb/ch1old.pdf).
Ce texte ne démontre aucune congruence CP du laboratoire.

SG77 ne rend pas réalisables les154 supports indépendants, n'établit aucun
optimum causal nouveau, n'inclut pas les populations absentes, s=0 ou c/h=0,
et ne change pas la borne globale32. Le degré≤6 est un corollaire conditionnel
sur les pinceaux IC admissibles, avec duals, branche et réalisation à contrôler.
Aucune formalisation compilée, priorité historique ou percée majeure n'est établie.
