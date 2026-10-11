# Revue de O59

**Verdict : favorable.** Lecture intégrale de
`proofs/nonzero_intergroup_offset.md`, avec recalcul rationnel autonome.
Les deux témoins réfutent l'existence universelle d'un potentiel optimal
y=0 dans les coordonnées fixées par les catégories CP. Ils ne réfutent
aucune autre réduction de dimension ou borne de degré12.

Le contrat reste IG/CP/PB : encodeur et transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seulement, m états persistants, temps externe et aucune graine
persistante gratuite. m,T,r sont fixés pendant q→∞ dans la classe indiquée.
Les changements de catégories ci-dessous ne changent ni ce contrat ni
l'ordre causal. Ils ne constituent pas une jauge du même profil CP.

| Témoin | Classe CP | Énergie | Décalage y | Sommets connexes |
|---|---|---|---|---|
| Direct O59 | m29,T5,r23,q287mod345 | 785248038/201452299 | −18375/201452299 | 145 |
| Complément NS58 | m23,T5,r10,q229mod325 | 704326304/218700093 | −17515/656100279 | 115 |
| Historique VO19 | m5,T3,r2,q4mod9 | 284/313 | −33/313 | 15 |

Les deux premiers profils possèdent huit catégories positives. VO19 en
possède six ; ses quatre catégories L0/H0 utilisées dans y sont présentes.
Les contrastes faisant intervenir ses catégories absentes sont laissés
indéfinis dans la sortie, et non interprétés à partir d'une valeur auxiliaire.

## Ce que contrôle le certificat indépendant

`check.py` reconstruit les colonnes par compositions entières des tailles
des deux groupes. Il recalcule les congruences CP, les populations équilibrées
de PB, les degrés et leurs incréments, les16marges séparées, les8équations
agrégées de stationnarité et toutes les inégalités duales inférieures.
La symétrie du relèvement rend chaque marge et stationnarité agrégée
équivalente à celles de tous les sommets étiquetés du même groupe/catégorie.

Pour O59 : 88orbites couvrent12775350cellules ; les14masses positives
couvrent73patrons et8134488cellules. Pour NS58 et son complément :
108orbites couvrent3887000cellules ; 14masses positives couvrent97patrons
et2028896cellules. Ces nombres sont également confrontés à
Σ_j binom(T,j) l^(T−j) r^j. VO19 couvre90cellules, dont63positives.

Le contrôle de connexité est distinct du parcours du vérificateur root :
deux catégories de modes différents sont reliées lorsqu'elles peuvent
coexister dans une orbite positive. Chaque telle arête donne un graphe
biparti complet entre leurs labels par le remplissage cartésien. La
connexité des catégories et l'absence de catégorie isolée impliquent donc
celle de tous les145,115ou15sommets.

## Raccord analytique à tous les couplages

Poser Q_C(h)=TΣ_v h_v²−Σ_e C_e(c_e·h)². Les minorants satisfont
c_e·λ_j≤(c_e·h)² pour chaque cellule autorisée. Les marges fixent
Σ_e C_e c_e·λ_j. Le témoin stationnaire impose
TΣ_v h_v²−Σ_e C_e c_e·λ_j=δ·h=E. Ainsi, pour tout couplage réel C,
invariant ou non, l'énergie estimable vérifie

    E_C ≥ 2δ·h−Q_C(h) = E+Σ_e C_e[(c_e·h)²−c_e·λ_j] ≥ E.

L'énergie infinie des couplages non estimables ne crée pas d'exception.
Le témoin atteint E. Les résultats antérieurs PB et IG donnent ensuite
l'optimum global et la constante asymptotique, respectivement
46732073861475/17102919238802591 et
37197232930000/12668659314119091. Ce passage n'affirme pas l'optimalité
exacte d'un noyau fini pour chaque q.

Le Laplacien du témoin connexe est positif défini sur U. Le dual global
est majoré par la quadratique strictement concave de ce témoin, dont h
est l'unique maximum. Tout autre potentiel global optimal centré devrait
donc égaler h. Les constantes modales et le décalage commun des hauts
laissent y invariant ; ils ne permettent pas d'annuler l'offset certifié.
L'unicité du couplage n'est pas revendiquée.

## Portée et provenance

Les sources CS/UD/FD/CO ne donnaient aucune nécessité universelle y=0.
VO19 empêchait déjà l'énoncé sans hypothèse de présence des catégories.
O59 et le complément NS58 ferment précisément cette exception.
Les deux témoins satisfont y=x−u,z=w ; cela ne démontre aucune couverture
universelle par des hyperplans, ni la nécessité absolue d'une dimension5.
Les énergies sont rationnelles ; aucun nouveau degré algébrique n'apparaît.

Les contrôles sont exacts et finis, accompagnés de ce raccord analytique.
Ils ne sont ni un balayage universel ni une preuve formellement compilée.
Les certificats ont été découverts numériquement en amont ; aucun flottant
n'est une prémisse du présent contrôle. Les scripts root ont été lus pour
revue, mais aucun de leurs calculs ni de leurs fonctions n'est importé.
Aucun appel externe ou nouveau sous-agent n'a été lancé pour cette revue.
La contre-lecture root du vérificateur et de la portée est favorable et
gelée dans `experiments/round59/root_review.md`.
