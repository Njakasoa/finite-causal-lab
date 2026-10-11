# MO74 — obstruction de masse des cartes144 et145

Statut : preuve analytique et certificat rationnel exact ; vérification propre et reconstruction arithmétique indépendante PASS, deux contrelectures favorables. GEL74 explicitement autorisé par la racine après revue. Aucune formalisation compilée ni nouveauté historique établie. Ce dossier ne modifie aucune preuve antérieure.

## Contrat

Conserver IG/CP/PB, T=3, un encodeur/transducteur commun à toutes les préparations et politiques adaptatives, action avant observation, label initial seul, m états persistants, horloge externe et aucune graine persistante gratuite. Fixer m,T,r et la classe CP avant la limite IG ; les couplages limites ne sont pas présentés comme noyaux optimaux à taille finie.

Huit populations entières sont strictement positives ; c=2l−r>0,h=2r−l>0. Le support hard1000 est strict avec exactement une paire dure utilisable. Les sept colonnes douces d’une carte sont tendues pour le même dual. Il faut que le transport stationnaire considéré soit lui-même supporté dans ces cellules ; MX72 donne ce raccord. Les deux cartes utilisent la paire douce00/L0, qui ne produit aucune colonne de ligne supplémentaire sur a=b. Les masses nulles et les matrices énergétiques singulières restent incluses.

Écrire A=(0,X,y,y+z),S=(0,u,0,w),X>max(z,u)>0,w>0,a=z/X,b=u/X,t=w/X. Aucune égalité a=b, aucune relation H0/H1 et aucun recentrage énergétique additionnel n’est imposé. Noter alpha=a0/l,rho=b0/r,p=1/l,q=1/r,s=±1,alpha_s=alpha−sp,rho_s=rho+sq.

## Réduction des deux cartes

Le catalogue SC51 et l’inventaire64 donnent, pour144 et145,

    (eh,lh,order)=(0,1,+1), (J,K,epsilon,L)=(1,0,0,0),
    t=1+ab, y/X=1.

Les deux contrastes sont donc libres dans(0,1)². Les masses dures sont ancrées à cube011 ; les douces sont ancrées à la ligne10. La RREF douce et les formules dures imposent toutes les marges ; leur changement de noyau satisfait les normales MX72. Les deux expansions indépendantes de l’énergie dans le modèle local (matrice et sommes des cellules) concordent.

Avec les notations MX72 A=V·Mhat·V,B=charge·V, poser

    Ga=2*B_a*A−B*A_a, Gb=2*B_b*A−B*A_b,
    Dsoft=a*3(p+q)(2p−q)*B,
    N00=Dsoft*(1−alpha_s)−Ns.

N00 est le numérateur de la masse douce ligne00. Au physique Dsoft>0, par a>0,2p−q>0 et MX72.3. La stationnarité complète exige Ga=Gb=0 et N00≥0, même si la masse ligne00 est nulle. Aucun déterminant énergétique ni pente de signe inconnu n’est inversé.

## Certificat sur tous les profils

Le domaine fermé de profils contient les inégalités de populations positives après relaxation entière et les projections exactes des deux intervalles de masses. Chaque profil physique entier appartient à ce domaine. Les domaines sont bornés dans[0,1]^4. Une énumération rationnelle de toutes les intersections de quatre hyperplans retrouve leurs sommets, puis la triangulation pulling recouvre le domaine complet. Il ne s’agit pas d’un balayage de populations.

Sur chaque simplexe, le certificat prend

    P=−N00+c*Ga+d*Gb.

Pour144+ et145+, c=d=0. Pour144−, les27 paires de multiplicateurs sont entières : principalement(1,0) ou(0,1), avec(13,0),(14,0),(9,0),(11,0) sur quatre cellules. Les données complètes sont dans certificate.json.

Le degré en profils est7. Les degrés angulaires sont(3,3) pour144− et(2,2) pour144+/145+. Les coefficients de Bernstein sur simplexe×[0,1]² sont tous non négatifs. Puisque a,b sont dans le carré ouvert, toutes les bases angulaires sont strictement positives. Pour chaque face de simplexe sans coefficient positif soutenu sur cette face, tous ses sommets satisfont p=0,q=0,2q−p=0 ou2p−q=0 pour une même contrainte. La face entière est alors physiquement exclue. Il suit P>0 à chaque profil physique, y compris aux frontières de masses nulles.

| Branche | Cellules | Multiplicateurs |
|---|---:|---|
|144−|27|c,d entiers, contraints dans les données|
|144+|28|c=d=0|
|145+|35|c=d=0|

Le total est90 cellules,329670 positions de coefficients,310915 coefficients positifs et79 faces nulles physiquement exclues. La conversion inverse retrouve exactement chaque polynôme affine. La reconstruction indépendante depuis les huit catégories concorde sur les90 cellules et les listes rationnelles complètes.

Au stationnaire, P=−N00≤0 contredit P>0. Cela établit l’exclusion uniforme144−,144+,145+ sous le contrat. La branche145− appartient à une obstruction de marges distincte, confiée au lot analytique74 ; elle n’est pas conclue par ce certificat. Les autres cartes mixtes,158 supports sans circuit, populations absentes et raccord global demeurent des obligations distinctes.

## Échecs et limites conservés

Le certificat direct −N00 sur144− comporte1518 coefficients négatifs dans le premier essai ; cette tentative échouée ne réfute aucun signe physique. La tentative directe −num(cube110) sur144+ et145+ comporte respectivement91 et577 coefficients négatifs. Les autres masses essayées et toutes leurs diagnostics restent dans mass_probe.json.

separator_probe.json conserve les grands rationnels du premier polygone de faisabilité et la borne exploratoire c,d∈[−100,100]². curate.py a seulement simplifié les multiplicateurs et vérifié à nouveau tous les coefficients. Une absence dans cette recherche de séparateurs aurait été bornée ; les certificats finalement trouvés portent, eux, sur tout le domaine par leurs identités et signes exacts.

Aucune des neuf boîtes de racines72 déjà rejetées n’a été recalculée. Aucun candidat optimal, réalisation CP explicite, nouveau degré, couverture H0∪H1 ou priorité externe n’est annoncé. Le registre et les suivis globaux relèvent de la racine après contrelecture.

## Contrelectures et gel

La revue documentaire experiments/round74_analytic/mass_obstruction_review.md est favorable. La revue arithmétique experiments/round74_review/audit.md reconstruit les modèles depuis les huit catégories sans importer le modèle74, retrouve17/18/19 sommets,27/28/35 cellules et les mêmes329670 positions,310915 positifs et79 faces exclues. Son expansion homogène en cinq barycentriques et son inverse angulaire sont distinctes. Les coûts réduits sont vérifiés séparément, sans ajout diagonal144/145. Une mutation supprimant le multiplicateur144− avec une empreinte polynomiale cohérente est rejetée par le signe. Aucun défaut mathématique identifié.

La racine a explicitement autorisé le gel après les deux revues. Les archives candidates et les échecs restent octet inchangés ; seuls les comptes rendus terminaux et le manifeste enregistrent le statut final. Aucun nouveau calcul inchangé n’a été relancé.
