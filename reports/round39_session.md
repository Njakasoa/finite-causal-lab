# Session39


## Boucle39 en cours — toutes les phases à deux paires dures

Base40addfc propre, tour38 classé progrès vérifié. Sol6.1Max généralise
CU38 à u≠z et à tous les supports doux ; ClaudeOpus5.5High traite une paire
dure ou une obstruction centrale plus globale, appel unique1800s terminé après703,709s. Son audit ne retient aucune
exclusion universelle ; les raccourcis sur dureté et rationalité de bord
sont explicitement rejetés dans experiments/round39_claude/assessment.md.
Root a énuméré exactement les70 bases affines du cube doux : quatre
facettes pour tout0<z/x<1, sans subdivision interne omise. Ce catalogue
n’est pas encore une exclusion énergétique. Les bornes ST donnent
ν≥m(1−λ)/(3l) lorsque x=w,λ=z/x,ν=u/x ; une combinaison polynomiale
généralisant CU38 est proposée, sans signe universel encore prouvé.
Aucune irrationalité ni nouveauté historique établies ; objectif actif.


## Audit intermédiaire des tables et des réductions

Le contrôle indépendant check_phase_tables.py vérifie120 phases,
720 identités affines de marges :72 rang5,48 rang6,8 noyaux de dimension1.
Sept mutations sont rejetées. Les supports sont contrôlés à un point exact
par chambre ; l'ordre analytique des seuils TP39.3 étend le catalogue à
toute la chambre. L'identité affine et le lieu de compatibilité des marges
sont vérifiés symboliquement par espaces de lignes, pas par une grille.

compare_reductions.py confirme50 comparaisons exactes à la référence
fondée sur la matrice gelée du tour38 et99 identités de complément.
Ces149 comparaisons restent finies. L'analyse Sol des10 profils explicites
conserve38 phases de marges faisables, isole une racine critique dans(0,1),
puis l'exclut exactement par U>X et l'ordre incorrect. Aucune exclusion
universelle n'en est déduite. L'essai de signe U−X est réfuté et conservé.

Le cas D=0 ne doit pas disparaître derrière une inversion : la positivité
sur le plan se déduit de l'utilisabilité des quatre colonnes du tétraèdre
dur, par moyenne de couplages et connexité des six catégories concernées.
Sans cette hypothèse, le critère inversé reste conditionnel et n'élimine
pas les faces dégénérées. Aucune percée majeure encore établie.


## Classification affine et couverture des domaines

affine_phase_feasibility.py traite240 cas(motif,ordre,triangle,phase,s)
dans une relaxation réelle des tailles entières. Cent cas sont exclus par
combinaisons de Farkas rationnelles ;140 ont un point exact de relaxation.
Le vérificateur check_affine_feasibility.py reconstruit les contraintes à
partir des tables affines auditées et valide les240 résultats. Faisabilité
dans cette relaxation ne signifie ni profil entier réalisable ni selle IG.

Première implémentation conservée : arrêt SIGALRM470s, code142, aucune
conclusion. L'élimination des inégalités parallèles dominées réduit le
calcul complet à5,269s (80 lignes intermédiaires au maximum). Source initiale,
empreinte et commande sont archivées ; aucune relance du processus initial.

Les70 demi-espaces des quatre domainesπ=A de Sol sont tous impliqués par
les marges génériques, huit populations positives et ratio admissible.
Soixante-dix contradictions rationnelles ont été vérifiées indépendamment.
Cette couverture nécessaire ne prouve ni équivalence inverse ni positivité.

La combinaison J à deux variables ne suffit pas sur un domaine grossier,
même après la borneν≥(l+r)(1−λ)/(3l). Diagnostic exact archivé. Hκ, qui
combine le polynôme critique avec Dd0(NU−NX), exclut en revanche les douze
phases des quatre profils ciblés, sur toutλ∈(0,1), avecκ rationnel≥0.
Ce succès fini ne constitue pas une exclusion uniforme en paramètres.
Seize domaines de ligne ont été construits pour tenter cette extension ;
ils comprennent des bords p=q=0 qui n'ont aucune taille finie associée.


## Audit géométrique du candidat d'exclusionπ=λ

check_polytope_cover.py reconstruit tous les sommets des quatre polytopes
compacts puis vérifie récursivement les chaînes de frontières orientées,
sans importer le triangulateur. PASS :81 simplexes,328 faces,627 chaînes,
avec trois mutations rejetées. Les70 implications affines auditées assurent
que tous les profils entiers concernés se trouvent dans ces domaines.
Les deux contrôles ont des objets différents : couverture des paramètres
admissibles, puis couverture géométrique des polytopes par les cartes.

La sous-brancheπ=λ couvre aussi u=z : les lignes actives ne changent pas
lorsque les deux seuils inactifs p10,p01 se croisent. Cette extension ne
s'applique pas au catalogue général ni à la collision de deux paires
DOUCES actives qui avait invalidé le premier diagnostic de réduction.

Les certificats de signe de32cartes−1/bas et28cartes+1/haut ont été
construits ; la reconstruction indépendante des quatre modèles confirme
28 identités polynomiales générales. Vérification indépendante de tous
les coefficients et des deux autres domaines encore en cours.

## Extensions analytiques auditées avant gel

Root et Sol confirment que le raccord adjugé exclut D=0 sans inversion
ni utilisabilité des colonnes, avec huit catégories positives maintenues.
La même obstruction couvre les sous-supports : les deux intervalles
voisins du prixλ, soit24 phases du catalogue. Le vrai prix dual n'a pas
besoin d'êtreλ ; le couplage constant suffit à la dérivée tangentielle.
Le contrôle exact d'inclusion des tables passe. La rationalité centrale
générale reste ouverte.


## Résultat39 — obstruction de supports à deux paires dures

TP39/FCL-193 classe120 phases douces hors collision ;72 rang5,48 rang6,
avec leurs compatibilités affines. TP39.7/FCL-194 exclut le support du prix
cubeπ=λ et tous ses sous-supports, pour tous les paramètres entiers à huit
catégories positives, T3,k1,c,h>0 et x=w>max(z,u)>0. Cela inclut u=z,
les matrices K singulières et24 phases du catalogue, grâce aux deux
intervalles voisins. Les égalités des motifs1000/P10 ou1110/P10 sont
maintenues ; les autres supports centraux restent ouverts.

Les quatre domaines couvrent81 simplexes ;4363065 coefficients Bernstein
sont contrôlés indépendamment avec44 mutations rejetées. Root vérifie
70 implications Farkas,328 faces et627 chaînes orientées sans importer
le triangulateur. Le modèle indépendant confirme28 identités génériques.
Catalogue et audits finis restent distingués de cette exclusion universelle.
Les essais sur les événements de ligne ont échoué et sont conservés.

ClaudeOpus5.5High : un appel703,709s avec délai1800s ; Sol6.1Max pour la
construction et la revue. Registre194 entrées,192 antérieures préservées.
Validation intégrale39 PASS :415 tests et toutes les reproductions exactes,
code0,1049,319s agrégées ; chaque enfant≤600s. Lot39 :127 empreintes
root,50 empreintes centrales,57 mutations rejetées.
Aucune rationalité centrale générale, irrationalité IG ni priorité historique
établies. Aucune formalisation compilée ; objectif majeur toujours actif.

## Audit primaire de la méthode

Lecture ciblée de Titi–Garloff2017 sur conversion et encadrement Bernstein,
et de Sloth2017 sur un échec de subdivision malgré nonnégativité. Les
outils de certificat sont connus ; leur raccord IG reste l'objet propre
de TP39. Le texte HAL de Leroy n'a pas été accessible. Comparaison et
limites dans literature/round39.md ; aucune priorité spécifique établie.

Audit root après gel PASS :127 empreintes,10 mutations,16,380s. Avec
les47 mutations du lot central,57 corruptions sont rejetées. La reproduction
intégrale partitionnée est lancée ; aucun appel Claude ni découverte
exploratoire rejoué.

Contrôle du diff : une ligne vide finale est conservée dans le fichier
polynomial_exact.py déjà figé par le manifeste Sol. Aucun contenu de
certificat n'est modifié pour une correction cosmétique.

## Efficacité du prochain appel Claude

Le résultat de la CLI indique49386 tokens de création de cache et2158
de lecture, puis74680 tokens de sortie dont70561 de raisonnement, pour
un seul tour. Ces compteurs proviennent de la CLI et ne sont pas une
mesure des tokens Codex. Pour la suite, préparer une mission mathématique
plus étroite et autonome au lieu de recopier tout l'historique croissant
de RESEARCH_QUESTION.md. Conserver Opus5.5High, délai1800s, un appel sans
relance et périmètre d'envoi autorisé. Sol reste6.1Max.

## Validation intégrale et décision

PASS :415 tests en47,838s ; toutes les reproductions exactes jusqu'au
tour39, code0,1049,319268833s agrégées. Chaque expérience enfant possède
son plafond600s ; les quatre domaines sont rejoués séparément. Les
certificats et les127 empreintes root restent inchangés pendant le contrôle.
Registre194 affirmations,192 antérieures préservées.

Décision : poursuivre les supports centraux restants après ce jalon.
Priorité : événements de ligne dans le catalogue à deux paires, puis
branches à une seule paire ; utiliser des contraintes de masses ou une
réduction analytique supplémentaire plutôt que répéter le même ansatz
de multiplicateurs déjà réfuté. Les échecs de Bernstein sont seulement
des échecs de méthode. L'objectif majeur reste actif.
