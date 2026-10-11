# Contre-audit exact indépendant du lot69 à quatorze contextes

Verdict favorable après terminaison effective du contrôleur stabilisé :
`PASS_INDEPENDENT_EXACT_NON_ABOVE10_114_115`, en75,348412662s.
La version canonique contre-lue est `proofs/pure_line_asymmetric_reduction_final.md`,
SHA256 `9a6921c64c9f6f4dac95bf66bced6f0f671437bad824c87c55f0cf5b5e6acfaf`.
Elle conserve la preuve initiale avec la seule précision des faces sans ancrageτ0.
Le verdict porte sur les14contextes signés114/115 autres quehard10,t>1,
avec toutes les sept colonnes douces tendues pour le même dual. Les masses
nulles et les matrices singulières restent incluses. Les obstructions
marginales et arithmétiques des autres composantes69 ont leurs propres revues.

La preuve est analytique avec vérification rationnelle exacte. Aucune
formalisation compilée, priorité historique ou percée majeure n'est annoncée.
H0∪H1 reste ouvert ; les trois derniers cas asymétriques restent ouverts.

## Contrat et reconstruction

Le contrat conserve IG/CP/PB, T=3, huit populations entières positives,
hard1000 strict et exactement une paire dure utilisable. Un même
encodeur/transducteur sert toutes les préparations et politiques adaptatives,
action avant observation, label de préparation initial seulement, m états
persistants, horloge externe, aucune graine persistante gratuite. Fixer
m,T,r et la classeCP avant la limiteIG ; le lot traite des couplages limites.

`algebra.py` reconstruit localement les bases affines des14masses à partir
des solutions catégorielles indépendantes68. Chaque couche a une matrice de
marges de rang6 ; les six marges, la direction libre et le supportSC51 sont
vérifiés. Les moments sont reconstruits par sommes de contributions de
catégories, puis par contractions avecV et ses deux tangentes. Le code
ne reprend pas les moments scalaires de découverte.

La reconstruction vérifie DhV=H(eh+a²,−1,−a,−a,lh),
DsV=J(0,0,−a,a,0), l'annulation de leurs contractions avecV,Va,Vt,
les dérivées deA etB, la reconstruction des14numérateurs et la décomposition
vectorielle des cinq équations moduloangular=radial=0. Aucun déterminant,
niA, niB n'est inversé.

Avecp=1/l,q=1/r,S=p+q, les facteursH=3S(2q−p),J=3S(2p−q),a
sont positifs au domaine physique. Le covecteur d'échelle donne
C=p(1−ρ−sq)(3ρ+sq) pourlh=1, et
C=p(ρ+sq)[3(1−ρ)−sq] pourlh=0. Les huit populations entières positives
assurent C>0 dans les deux signes. La stationnarité imposeXR=3SC,
doncR>0. Les dénominateursHC et2aJC sont strictement positifs.

Les moyennes douces exactes Shigh sont reconstruites à partir des trois
masses cubes, sans attribuer de poids uniformes. Elles donnent−X*D/E,
avec(D,E)=(α,1−ρS) pour114, et
(D,E)=(aρS+(1−a)(1−α),ρS) pour115. Les deuxE sont positifs.
La vérification contrôle les constantes et pentes enθ des moyennes dures,
puis le raccord au covecteur physique ew+ρS*ey des cinq équations.
L'intervalle dekh=−ΔRhard/X vaut[1,2] pour01/10,t>1 et[0,1]
autrement, y compris11. Aucun multiplicateur Alow n'est présent.

## Intervalles et couverture

Les conséquencesCO auditées sonta≥1/2,X,w≤1/2 et
3qt≤2aS+2q−p. Pourt≤1 ouhard11, les étendues des compagnons Shigh
sont au plusX dans chaque couche. D'où1≤X(2t+1), puist≥1/2.
L'exposition donne en outre t≥1−a+a² pour01,t<1.

La substitutiona=(1+τ)/2,τ∈[0,1),v∈[0,1] traite les intervalles suivants :

| Contexte | Dénominateur | Numérateur de t |
|---|---|---|
|01,t<1|1|1−a+a²+(a−a²)v|
|10,t<1|1|1/2+v/2|
|01,t>1|6q|6q+(4a−2)Sv|
|11|6q|3q+[(4a−2)p+(4a+1)q]v|

Les deux dernières lignes ont exactement pour borne supérieureCO celle
ci-dessus. Le facteur6q est positif au domaine physique ; ses zéros du
domaine fermé sont non physiques. Les intervalles fermés élargissent
parfois le domaine d'exposition, ce qui renforce la portée d'une contradiction.
L'ordre−1 exporté pour11 est ramené à l'ordre0 indépendant du modèle :
il signifie que les lignes dures ne dépendent pas de l'ordre det. Il
n'impose jamais t<1 ; t=1 reste inclus pour11.

Les marges non négatives sont projetées localement par comparaison de
toutes les bornes de chaque masse libre. Les contraintes de populations
et de p,q,2p−q,2q−p sont conservées. L'auditeur64 vérifie séparément
tous les sommets, toutes les facettes et les chaînes orientées positives
des triangulations. Les14domaines comptent290cellules. Un domaine,
114+,hard11, est le seul point(α,ρ,p,q)=(1/3,2/3,0,0), donc sans
profil physique ; sa cellule dégénérée est conservée et contrôlée.

## Coefficients et stricte positivité

L'expansion affine utilise les sommes multinomiales explicites ; la
conversion Bernstein utilise les factorielles descendantes. Une inversion
indépendante par sommes binomiales signées, séparées sur les six axes,
retrouve tous les coefficients monomiaux. Aucun constructeurBernstein root,
solveurLP ni routine de découverte n'est importé, même transitivement.
Le vérificateur confirme l'absence des modules interdits au terme du calcul.

Les résultats exacts sont290cellules,1133550positions de coefficients,
936124coefficients positifs et197426nuls. Les290inversions de base,
1268évaluations rationnelles supplémentaires et quatre mutations de
contrat/signe/couverture passent. Les16878faces ancrées ont un coefficient
positif d'indiceτ=0 à l'endpointv considéré, avec support barycentrique
inclus dans la face. Son facteur(1−τ)^A reste strictement positif pourτ<1.
L'affinité env propage la stricte positivité à l'intervalle entier.

Les1102faces sans ancrage ontp,q,h=2p−q ouc=2q−p identiquement
nul. Aucune exception arithmétique, non-intégralité ou congruenceCP n'est
utilisée pour supprimer une face. Les labels h,c correspondent à
h=2r−l,c=2l−r après multiplication parpq>0.

`verification.json` conserve les290empreintes rationnelles, tous les
témoins d'ancrage et toutes les faces exclues. La comparaison, lue seulement
après reconstruction complète, retrouve les290empreintes et1102faces du
contrôle root. Elle est séparée dans `verification_root_comparison.json`.

## L'unique somme avec ε=0

La cellule6 de114−,hard10,t<1 combine exactement deux témoins historiques,
avec orientations+1 et−1, après addition rationnelle dek et desdi≥0.
Les291témoins sélectionnés pour290cellules sont comparés aux archives68,
dont les empreintes sont contrôlées. Les deux summands particuliers sont
recalculés par cette même route indépendante, y compris leur inversion.

Le témoin+ a3297coefficients positifs et manque l'ancrageτ=0 au sommet
local4 pourv=0. Le témoin− a3298coefficients positifs et manque cet
ancrage au sommet local3 pourv=1. Il ne s'agit pas de faces de profil
identiquement nulles pour toutτ : la singularité est àτ=0 et à l'endpointv
indiqué. À chaque endpoint, les deux ensembles de faces sans ancrage sont
disjoints. Leur somme possède3300/3300coefficients strictement positifs,
avec empreinte91d042cef91f5415f33e7456f6e61f4c5abf063a7709bdb1eddd0e6525fa1684.
L'addition coefficient par coefficient est exacte.

L'annulation du coefficient angulaire ne gêne pas la contradiction :
P=0*angular+k*radial−ΣdiNi≤0 au point-selle supposé, tandis que le
certificat indépendant donneP>0. Aucune condition de non-nullité d'ε
n'est nécessaire. Les cas physiques avec a=1/2 sont ainsi inclus.

## Commandes et incidents préservés

Le rejeu indépendant par défaut est
`python3 -B -m experiments.round69_certificate_review.check --output /tmp/round69-independent.json`.
Le rejeu final avec comparaison optionnelle est
`python3 -B -m experiments.round69_certificate_review.check --root-verification experiments/round69/verification_below.json`.
Chaque expérience utilise un seul processusPython et une alarme540s.
Aucun processus de calcul de cette revue ne subsiste.

Le premier passage74,080287210s est archivé dans
`verification_before_label_correction.json` et
`check_before_label_correction.log` ; il n'est pas retenu comme gel.
Les labels h,c ont été harmonisés pendant ce passage ; les polynômes,
coefficients et nombres de faces n'ont pas changé. Son relevé de dépendances
lit la source corrigée en fin d'exécution, alors que le module déjà chargé
utilisait encore les noms antérieurs ; seul le rejeu stabilisé fait foi.

Un deuxième passage a terminé tous les contrôles scientifiques et la
reconstruction des summands, puis a échoué au comparateur optionnel sur
la clé de schéma `physical_zero_coordinates` : root écrit `zero_constraints`.
L'erreur complète est conservée dans `pairing_schema_error.log`.
L'adaptateur reconnaît désormais les deux clés. Le dernier rejeu terminal
cohérent75,348412662s produit le rapport indépendant et la comparaisonPASS.

Les fichiers de suivi racine sont laissés au coordinateur. Aucun fichier
préexistant≤68 n'a été écrit par cette contre-revue, aucun push, publication,
contact, paiement, licence nouvelle ou appelClaude/Astra n'a été effectué.
