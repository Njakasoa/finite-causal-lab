# Revue PL67 — cartes56 et57 exclues

Le certificat ferme56−,56+ et57+ sous IG/CP/PB, T=3, huit populations
entières positives et hard strict1000 à une paire utilisable. Avec l'obstruction
marginale57− déjà gelée, les deux cartes sont exclues pour les deux signes.
Les masses nulles et matrices singulières restent admises ; les égalités de
circuit sont requises. La preuve est dans proofs/pure_line_full_mass_obstruction.md.

La stationnarité complète détermine les deux masses réellement libres à
partir de l'équation w, puis de y etu−z. Leurs14signes, rw>0 et les bornes
d'échelle donnent17inégalités nécessaires. Un séparateur rationnel
angular+k*radial−ΣdiNi, di≥0, est strictement positif sur chaque cellule,
alors que la stationnarité et les signes le rendent non positif.

La borne CO exacte paramètre t sur un intervalle dépendant de a,p,q.
Après multiplication par6q>0, les396000positions de coefficients Bernstein
des80cellules sont non négatives, dont335447strictement positives.
Les293faces sans ancrage strict comprennent290frontières p/q/h/c=0 et
trois singletons, tous dans56+ : un profil non entier et un profil nonCP.
Le second est rejeté par8Q≡13(mod12), impossible. Aucune face formée
de plusieurs profils exclus distincts n'est retirée.

Root différentie l'énergie scalaire depuis les données catégorielles gelées ;
Sol6.1Max reconstruit la matrice et les deux familles de marges séparément.
Le contre-check vérifie les couvertures depuis ses marges, les sommets et
chaînes orientées, développe CO par binomiaux directs, reconstruit l'affine
indépendamment et inverse Bernstein. Les80empreintes rationnelles des
coefficients et les quatre totaux concordent. Le contrôleur root rejette
trois mutations : multiplicateur négatif, cellule retirée, intervalle modifié.

Les deux constructions partagent le catalogue SC51, l'arithmétique Poly
et certaines routines historiques exactes. C'est un contrôle indépendant
de construction dans la même équipe, sans validation externe ni compilation
formelle. La réduction entière complémentaire de57+ est archivée ; elle
n'est pas une dépendance du certificat uniforme.

Les diagnostics CO avec une seule masse, l'élimination tangentielle simple
et les trois défauts initiaux de stricte positivité56+ sont conservés.
Ils ne sont pas traités comme contre-exemples physiques. Les premiers
ansatz n'ont pas trouvé de certificat ; les14signes apportent la contrainte
supplémentaire qui rend possible la nouvelle preuve.

Un unique appel Claude Opus5.5 High a terminé normalement en674,593s,
avec timeout3600s conformément à la dernière instruction utilisateur.
Seul prompt_prepared.md a été transmis, sans outils ni autres pièces.
La sortie contient des balises d'appels Bash sans résultats d'exécution
et aucune conclusion mathématique exploitable. Aucune de ces commandes
n'est exécutée ou importée. Voir experiments/round67_claude/assessment.md.

Restent54,55,114,115 pures ligne,42mixtes et158sans circuit. Ces étiquettes
ne prouvent aucun alignement ; H0∪H1 reste ouvert. Borne universelle32
inchangée, degré exact maximal certifié6 ; aucune priorité historique,
nouveauté externe ou percée majeure établie. Aucun nouvel audit primaire67.

Reproduction ciblée et validation du raccord global :

    python3 -B -m experiments.round67.reproduce
    python3 -B -m experiments.round67.validate

Le deuxième script exécute réellement l'affectation round_sixty_seven du
lanceur global. Il contrôle la conservation des240affirmations anciennes
et des fichiers historiques hors six fichiers de suivi. Les durées finales
figurent dans reports/round67_validation.json. Les415tests historiques
inchangés du jalon45 ne sont pas relancés ; aucune exécution de la suite
historique entière n'est annoncée. Pas de push, publication ou installation.
