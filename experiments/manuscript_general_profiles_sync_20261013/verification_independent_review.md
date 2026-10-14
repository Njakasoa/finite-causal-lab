# Contre-revue indépendante du certificat et du manuscrit 0.10

Date : 2026-10-13

## Contrôles locaux

Le certificat courant a le statut PASS_WSL_MANUSCRIPT_V0_10_GENERAL_PROFILES_SYNC et le SHA-256 ead058cc998a424c93b3549f47c2d869c5023557c9a789b4bf47d6860543bda6. Ses 33 entrées artifacts_sha256 concordent avec les fichiers présents. La source courante et le snapshot de préparation/compilation ont le SHA-256 67145e2fcf4975c846d11bff450614c3181834713b77e39b206f742c82e413fb. Le PDF courant et le PDF d’attempt003 ont le SHA-256 bc7a999bc5d073640875c7a0fadd18e6bf0cc0c6259ff82f197ccc14b54be836. Le PDF a 28 pages. Le certificat G034 cité par le lot est toujours à l’empreinte 729081af844c3f8e7b5862b1a5f56a2db8afb810573244e08e0bbc5b43d47e8d. Le certificat de l’ancien attempt002 est conservé séparément sous verification_attempt002.json.

Une comparaison indépendante des sources 0.9 et 0.10 confirme l’identité littérale des 14 blocs d’énoncés, 13 preuves et 15 références. Les 95 identifiants Lean extraits de la source 0.10 sont distincts, correspondent exactement à la liste du certificat de manuscrit et figurent dans l’audit G034. Les références internes sont définies. La lecture indépendante du PDF ne trouve ni page vide, ni texte hors page, ni double point d’interrogation ou caractère de remplacement. L’extraction de la page 1 contient désormais la flèche q(z_q−1) → g/V. Je n’ai pas relancé verify.py, Tectonic ou Lean; la compilation attempt003 est celle déjà archivée par le lot.

Le script verify.py inclut explicitement certains Markdown (scope.md, progress_and_remaining.md, internal_review.md), mais ne parcourt pas le dossier par glob Markdown. Le présent rapport verification_independent_review.md n’est pas dans artifacts_sha256; son ajout ne modifie donc pas le certificat.

## Portée G034

La ligne G034 et ses explications décrivent correctement la portée vérifiée. Pour un format fixé, les paramètres m,T,r,C précèdent les constantes D,Q, puis la conclusion s’applique à chaque q ≥ Q et à tout tenseur naturel du domaine entier complet dans la bande d’écart C/q³. Les orientations hautes sont choisies indépendamment dans les modes. La conclusion donne une famille finie de profils de degrés centrés pour tous les minimiseurs éventuels assez grands; elle ne borne ni les degrés absolus ni le nombre de tenseurs ayant un profil donné.

La limite q(z_q−1) → g/V porte sur les racines GH construites pour atteindre la vraie valeur relaxée, avec V > 0; les constantes D6 affichées sont V=2 et g=45/64. Elle ne donne pas l’expansion de λ_q ou M_q. Les bornes O(q⁻⁴) et O(q⁻(T+4)) concernent les déficits tensoriels et ne prouvent pas l’identification à un succès causal général.

La récupération IG reste une implication conditionnelle : une vraie graine, deux incréments naturels et les identités de masse, marges, support, pente et échelle exigées sont des prémisses. La classe est couverte au-delà de la graine; le résultat ne fournit ni période canonique, ni graine pour toute classe, ni limite générale du vrai minimum entier. Les frontières FCL-073 et FCL-075 restent explicitement partielles, comme l’indiquent le certificat, scope.md et le texte révisé.

## Correction éditoriale

Le PDF archivé attempt002 avait une erreur dans le paragraphe de statut de la page 1 : il affichait q(z_q−1)og/V, sans flèche. La cause était un échappement Python interprété comme une tabulation. La source TeX de l’attempt003 corrige ce caractère, l’extraction du PDF courant affiche q(z_q−1) → g/V, et toutes les empreintes du nouveau certificat concordent. La ligne G034 page 23 et l’explication page 24 affichaient déjà correctement la limite. Aucun changement mathématique ou de portée n’a été nécessaire.
