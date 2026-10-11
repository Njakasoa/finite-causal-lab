# Contre-revue root du tour49

## ML49

Preuve relue dans proofs/middle_low_minus_obstruction.md. L'adjugée donne
D(X,Z)=3T(NX,NZ) avant toute inversion ; D=0 force NX=NZ=0 à la selle.
Les équations de rangées impliquent Cν=0 et H=−τNXm11. La multiplication
par NX donne −τNX²m11≤0, sans supposer NX positif. Le coefficient13/8
est positif. Les faces nulles vérifiées sont hors p,q>0 ; la preuve ne se
limite pas à l'intérieur paramétrique. Les treize cartes complètent exactement
les dix-sept cartes MS46. Aucun transfert de signe non justifié depuis ML47.

## P01L49

Preuve et rapport indépendants relus. Le modèle de comptes est explicitement
p01/A<B : lignes20,01,11. L'assertion initiale reprenant CL41/A>B a été
rejetée puis archivée ; le modèle et le certificat utilisaient déjà la bonne
ligne20. L'audit géométrique nouveau couvre17cartes et les contraintes
nécessaires ; il ne prétend pas réaliser tout point de la relaxation en IG.
Le même argument de masse au carré fonctionne avec3/2.813960coefficients,
527faces,24identités,17évaluations,29mutations avec géométrie. La seule
face nulle est le sommet p=q=0 ; les masses nulles restent admises.

## P01H49 et EX49

Les preuves root sont soumises à contre-revueSol dans leurs dossiers propres.
P01H49 compare des modèles distincts et chaque coefficient sélectionné,
avec contrôle géométrique des deux domaines. Le correcteur cube001 est
−NX(2αSτNX−Ry)=−τNX²m001≤0. Il a degré6 enν, contrairement au degré7
du correcteur ligne11 ; l'assertion trop restrictive a été rejetée et archivée.
EX49 repose sur la proposition Claude49, auditée par les comptes indépendants
et une factorisation polynomiale générique, pas sur des substitutions d'essai.

## Portée et comptage

check_contract.py compare exactement les supports au catalogue48, transporte
les compléments et préserve chaque ancien statut. Sous les quatre théorèmes,
les quatorze cas restants se répartissent ML49:4,P01L49:2,P01H49:4,EX49:4.
La disparition des cas hors collision ne résout pas les collisions complètes
avec nouveaux supports, ni les autres motifs ou catégories absentes.
Aucune priorité historique ni formalisation compilée annoncée.

P01H49 : contrôle indépendant complet PASS166,115s,742140coefficients.
La géométrie et24identités supplémentaires de marges/directions sont PASS.
EX49 : contre-revueSol favorable, normalisation et signes confirmés.
