# Suite80 — consolidation du corps commun des supports indépendants

**Brouillon analytique non gelé, hors du jalon79 ; aucun calcul exécuté.**
Aucune revendication théorique80 : le résultat est déjà formulé dans
[SG77, §5](../../proofs/cp_transport_connectivity.md), à partir de
[IC76, §§2 et4](../round76_independent/reduction.md). Seule la liste des136
survivantes est filtrée par [IC78](../round78_independent/claim_proposal.json).

## Corollaire consolidé

Conserver IG/CP/PB : encodeur/transducteur communs à toutes les préparations
et politiques adaptatives, action avant observation, label seulement initial,
m états persistants, horloge externe, aucune graine persistante gratuite.
Fixer m,T=3,k=1,r et la classeCP avant la limite ; les objets sont des
couplages/potentiels limites, sans noyau optimal déclaré à taille finie.

Pour chaque support indépendant parmi les136, fixer UN profil entierCP
canonique A2/S1 :

    nA=(l-a,a,r-b,b), nS=(l-a+s,a-s,r-b-s,b+s), s=±1,
    c=2l-r>0, h=2r-l>0,

avec huit populations positives, et un des six motifs durs SP51.
Les congruences seules ne sont pas déclarées suffisantes àCP. Conserver la
compatibilité de profil en rang5 ; supposer les masses douces uniques non
négatives et l'intervalle dur fermé I non vide.

Si une selle complète existe avec v=(x,y,z,u,w), x>max(z,u)>0,w>0, supportée
sur ces cellules et exposant TOUT le support déclaré par le même dual de
chaque couche, alors θ,v, masses, potentiels physiques et énergie sont dans
un même corps réel K de degré≤6 surQ. Les duals complets peuvent être CHOISIS
dans K. Aux extrémités de I, singleton compris, K=Q. Aucune borne de degré
ne porte sur tous les choix arbitraires de prix libres.

## Preuve

L'indépendance douce fixe des masses rationnelles. Les marges dures donnent
μh=μh0+θdH, dH=(1,-1,-1,1,1,-1,0), et I rationnel fermé. SG77 rend le
pinceau physique5D Mhat(θ)=A+θD PD sur CHAQUE transport de I, même avec
masses nulles, sans utilisabilité intérieure ajoutée. La stationnarité
Mhat v=B équivaut aux huit équations catégorielles par SG77.13c.

Avec Δ=det Mhat, ni numérateurs de Cramer et N=ΣBi ni, rankD=4 donne
degΔ,degni≤4. Le polynôme

    P=N'Δ-NΔ', degP≤6,

perd son terme de degré7 par annulation dominante. L'exposition dure impose
vᵀDv=0, donc P(θ)=0, même aux bords/singletons : c'est une identité des
coûts tendus, indépendante de l'existence d'une direction faisable.

Si P était identiquement nul, sur un voisinage PD on aurait
E''=2(Dv)ᵀMhat⁻¹Dv=0, donc Dv=0. Or IC76 donne
(Dv)y=-3(p+q)(2q-p)x, p=1/l,q=1/r ; c>0 rend le facteur non nul.
Cela force x=0, hors branche stricte. Ainsi θ est racine d'un polynôme
rationnel non nul de degré≤6. Cramer et les projections rationnelles donnent
K=Q(θ) pour toutes les données primales et l'énergie. Aux extrémités
rationnelles, l'inversion PD donne directement K=Q. La normalisation reste
celle de stationnarité ; aucune division par√E n'est couverte.

En rang5, conserver le même prixζ pour TOUTES les cellules choisies :

    cube(i,j,k) : ζ≤jx+kw si i=0 ; ζ≥jx+kw si i=1 ;
    ligne(n,L) : ζ≤y+Lu si n=0 ;
                 y+Lu≤ζ≤y+z+Lu si n=1 ; ζ≥y+z+Lu si n=2.

L'intervalle COMPLET est[max L(v),min U(v)], avec les masses nulles incluses,
et π=z²+2zy+2zζ. Ses bornes finies sont dans K : choisir le milieu si borné,
la borne finie si une seule existe,0 seulement si l'intervalle est toutR.
IC76 §2 prouve alors les14 inégalités douces, quatrième sommet compris.
En rang6, le prix doux est fixé dans K ; le dual dur de rang6 l'est aussi
lorsque son circuit est satisfait. Les transformations physiques des prix
restent dans K. Partir d'une vraie selle conserve les coûts réduits complets ;
partir seulement de P(θ)=0 ne les établit pas.

## Portée et raccords restants

IC76 établit déjà degrés, cas plat et intervalleζ ; SG77 §5 apporte déjà
PD automatique, bords/singletons et corps commun. IC78 exclut18 supports
parmi154, laissant136 ; ce nombre ne joue aucun rôle dans la preuve de corps.
Le même argument vaut pour toute étiquette indépendante compatible du contrat,
les exclusions ne donnant que des cas sans selle.

Aucune lacune algébrique supplémentaire sous ces hypothèses. Existence,
coûts réduits d'un candidat, admissibilitéCP complète et autres motifs restent
des obligations séparées. Au bord, exposer seulement les masses positives
ne transfère pas le circuit déclaré ; la rationalité par inversion subsiste.
Les cellules supplémentaires tendues ne sont pas exclues par ce texte.

Une union éventuelle avec R79 serait un bilan de strate, non une borne
universelle. Aucune existence/exclusion nouvelle, priorité historique ou
formalisation compilée revendiquée ; aucun fichier76–79/global modifié,
aucun calcul ni gel de cette note.
