## Jalon55 — témoins optimaux dans un même corps de degré≤32

UW55/FCL-225 renforce DG54 : un potentiel et un couplage limite globalement
optimaux peuvent être choisis dans UN même corps réel de degré≤32, avec
au plus16orbites pour le couplage. La valeur appartient aussi à ce corps.
JT55/FCL-224 obtient la borne JOINTE par spécialisation des combinaisons
rationnelles d'un même tuple limite, puis élément primitif.

Pour le profil canonique fixé, tous les couplages optimaux, même non
invariants, forment un polytope défini sur ce corps. Ses sommets y
appartiennent et ses points dans ce corps sont denses, même à support fixé.
Cela ne borne pas le degré de tous les optima et n'affirme pas leur rationalité.

Preuve analytique contre-relue Sol6.1Max, singularités et cas nuls inclus.
Pas de formalisation compilée, de solveur exécuté ni d'optimum à q fini.
La borne32 n'est pas annoncée atteinte ; nouveauté spécifique et portée
majeure extérieure non établies. Voir proofs/universal_algebraic_witnesses.md
et literature/round55.md.

Les deux questions de corps sont séparées : la valeur dans K ne suffit
pas à montrer que toutes les coordonnées y appartiennent. JT55 contrôle
la dimension du corps joint via une combinaison primitive. Ensuite,
la reconstruction linéaire du couplage ne l'agrandit pas. Une face optimale
peut contenir des coordonnées transcendantes ; seuls les sommets et un
ensemble dense sont déclarés dans K. L'audit automatique55 porte sur la
provenance et les dépendances, sans nouveau test scientifique artificiel.
Les archives≤54 sont gelées hors six fichiers de suivi/lanceur habituels.

Préparation distincte : un circuit de transport catégoriel à quatre tours,
groupes2+2, couche2, possède une variation de rang5. Deux méthodes exactes
(Gauss pour découverte, déterminants pour contrôle) concordent ; une altération
est rejetée. Les marges de ce candidat ne sont pas déclarées IG/CP et aucun
optimum énergétique ni degré>6 n'est établi. Voir experiments/round55_rank5/README.md.
Ce contrôle n'est pas une dépendance de JT55/UW55.

Claude55 a terminé en894,349s, sans timeout. Le degré joint et le lemme
de polytope sont approuvés dans sa revue générique. Sa réserve de lissité
est déjà levée par Q54 ; sa variante à signe incorrect et ses allégations
de calcul sans résultat ne sont pas importées. Audit dans
experiments/round55/claude_review.md.
