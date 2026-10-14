# Général GH après G029 — 13 octobre 2026

Objectif intégral inchangé et actif. Tour précédent : progrès, G029322modules/2020déclarations,156nouveauxthéorèmes et PDF0.5de25pages. G029 est le socle autoritatif ;496entrées et322objets compilés conservés avant ouverture de ce lot, ainsi que registre262/31, HEAD et versions0.2–0.5. Ne modifier aucune source ni aucun script gelé antérieur.

Priorité : racine GH.4 construite, masses IG finies explicites, puis vrai minimum relaxé général. Sources nouvelles distinctes ; sous-agents Sol Max sans Ultra. `compile.py` copie du helper validé : chaque essai conserve source/log/json, Lean-j2 timeout540s sous flock externe /tmp/finite_causal_lab_lean.lock ; au plus4processus de calcul, un seul Lean à la fois.

Après ouverture de nouvelles sources, les anciens verify.py qui comparent strictement tous les modules courants à leurs listes historiques ne s’appliquent plus à l’arbre élargi. Conserver leurs entrées, objets et rapports ; nouveau rejeu sur liste explicite. L’ancien générateur PB dynamique demeure contrôlé sur son snapshotG028. Le nouveau générateur G029 utilise une liste fixe et peut encore être contrôlé tel quel.

GH.4 et le candidat sous racine positive sont compilés au socle. La note next_general_gh_root_plan.md reste une analyse préparatoire non compilée. Aucune existence de racine, réduction globale, construction entière ou structure de tous les minimiseurs horsD6 n’est encore déclarée close. NP53.3/4/5/6 complets, exigences pondérées, anciennes normalisations, rattrapage exhaustif et antériorité restent ouverts.

Tout local, aucun commit, réseau ou publication. Vérifier la compilation puis faire revue, audit, rejeu et synchronisation manuscrite avant le prochain jalon.

## Construction parallèle en cours

Root possède GeneralTensorScalarLower (gelé SHA951166d2bec158c22c7ca11b7ad97a85338f491cdc6870f57f85fb824e6f1869) et scalar_lower_scope.md : sécante de tous degrés naturels, sélection de r marges de somme≥r(q+1), puis borne GH pour TOUS les concurrents réels à marges entières, sans balance ni support supposés. Dernier helper scalar_lower_attempt_1791887294278524546, journalvide. Cette voie évite le besoin d’équilibrage pour la seule valeur minimale.

/root/general_ig_norm : GeneralTensorGHRoot gelé SHA7aa1756f5cd70658e8dee69cd6aa85b98faadd16c3da29fd467e854c16ae5754, existence z>1 par TVI et unicité positive compilées. Nouveau GeneralTensorGHScalarMaximum en cours pour unique maximiseur du vrai quotient, via vraie dérivée et stationnarité ; ne modifie pasRoot.

/root/arithmetic_field_descent : GeneralTensorGHMasses gelé SHA854bb26fe459923c2d76498c2c83ed5fddc609612aaeba6c2d834e4591b4bc36, masses stables positives,q≥2mT,racine z>1,candidat CP avec marges q/q+1 et norme exacte. Nouveau GeneralTensorGHFiniteMasses en cours pour TOUTq≥1, k=Tr(q+1)/(mq+r), b=reste, a=n-b>0,b=0autorisé. Pas de réduction tacite au seul régime stable.

/root/historical_counterexamples : GeneralTensorRelaxedDomain gelé SHAf8996404b0f139f312c8445bd40a6444d3c6b69a1c6c3aa8bab3699b64cc120f et GeneralTensorMarginBalancing gelé SHA7df72abf444f0ba31aee6ce3c19976a45b9bf45c2db2a3d4e6602079460bb46b. Domaine réel à marges naturelles compact/nonvide, vraie norme continue et minimum atteint ; permutationsindépendantes,mélangescontractants,transfertentieretdescenteversminimiseuréquilibrécompilés. Nouveau GeneralTensorGHMinimum en cours pour assembler formule exacte du vrai minimum ; reçoit APIrootlower et candidatCPallq de arithagent.

Aucun nouvel audit global, registre ou manuscrit n’a encore été accepté pour ce lot. G029 reste dernier jalon autoritatif et PDF0.5 inchangé. Ne pas annoncer la classification de TOUS les minimiseurs, FCL071/072, FCL062opérationnel ou lepleinobjectifachevés. Prochaines tâchesroot : audit à listeexplicite de ces8preuves (selon gelsfinaux),revuescroisées,rejeuG030préservantG029,registrepartielFCL061,manuscrit0.6/PDFWSL.

## Lean : valeur exacte du minimum GH général à tout q positif — 13 octobre 2026

**La valeur du vrai minimum relaxé GH est maintenant compilée pour tous m,T≥2, q≥1 et 0<r<m.** Le domaine contient tous les tenseurs réels non négatifs de masse n=mq+r dont les marges à un indice sont naturelles. Le minimum de la vraie norme multilinéaire sur T profils indépendants non négatifs de norme lT unitaire, bords inclus, est égal au supremum sur z>0 du quotient (a z^k+b z^(k+1))/((m−r)+r z^T). Les paramètres sont exacts : H=r(q+1), k=⌊TH/n⌋, b=TH modulo n, a=n−b. Le cas b=0 et les indices k=0,T−1 sont inclus. La racine z>1 est construite à partir de F(1)=T(m−r)r>0 ; son existence n’est pas une prémisse du théorème final. L’unicité du maximiseur scalaire est aussi compilée, après dérivation réelle de la condition stationnaire.

Un vrai candidat est produit par réalisation CP naturelle puis division par une échelle positive. Ses marges sont exactement q/q+1 et sa norme égale le quotient. La borne inférieure compare tous les concurrents réels à marges entières, sans supposer équilibre, support, symétrie ou connexité : elle choisit r marges de somme≥r(q+1) séparément dans chaque mode puis applique la sécante entière. La compacité du domaine, la continuité de la vraie norme, l’atteinte du vrai infimum, les permutations indépendantes, les mélanges contractants et une descente finie vers un minimiseur équilibré sont aussi compilés.

**FCL-061 reste partiellement formalisé** : la valeur exacte et l’atteinte sont établies ; la nécessité de toutes les conditions de couche pour TOUS les minimiseurs reste ouverte. Existence d’un minimiseur équilibré ne signifie pas équilibre de chaque minimiseur. GH.5 entier, FCL-071/072, limites IG et raccord causal généraux, exigences pondérées et anciennes normalisations restent dans l’objectif. PB général conserve sa portée G028 ; NP53.1 et les contre-exemples du jalon G029 sont préservés. Incréments fixes, hauteur et Presburger complets restent ouverts.

Le [certificat](../lean_global_20261012/validation_030/verification.json) couvre **331 modules et 2105 déclarations publiques auditées**, dont 85 nouveaux théorèmes. Les 322 objets et 496 entrées G029 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 37 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.5 sont préservés ; les sources, journaux et paramètres de chaque essai, y compris les échecs, sont archivés. Les sous-agents utilisent Sol, effort Max, jamais Ultra.

Le manuscrit **0.6-local**, PDF WSL de 25 pages, actualise la carte de couverture sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre reste à 262 affirmations et atteint 32 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.
