# Revue contradictoire du jalon25

BP relu par root : les équations duales portent sur P entier, et pas seulement
la face de variance. La symétrisation conserve le minimum pour ces profils.
L'identité de norme exclut tous les profils non minimaux ; l'autre profil
minimal est exclu par son dual de variance. Les constantes IG et graines CP
sont recalculées par un vérificateur indépendant. L'unicité m12 concerne le
primal comprimé ; m11 a un segment optimal. Les12profils fixés non fermés
restent ouverts, bien que tous exclus globalement.

UR : preuve root, revue Sol distincte dans uniform_profile_radius_review.md.
Les cas u=0/1, h=0 et blocs de taille1 sont inclus ; T2 est explicitement
hors du rayon spectral UR. Le gain de complexité concerne la liste entière
et l'algorithme théorique FA, aucun moteur QE ni accélération mesurée générale.
Les contrôles spectraux finis ne remplacent pas la preuve universelle.

SE : réponse Claude corrigée par root. La borne de norme et AC sont distinguées,
la suffisance produit est démontrée directement et CP justifie la récupération.
La nécessité fL=fH,Tf entier ne devient pas une réciproque. L'erreur finale
est conservée dans la réponse brute et signalée dans son assessment.
Deux réalisations entières et les marges complètes des catégories sont vérifiées.

Aucune nouveauté historique, importance majeure ou formalisation compilée
n'est annoncée. L'objectif reste actif. Validation globale PASS :415tests en53.810s puis toutes les reproductions exactes, total186.569s. Nouveau lot5.782s,50empreintes et22altérations rejetées (8root+14Sol).
Journal : reports/round25_validation.log. Revue Sol finale UR et SE favorable.
