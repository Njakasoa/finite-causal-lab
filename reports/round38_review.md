# Revue38

CC38 : construction rationnelle à partir des égalités y=0,z=w, puis contrôle
indépendant sans import de constructeur ni solveur du dépôt. Deux témoins
CP/PB : m15r7q21mod28 et m19r9q91mod135. Les28 inégalités complètes par
témoin empêchent une confusion avec un transport central restreint.
Les arbres positifs sur45 et57 sommets prouvent la connexité et l’unicité
du potentiel sur U. Les16 mutations par témoin sont rejetées. Sol6.1Max
a relu la preuve : portée PB, unicité, frontière versus intérieur strict
et absence de réfutation de CM sont correctes, sans correction demandée.

Claude38 : appel unique553,291s, succès avec Opus5.5High et plafond1800s.
L’audit de son complément et de sa borne supérieure conditionnelle figure
dans experiments/round38_claude/assessment.md. Il ne résout pas la branche
générale. L’ancien espoir d’ordre central complet est invalidé par CC38,
obtenu après envoi du prompt. Aucun exemple hors hypothèses n’est utilisé
pour valider sa borne sur un cube dur.

Les diagnostics bornés sont conservés, y compris le filtre flottant initial
erroné et la relaxation agrégée invalide pour les marges modales. Les trois
paramètres de famille n=1,3,5 ont des selles rationnelles avec x>u ; aucune
extrapolation à tous les n n’est retenue. Aucune formalisation compilée,
aucune nouveauté historique ni percée majeure externe revendiquée.

## Résultats38 — centre strict et exclusion universelle de CH

CC38/FCL-191 réfute l’ordre entre modes x≤u,z≤w même lorsque les deux
moyennes sont dans(1,2). Le témoin CP m19r9q91mod135 a un potentiel optimal
unique avec x−u=206409060/81848099501>0,z=w>x. Deux certificats complets,
avec le témoin frontière m15r7q21, sont vérifiés indépendamment. CM portant
sur le type dominant reste compatible ; aucun optimum irrationnel obtenu.

CU38/FCL-192 exclut universellement la branche CH1000/P10 et triangle doux
110/101/011/P10, x=w>z=u>0,y=x−z²/x, pour tous les profils entiers à huit
catégories positives. La combinaison H=λC−2B(1−λ)²Q est strictement positive
sur le domaine requis pour min(l,r)≥15 :16 cartes,199800 coefficients
reconstruits indépendamment. Le complément entier est exhaustif :44616
profils avec populations positives,2983 supports admissibles,14915
coefficients Bernstein strictement positifs.26 mutations sont rejetées.
La preuve conserve les hypothèses CH ; elle ne localise pas tous les optima.

ClaudeOpus5.5High : un appel553,291s, délai1800s, sans relance. Sol6.1Max
a construit CU38 et relu CC38 ; root a audité couverture, normalisation et
raccord logique. Les échecs, dont les racines de C sur des profils entiers
formels sans réalisation CP établie, sont conservés. Rationalité centrale
générale, nouveauté historique et percée majeure externe restent ouvertes.
Objectif majeur actif ; validation intégrale38 en préparation.


Relecture finale root de CU38.1–7 : les conditions fermées de support
sont correctement dérivées de v1,v2∈[0,1] et de l’intervalle de θ ;
les bornes entières K sont valides pour les deux signes. La couverture
hexagonale, ses dégénérescences, la normalisation positive et la tranche
strictement positive sont correctes. La preuve renvoie aux prémisses
CO.2 et ST.2 effectivement présentes dans les textes gelés. Les petites
tailles couvrent toutes les possibilités entières restantes. Avis favorable
à l’exclusion de la branche spécifiée ; aucun transfert aux autres supports.

Antériorité : aucun nouvel audit primaire38 n’est prétendu. L’audit ciblé
37 reste conservé dans literature/round37.md ; il ne suffit pas à établir
la priorité des résultats centraux38. Les nouveaux énoncés restent des
résultats internes vérifiés, sans revendication de nouveauté historique.
