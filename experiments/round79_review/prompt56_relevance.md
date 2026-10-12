# Audit historique79 — pertinence de la question du prompt56

Statut : lecture seule des archives et dérivation analytique ; aucun
recalcul, aucun nouvel appel Claude. Question du prompt56 lue dans
`experiments/round56_claude/prompt.txt` et
`experiments/round56/claude_prompt_prepared.md`.

## Verdict

Une relance à l'identique de cette question serait obsolète : EF56 l'a
déjà résolue positivement. Elle demande un circuit de variation quadratique
de rang5, simultanément tendu pour un MINORANT du carré de rang un sur
les34orbites T4, à potentiel hors des trois jauges. La préférence explicite
pour un ensemble exactement serré de sept colonnes de rang6 est également
remplie par EF56. La réalisation énergétique globale est un autre problème.

La preuve interne `proofs/exposed_rank_five_circuit.md` donne :

- sept colonnes de rang6, mineur−2 et circuit
  d=(2,−1,1,−1,−1,−1,1), toutes coordonnées non nulles ;
- D=Σd_i c_i c_iᵀ de rang5, avec ses trois jauges dans le noyau et un
  mineur principal5×5 égal à−2 ;
- t=(84−√5541)/303, petite racine de303t²−168t+5=0 ;
- un potentiel explicite h=h0+t h1 et un dual inférieur λ=λ0+t λ1 ;
- sept slacks nuls exactement sur le circuit et27strictement positifs,
  avec borne rationnelle14041367/18937500>0 ;
- même des marges CP strictement positives pour m9,T4,r5,q6mod40,
  et une face optimale de transport exactement égale au segment β+sd.

Ce potentiel n'appartient pas aux trois jauges : par exemple son contraste
AL vaut−9−6t≠0, alors que les deux constantes de groupe et l'indicatrice
haute commune ont un contraste AL nul. Le signe négatif est permis pour
la question d'exposition, qui autorise tout h réel. Il n'est pas présenté
comme un potentiel énergétiquement optimal.

Le contrôle exact historique est
`experiments/round56_exposure_search/check.py`, avec certificat canonique
et mutations distinctes de la découverte flottante. Il n'est pas relancé
dans cet audit79. L'affirmationFCL-228 et le rapport56 distinguent déjà
l'exposition du point-selle énergétique et du degré de la constante IG.

## Pourquoi EE57 ne rend pas cette réponse caduque

`proofs/energetic_exclusion_ef56.md` montre qu'aucun potentiel
ÉNERGÉTIQUEMENT optimal ne peut avoir ces sept orbites EF56 simultanément
tendues, sous son contrat T4,groupes2+2,huit catégories non vides,marges
par couche. Des orbites supplémentaires tendues sont permises dans cette
exclusion. Il ne contredit pas l'exposition à un potentiel arbitraire.

L'obstruction utilise l'ordre des contrastes et leur borne≤1/3, conséquences
de la stationnarité et de l'optimalité du transport. Pour le profil m9
particulier, SO57 exclut même tout le segment fermé EF56, extrémités
comprises, par un écart énergétique exact. Le théorème uniforme EE57 ne
ferme pas à lui seul les extrémités à six orbites pour tous profils, ni
les autres circuits de rang5, ni les catégories absentes.

La question plus forte « existe-t-il un circuit de rang5 réalisant une
selle énergétique complète et une valeur de degré>6 ? » reste distincte.
Elle n'est pas celle envoyée56, et aucun des rapports58–66 lus ici ne
l'annonce résolue. Son éventuelle consultation demanderait un nouveau
contenu et l'autorisation applicable ; aucune relance n'est effectuée ici.

## Lecture des jalons58–66

- 58 : optimum central non scalaire mais rationnel ; aucune implication
  « non scalaire ⇒ degré élevé ».
- 59 : nécessité possible d'un décalage intergroupe non nul ; cette question
  n'invalide pas EF56.
- 60–61 : distinction face exposée / stationnarité et exclusion d'un potentiel
  ou rayon CT29 ; pas d'obstruction universelle à l'exposition rang5 T4.
- 62–63 : exclusions de cartes pures cube T3, avec portée exacte et limites.
- 64–65 : doubles liaisons SC51 T3 ; le bilan64 est dans
  `experiments/round64_review/review.md`, sans rapport64 global distinct lu.
- 66 : exclusions pures ligne T3 et diagnostics non concluants séparés.

Ces jalons poursuivent surtout la géométrie et la stationnarité T3 ; ils
ne rouvrent pas l'existence du certificat d'exposition T4 EF56. Le plus
grand degré énergétique exact certifié reste6 et la borne générale32
reste inchangée.

## Statut de l'appel56 et mentions pendant58–66

La racine confirme que56 a été autorisé puis lancé ; la première mention
« demande distincte » du rapport56 décrit seulement son état à ce jalon.
Les suites58,59,60 demandent d'observer la MÊME session79442 sans relance.
Après60, la terminaison en erreur API de limite de sortie128000tokens est
consignée ; les suites61 et63 indiquent explicitement son statut terminal
et l'absence de revue exploitable. Aucune réponse mathématique n'est
présumée derrière cette erreur. Son absence n'affaiblit pas EF56, établi
par Sol et vérification exacte locale.

La présente lecture n'est pas un inventaire de tous les appels du labo.
Les erreurs et reprises67/68 signalées par la racine sont gérées par son
inventaire ; aucun contenu de ces réponses n'a été audité ici. Les six
appels publics75–78 et le seul différé74 sont recensés séparément dans
`audit.md`.

## Sources

Prompts56 ; `proofs/exposed_rank_five_circuit.md` ;
`proofs/energetic_exclusion_ef56.md` ; README des sous-lots55rank5 et
56exposure ; rapports55–63,65,66 ; contre-revue64 ; suites58–63,65,66 ;
suivis courants lus pour le contrat. Aucun texte primaire externe, aucune
nouveauté historique ou formalisation compilée annoncée.
