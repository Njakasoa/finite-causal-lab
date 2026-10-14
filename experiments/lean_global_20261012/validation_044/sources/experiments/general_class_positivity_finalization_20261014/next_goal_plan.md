# Suite du goal complet après G040

Le noyau tensoriel des nouvelles asymptotiques a progressé : classification
zéro/positif par vraies graines et divisibilités GH, égalité exacte éventuelle
dans les classes nulles, deux limites inverse-puissance et formule singulière
complète par pseudo-inverse du Laplacien centré. Le certificat global G040,
sa contre-vérification et la synchronisation WSL 0.17 sont acceptés et
intégrés au registre. Le reçu d’intégrité finale conserve ce jalon.
Ces résultats ne ferment pas automatiquement FCL-073/075 intégraux ni le labo.

La priorité scientifique suivante est le raccord causal général déjà demandé
dans le goal. L’interface et les preuves D6 à trois tours existent dans les
modules Causal* ; la preuve analytique générale se trouve notamment dans
`proofs/general_horizon_integer_margins.md`,
`proofs/general_horizon_independent_review.md`,
`proofs/preparation_robust_encoding.md` et
`proofs/partition_hypergraph_bridge.md`. Il faut les lire intégralement avant
de choisir une extension formelle. La lecture directe confirme que
`CausalThreeRoundModel.lean` fixe la politique et la transition de machine à
Fin 3, tout comme `Calendar` dans `CausalCalendarMachine.lean`. Le terminal
`d6_minimax_spectral_formula` de `CausalD6OperationalMinimax.lean` porte bien
sur ce modèle D6. Une spécialisation à horizon trois ne prouverait pas la
portée générale demandée. Il faut de nouveaux types et preuves pour T
arbitraire, en préservant intégralement les anciens modules acceptés.

Le terminal cible doit définir les distributions, préparations et politiques
adaptatives à tout horizon fixé T ; conserver l’ordre action puis observation,
m états persistants avant/après émission et le temps externe ; puis quantifier
UN encodeur et UN transducteur avant TOUTES les préparations et politiques.
Aucune graine persistante extérieure ni mémoire d’historique implicite ne doit
être ajoutée. La normalisation tensorielle ℓT et la masse mq+r doivent être
raccordées aux probabilités optimisées réelles. Si des approximants rationnels
sont annoncés, ils demandent une preuve séparée et ne justifient aucune atteinte
rationnelle générale. L’identité de succès robuste M^(−T) doit venir d’une
construction et d’une borne universelle sur toutes les machines admissibles.

Après ce pont, transporter les déficits et limites de G034/G035/G040 vers
le même problème opérationnel. Raccorder également les coordonnées, classes,
constantes et témoins D6 au théorème général sans supposer l’égalité de deux
minima variationnels définis différemment. Les obligations historiques FCL-071,
EC1, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et
antériorité restent des travaux distincts ; aucune priorité n’est établie par
les compilations.

L’orchestration reste Claude Opus 5.5 High via CLI WSL pour les difficultés
majeures (45 minutes strictes, un tour, 128000 tokens de sortie maximum),
Sol Max pour les implémentations et Luna Max pour les contre-vérifications.
Toute nouvelle avancée retenue exige Lean compilé, audit précis de portée,
registre, état et notes synchronisés. Tout reste local, sans commit, push
ni publication, et l’objectif complet reste actif.
