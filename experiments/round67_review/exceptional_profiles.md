# Stricte positivité : les deux profils exceptionnels de56+

Statut : argument analytique et contrôle exhaustif exact des faces PASS,
contre-revue root favorable. On ne déduit pas un zéro réel de l'absence
d'une ancre.

Sur les37 cellules de56+, les séparateurs rationnels découverts ont tous
leurs coefficients Bernstein non négatifs. Dans trois cellules seulement,
le critère d'ancrage en τ=0 laisse un singleton profil non exclu par
p=q=h=c=0. Les points exacts sont

    e1=(α,ρ,p,q)=(18/35,3/14,9/35,3/14),
    e2=(α,ρ,p,q)=(1/2,1/4,1/4,1/4).

Le premier impose l=35/9 et r=14/3, donc ne correspond à aucune paire
de tailles entières. Le second impose (l,r,a0,b0,s)=(4,4,2,1,+1).
Le critère CP AR52 exigerait

    2cQ≡2r+3a0−s (mod3l), soit 8Q≡13 (mod12).

Or pgcd(8,12)=4 ne divise pas13. Ce profil est non CP, quelle que soit
la classe de taille Q. Aucune restriction supplémentaire sur le potentiel
n'est nécessaire pour éliminer ces deux profils.

À chaque extrémité v=0,1, les autres faces de profils ont soit une ancre
Bernstein positive d'indice τ=0, soit p, q, 2p−q ou2q−p identiquement nul.
L'ancre reste strictement positive pour τ∈[0,1), y compris τ=0 ; la
combinaison affine des extrémités v reste positive sur v∈[0,1]. Donc
ce critère garantit la stricte positivité sur tous les profils IG/CP
physiques, si le contrôle des coefficients et de toutes les faces passe.

Il suffit d'autoriser dans le vérificateur les deux points exacts ci-dessus.
Il serait incorrect d'autoriser toute face dont les sommets sont chacun
arithmétiquement exclus : leur enveloppe pourrait contenir des profils
admissibles. `strict_faces.py` exige au contraire que tous les sommets
d'une face arithmétique soient le MÊME point exceptionnel, et vérifie
directement son obstacle entier ou sa congruence impossible.

Les défauts d'ancrage archivés se situent dans les cellules16,35,36 et
seulement à l'extrémité v=0. Le contrôle final a retrouvé cette liste,
sans la prendre comme hypothèse et sans oublier les31 faces de chaque
simplexe à chacune des deux extrémités. Les80 cellules totalisent293
faces exclues :290 par les frontières physiques vides, trois par les
deux profils arithmétiques ci-dessus.
