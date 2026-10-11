# Session67 — stationnarité complète et quatorze masses

Base01e02a4d57ce9a957dff02913143dced58bddca7. PL66 est un progrès vérifié,
pas une percée majeure. L'objectif demeure actif. Lire README,STATE,
RESEARCH_QUESTION avant reprise ; les six cartes pures ligne restantes
avant ce tour incluaient56±/57+, cibles du nouveau jalon.

Root travaille dans round67_co, un agent Codex Sol6.1Max réutilisé
single_pair51 dans round67_review. Un appel Claude Opus5.5 High sur un
problème autonome complète cette répartition, sans fichier supplémentaire.
La dernière instruction utilisateur impose désormais timeout3600s aux
tâches Claude complexes ; elle remplace l'ancienne absence de limite.
Les calculs Python restent bornés à540s, au plus quatre processus actifs.
Le dépôt public openai/math a déjà été audité par deux Luna Max au tour65.
Pas de nouvel audit externe, compilation, push, publication ou installation.

Les premières pistes avec CO exact et une seule masse échouent à couvrir
les cartes. L'élimination de t prouve D>0 sur toutes les cellules testées,
mais le numérateur angulaire n'a pas le signe nécessaire. Ces diagnostics
et leurs paramètres restent archivés sans conclusion générale.

Le système complet détermine rw,X,θ,φ, puis les14masses fournissent les
signes manquants. Angular etradial s'annulent ;17polynômes doivent être
non négatifs. Un LP rationnel produit des multipliers constants par cellule.
Le vérificateur reconstruit chaque combinaison et tous ses coefficients,
sans faire confiance au seul booléen du solveur.

Commandes de découverte réellement exécutées :

    python3 -B -m experiments.round67_co.probe --index 56 --sign -1 --mass
    python3 -B -m experiments.round67_co.probe --index 56 --sign 1 --mass
    python3 -B -m experiments.round67_co.probe --index 57 --sign 1 --mass
    python3 -B -m experiments.round67_co.elimination --index 56 --sign -1
    python3 -B -m experiments.round67_co.elimination --index 56 --sign 1
    python3 -B -m experiments.round67_co.elimination --index 57 --sign 1
    python3 -B -m experiments.round67_co.full_mass_probe --index 57 --sign 1 --cell 0
    python3 -B -m experiments.round67_co.full_mass_probe --index 57 --sign 1
    python3 -B -m experiments.round67_co.full_mass_probe --index 56 --sign -1
    python3 -B -m experiments.round67_co.full_mass_probe --index 56 --sign 1
    python3 -B -m experiments.round67_co.certificate

57+ ferme12/12cellules en35,282s ;56− ferme31/31 en199,183s. Pour56+,
34/37ancres continues passent en264,314s ; les trois autres sont des
singletons aux profils non entier ou nonCP, contrôlés ensuite exactement.
Le certificat final couvre les80cellules, tous a∈[1/2,1) et tout
t∈[1/2,(2a(p+q)+2q−p)/(3q)]. Il ne s'agit pas d'une grille.

Contrôles scientifiques principaux :

    python3 -B -m experiments.round67_co.check
    python3 -B -m experiments.round67_review.check
    python3 -B -m experiments.round67_review.check_certificate

Les sorties root/indépendante concordent :396000positions,335447coefficients
positifs,293faces exclues dont trois exceptions. Les80empreintes rationnelles
sont identiques. La contre-revue contrôle aussi couverture, substitutions
directes, affine et inverse Bernstein. Trois mutations root rejetées.
Une classification entière marginale57+ complémentaire est archivée et
contrôlée ; elle n'est pas nécessaire à PL67.

Claude67 a terminé son unique appel en674,593s, rc0, sans atteindre3600s.
La réponse ne contient que des invocations textuelles d'outils sans sorties
ni conclusion mathématique ; outils désactivés, rien n'est exécuté ni importé.
Les commandes brutes et leur empreinte sont conservées. Aucun appel à relancer.

PL67 exclut56/57 pour les deux signes en raccordant57− à PL66. Restent
54,55,114,115,42mixtes et158sans circuit ; H0∪H1 reste ouvert, borne32
inchangée, degré maximal certifié6. Preuve analytique et contrôles exacts,
sans formalisation compilée ni priorité historique. Le gel suit l'annonce
GEL indépendante ; la validation finale figure dans reports/round67_validation.json.
