# Notes de session et revue contradictoire — boucle18

Départ propre : b66686063174b20fbb4b24c446a72c8134eacbce, branche
codex/first-milestone. README, STATE et RESEARCH_QUESTION relus.
Travail limité au dépôt local ; aucun push, publication ou licence nouvelle.

Décision scientifique : prolonger la formule binaire par une classe
ternaire non commensurable, m3,T4,r1. L’exploration conservée suggère
16/2025 dans les classes paires. Une preuve par variance arithmétique
conditionnelle donne ensuite une borne universelle, sans dépendre de
l’exploration ni d’une énumération bornée des profils. AC est valable
aux paramètres généraux de IG ; son atteinte n’est pas générale.

Points relus par root :

- Les sommes centrées ont moyenne nulle dans chaque couche grâce au
  total global nul sur les hauts et sur les bas, pas seulement par mode.
- Les identités N=5/2+Σj(j−1) et N=2+Σj(j−1) couvrent tous les entiers,
  y compris négatifs. La borne énergétique est croissante au-delà de Nmin.
- Marges et variance ne suffisent pas ; l’équation propre complète est
  recomputée par le vérificateur avec un Laplacien construit par paires.
- La période uniforme48 de IG ne donne pas seule la période4 de TF ;
  les quatre graines et l’incrément H4 réparent ce point.
- Le paramètre de régularisation est fixé avant q→∞. L’optimalité
  n’est pas attribuée à la famille brute graine+jH.
- Les preuves traitent le succès M_q^(−4) avec un encodeur commun,
  toutes préparations et toutes politiques ; les tests restent finis.

Répartition demandée par l’utilisateur : sous-agent Codex gpt-6.1-sol,
effort max, pour construction ; Claude CLI WSL demandé en
claude-opus-5-5, effort high, pour revue sans outils. La première
transmission à Claude a été rejetée par le contrôle automatique ;
l’utilisateur a ensuite autorisé explicitement l’envoi de la tâche et
de RESEARCH_QUESTION.md et proofs/integer_gap_limit.md. Un seul lancement
effectif a été lancé après accord, limité à590s, avec résultat archivé.
Le modèle effectivement servi et le statut sont à lire dans les métadonnées
finales du lancement, pas à inférer de l’argument de commande.

Le sous-agent Sol a fourni la preuve de construction et son générateur.
Root a écrit AC, TF, un vérificateur distinct et12tests ciblés, tous PASS.
Les fichiers d’exploration et les éventuels échecs CLI sont conservés.
La revue de modèles reste une revue interne assistée, pas une expertise
humaine indépendante ni une formalisation compilée.

Échec conservé : la première validation globale a passé342tests en50,946s,
puis refusé l’ancienne empreinte de reproduce.py dans le manifeste round4.
Seule cette empreinte a été actualisée après contrôle de toutes les autres
empreintes inchangées ; aucun certificat ancien n’a été modifié.
Ancienne empreinte : 3f2b4bc255553544d49f26734022449b870fdad26a7a1a598a66eea77defcab8 ; nouvelle : 126c5bdff967be827401dbf461dc7a46cdb47c9091b1d6694858b87f705e2899.
Le journal initial est reports/round18_validation_initial_failure.log.

Petit cas q1 relu séparément par Sol : k_GH exact=2,a=4,b=0,
degrés relaxés(1,1,2), réalisés par la graine ; lambda=sqrt(2), succès1/4.
La valeur k=1 utilisée pour les limites ne s’applique pas à ce petit cas.

## Retour Claude et traitement contradictoire

CLI terminé avec code0 en413,392s. modelUsage confirme claude-opus-5-5,
provider firstParty ; effort high dans la commande, aucun outil activé.
La revue brute et le prompt sont conservés dans experiments/round18_claude,
avec empreintes, paramètres et métadonnées. Ce modèle a reçu le résumé
mathématique initial et les deux documents autorisés, pas les preuves
AC/TF/TC écrites en parallèle. Il prend GH/ES/EL/IG comme prémisses.

Aucune erreur fatale identifiée par Claude. Correspondance des demandes :

| Point Claude | Réponse dans le livrable final |
|---|---|
| L1 : période IG48 ne suffit pas à la classe4 | TC§5 fournit H4 ; TF§3 et TC§6 écrivent la récupération q−q_s=uD+4t. |
| L2 : graines absentes du résumé initial | TC§4 donne les4graines ; certificat et vérificateur séparé les recalculent. |
| L3 : k_GH=2 à q1, puis1 dèsq2 ; seuil ES différent | TF§2 distingue les deux régimes ; petit cas relu séparément ci-dessus. |
| L4 : hypothèses, moyennes par couche, égalité, monotonie | AC.1–3 écrit ces conditions et la dérivée ; TF vérifie les minima de norme. |
| L5 : orbite dépend aussi de la couche | TC§3 utilise explicitement le triplet(j,u,v), ses tailles et les poids par cellule. |
| L6 : négation n’implique pas faisabilité entière | TF distingue réseau et réalisation ; TC donne la graine q2 séparée. |

Correction d’une imprécision dans la revue Claude, laissée intacte dans
l’archive brute : les dénominateurs de B_epsilon ne restent pas dans
{16,24,12}, car ils dépendent aussi d’epsilon. Les preuves finales
choisissent D multiple de4 tel que DB_epsilon entier, sans borne fausse.
Les archives donnent D=96,240,816 pour les trois epsilon testés.

La revue constitue un contrôle analytique interne par un autre modèle,
complété par les vérifications Fraction ; elle ne démontre ni priorité
ni formalisation compilée. Aucun point fatal non résolu identifié.

Validation globale finale :342tests PASS en53,543s ; toutes les
reproductions exactes PASS, durée totale129,018s. Journal :
reports/round18_validation.log. Aucun calcul de ce lot laissé actif.
