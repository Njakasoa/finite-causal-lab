# Verdict indépendant65

Contre-revue favorable de proofs/double_link_integer_obstruction.md, lue
intégralement : identité Nθ, signe de B, partition entière exhaustive,
domaines de dimensions4/2/3, tirage en arrière et stricteté aux frontières
concordent avec le contrôle autonome. Aucune correction mathématique demandée.
La preuve64 des treize autres cas a aussi reçu une contre-revue root favorable.

check.py reconstruit d'abord A/B/G depuis les huit catégories et les solutions
de marges. Pour Nθ, il reconstruit séparément la ligne x de M0 à θ=0 depuis
les comptes des catégories et les masses explicites de conditional.py ; il
ne réutilise pas le particulier RREF comme s'il définissait cette masse.
Ce n'est qu'ensuite qu'il compare tous les coefficients à hard_mass.py.
Les deux variations douces nulles et la variation dure d_x sont contrôlées.

Les33 cellules proviennent du seul certificat root curaté, sans réexécuter sa
recherche. Le contrôle indépendant reconstruit les marges projetées, impose
les trois branches entières, puis audite la couverture de chaque domaine.
La substitution affine monomiale et l'inversion Bernstein par différences
finies sont distinctes de la conversion directe réutilisée62 ; leurs
identités exactes concordent. Les coefficients sont tous non négatifs et
la stricteté est vérifiée sur chaque face physique, y compris aux masses
nulles et en a=1/2. Les triangles/tétraèdres ne sont pas supposés de dimension4.

Résultat archivé : PASS,54450 coefficients,36143 positifs,33 cellules,
1023 faces,77 faces nulles exclues uniquement par p,q,2p−q ou2q−p=0.
Cinq cellules ont des coefficients négatifs pour G seul : Nθ et le signe
c≤0 sont essentiels au certificat retenu. Le contrôle a pris16,571s.

DL65 ferme les sept doubles liaisons SC51 pour les deux signes dans sa
branche conditionnelle. Il n'établit pas H0∪H1, ne réduit pas la borne
universelle32 et ne règle ni les supports mixtes/purs ligne, ni les cas
sans circuit. Les égalités doivent rester imposées par les colonnes tendues ;
aucune exclusion ne se transfère par simple inclusion de supports.
Matrices singulières et masses nulles admises ; aucune conclusion à taille
finie, formalisation compilée ou priorité historique nouvelle.

Le certificat root garde son statut de génération `CANDIDATE` ; les rapports
exacts et le manifeste attestent la validation. La preuve root est inventoriée
séparément par root après sa mise à jour de statut. Notre dossier est GELÉ,
`FROZEN_FAVORABLE_EXACT_REVIEW`.
