# CO72 — douze cartes mixtes exclues par les moyennes conditionnelles

Statut : preuve analytique et certificat rationnel autonome ; trois
contrelectures indépendantes favorables. Aucune formalisation compilée.

## Énoncé et contrat

Sous IG/CP/PB, T=3, huit populations entières strictement positives,
c=2l−r>0, h=2r−l>0, hard1000 strict et exactement une paire dure utilisable,
aucun point-selle énergétique global ne peut avoir les sept colonnes d'une
des cartes mixtes50,52,53,74,75,76,77,107,108,163,172,173 tendues pour
un même dual. Les masses nulles et les matrices singulières restent admises.

Conserver un encodeur/transducteur commun pour toutes les préparations et
politiques adaptatives, action avant observation, label initial seul,
m états persistants, horloge externe et aucune graine persistante gratuite.
Fixer m,T,r et la classe CP avant la limite IG. Il s'agit de couplages
limites, sans revendication d'optimalité de noyaux à taille finie.

Écrire A=(0,X,y,y+z), S=(0,u,0,w), X>max(z,u)>0, w>0,
a=z/X, b=u/X, t=w/X. Les deux contrastes a,b restent indépendants.
La fibre douce(J,K) et la paire(ε,L) imposent, avec la quadrique dure,

    y/X+εa+Lb=J+Kt, y/X=eh+lh*t−ab,
    K=1−lh, t=(2lh−1)(J−eh+ab−εa−Lb).          (CO72.1)

Le seul inverse est±1. Tous les contextes physiques des douze cartes ont
t<1 ; les ordres factices du sur-catalogue sont retirés par les signes
exacts de cette formule, sans grille de paramètres.

## Support effectif et frontières

Les arguments de moyennes demandent que les cellules de masse positive
soient contenues dans le support utilisé. Le raccord dual est explicite
dans mixed_full_stationarity_reconstruction.md : les coûts réduits de tous
les cubes hors carte sont stricts, par une interaction croisée positive.
Hors a=b, tous les coûts réduits de ligne hors carte sont aussi stricts.

Pour50,52,53,74,75,76,77,163,172,173, la frontière a=b peut ajouter une
seule cellule douce de ligne. Elle ne change aucun compagnon S haut et
force t=a(1−a)≤1/4. L'obstruction S haut ci-dessous la ferme directement.
Pour107/108, les lignes extérieures restent strictes même lorsque a=b ;
aucune colonne supplémentaire n'altère la borne S bas.

Un audit indépendant reconstruit les deux duals et tous les coûts réduits
sur98 domaines, y compris les diagonales ajoutées. Les28 éventuelles unions
à huit colonnes sont toutes des doubles liaisons de DL65. Ce raccord ne
transfère aucune égalité à un sous-support dont une colonne cesse d'être
tendue. Il ne suppose pas la positivité de chaque masse de cellule.

## Trois bornes de contrastes

Les huit populations positives rendent toutes les moyennes conditionnelles
bien définies. CO.1–2, dans proofs/global_contrast_order.md, donnent

    2g=1+Σ_j slope_j ΔR_j, Σ_j slope_j=1,
    0<g≤1/2, ΔR_j=R1,j−R0,j.

Dans les deux couches, tous les compagnons S haut des douze cartes ont
différence marqué−non marqué au moins−X. Les listes sont reconstruites
depuis les huit catégories, puis chaque paire est vérifiée exactement.
Il suit

    2w≥1−X, X≤1/2, donc t=w/X≥1/2.            (CO72.2)

Pour S bas, f=2c/(3l) et1−f=h/(3l) sont strictement entre0 et1.
Les compagnons durs donnent ΔR_h≥−X. La borne douce générale est−2z,
ce qui impose seulement 2b+f+2(1−f)a≥2. Elle n'impose pas a≥1/2.
Dans les cartes74,75,107,108,172, la borne douce plus forte est−z.
Alors, par X≤1/2,

    2b+f+(1−f)a≥2,
    2b≥1+(1−f)(1−a)>1, donc b>1/2.            (CO72.3)

Enfin, pour50 hors a=b, les compagnons A haut durs sont
non marqués{1,b}, marqués{0,b}, en unitésX. Les compagnons doux sont
non marqués{t,1,t+a}, marqués{0,t,a(1−b)}. Ils appartiennent tous à[0,1]
car t=b(1−a) et t+a=a+b−ab<1. Les deux différences de moyennes sont donc
au moins−X. Le même raisonnement que(CO72.2) donne a≥1/2.

## Contradictions uniformes

| Cartes | Condition supplémentaire | Conséquence |
|---|---|---|
|52,53,163|exposition a≤b ; t=a(1−b)|t≤a(1−a)≤1/4|
|76,77,173|exposition b≤a ; t=b(1−a)|t≤a(1−a)≤1/4|
|74,75,172|b>1/2 ; t=a(1−b)|t<1/2|
|107,108|b>1/2 ; t=(1−a)(1−b)|t<1/2|
|50|a≥1/2 ; t=b(1−a)|t≤b/2<1/2|

Chaque ligne contredit(CO72.2). La première borne quadratique suit de
1/4−a(1−a)=(a−1/2)²≥0. Les frontières a=b des dix cartes indiquées plus
haut sont traitées par la seule borne S haut, sans appliquer une borne de
compagnons qui ignorerait leur huitième cellule.

Le certificat experiments/round72_analytic/verification.json reconstruit
les compagnons et contrôle leurs différences par coefficients rationnels
Bernstein, avec inversion vers la base de puissance. Les identités de
t et les coûts réduits sont vérifiés séparément. Le contrôle indépendant
repart des catégories et des duals ; aucune recherche bornée ni solveur
flottant ne sert à ces douze exclusions.

## Ce qui reste ouvert

Ces douze étiquettes sont exclues pour les deux signes de population.
Dix étaient hors H0∪H1 ;107/108 étaient seulement compatibles avec H0.
Restent trente étiquettes mixtes, dont vingt-six hors H0∪H1 et quatre
compatibles113,161,164,165. Une compatibilité n'établit ni réalisation CP
ni optimalité. Les158 supports sans circuit, les populations absentes,
les autres régimes et le raccord global restent distincts.

L'outil MX72 reconstruit uniformément les quatorze masses des cartes mixtes.
Les neuf racines de gradient certifiées dans de petites boîtes rationnelles
du pilote constructeur sont toutes rejetées par une condition nécessaire ;
ce diagnostic borné n'exclut aucune des trente autres cartes.

H0∪H1 reste ouvert ; borne universelle32 et degré maximal certifié6
inchangés. Aucun nouvel audit primaire de priorité72, aucune nouveauté
historique ou percée majeure externe établie. L'objectif majeur reste actif.
