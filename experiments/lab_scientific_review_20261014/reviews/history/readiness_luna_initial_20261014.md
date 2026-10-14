# Audit de préparation éditoriale — Luna Max

Date : 14 octobre 2026. Cet audit porte sur la fidélité des affirmations, la portée, la preuve et la présentation. Il cartographie les 262 entrées du registre, mais ne constitue pas une relecture mathématique indépendante de chacune des 262 preuves.

## Conclusion

Le manuscrit 0.19 est un artefact local techniquement contrôlé, prêt à servir de base à une revue scientifique complète. Il n’est pas encore un article prêt à soumettre. Son sujet central reste le cas D6 (tenseurs 16×16×16, trois tours, classe q ≡ 7 mod 45), alors que la demande de revue couvre l’ensemble FCL-001–262 : sémantique causale, simulation à mémoire finie, capacité, optimisation tensorielle, limites asymptotiques, géométrie des supports et obstructions arithmétiques. Pour couvrir réellement tout le labo, il faut une synthèse structurée de type revue/monographie et un supplément de traçabilité; élargir simplement le titre et l’abstract du texte actuel serait trompeur.

L’audit de clôture existant est PASS pour la synchronisation locale du manuscrit. Il déclare expressément que le labo complet n’est pas résolu, que la priorité n’est pas établie et qu’aucune publication externe n’a eu lieu. Ces trois limites restent vraies.

## Vérifications matérielles et portée de leurs certificats

- experiments/manuscript_general_robustness_d6_sync_20261014/verification.json : statut PASS_WSL_MANUSCRIPT_V0_19_ROBUSTNESS_D6_SYNC; source SHA-256 b104d55daf68d7d729c37449596b29770259e8a3df32fe06c388de8da494d73f; PDF de 45 pages SHA-256 e2edfa0f3cf816b48f14c8d98798ab9a8023c80a4772aa8d3b9bc62d9995de33. Références résolues, aucun caractère manquant, aucun nouveau débordement; 219 identifiants Lean audités. Les 14 énoncés, 13 preuves et 196 identifiants de 0.18 sont conservés; quatre énoncés et quatre preuves reformulent G042–G044, avec 23 identifiants supplémentaires. Le fichier conserve le statut « version de travail locale ».
- completion_audit.json porte le certificat SHA-256 cfeb55c3a63647999908c41e63337b4ceda792879515e49b23d74e4525a45a52 et passe 12 contrôles de finalisation. Son objectif est la synchronisation du manuscrit avec l’aide de Claude, non une revue par les pairs de toutes les affirmations du labo.
- common.preservation(False, False) a été exécuté comme demandé et a réussi : G044 (489 modules, 3144 déclarations auditées, 2150 entrées source) et les artefacts historiques protégés sont présents. Aucun ancien contrôle --checkstrict n’a été utilisé.
- Les avis visuels root et Luna ne signalent aucun blocage; ils portent sur 11 pages sélectionnées. Luna note une coupure de page lisible au milieu de la proposition 8.2, pages 38–39. Il s’agit d’un contrôle de rendu, pas d’une contre-expertise mathématique complète.

Le certificat démontre compilation, correspondance des identifiants et intégrité locale. Il ne démontre ni nouveauté, ni priorité, ni exactitude indépendante de tout le contenu du manuscrit.

## Carte de portée du registre FCL-001–262

Les plages ci-dessous sont des regroupements éditoriaux de leurs énoncés, pas des unités de preuve homogènes.

| Entrées | Lignes de résultats | Traitement recommandé dans la revue |
|---|---|---|
| FCL-001–030 | Sémantique TV causale, prédiction à mémoire finie, actions adaptatives contre mots fixés, mélanges de produits, capacité et cas d’étoile. | Poser le contrat et présenter quelques résultats exacts représentatifs. Garder les réfutations et hypothèses de mémoire dans le texte. |
| FCL-031–056 | Encodeur/transducteur communs à toutes les préparations, calendriers de partitions, capacité robuste, petites matrices et horizons, rôle d’une graine persistante. | Relier la réduction opérationnelle aux tenseurs; identifier séparément les classifications universelles et les instances finies. |
| FCL-057–080 | Normes multilinéaires de tenseurs entiers, relaxation à marges entières, couches GH, profils et premières limites par classe. | Énoncer précisément les régimes exacts ou asymptotiques et les classes de congruence. Les certificats de balayage ne remplacent pas les preuves universelles. |
| FCL-081–149 | Énergie IG, profils centrés, faces singulières, pseudo-inverse, rationalité/irrationalité et réduction à une famille finie. | Faire une section technique autonome; distinguer résultats analytiques, témoins rationnels exacts et formalisation Lean partielle. |
| FCL-150–180 | Réductions catégorielles, résultats de rationalité, bornes de degré et algorithmes théoriques, particulièrement à trois tours. | Séparer résultats généraux de degré, hypothèses de branche et exemples précis. Une complexité d’existence théorique n’est pas une implémentation pratique. |
| FCL-181–217 | Circuits et supports durs/doux, stationnarité et classification de sous-branches. | Présenter comme catalogue partiellement fermé; nommer les hypothèses de support et les obligations restantes. |
| FCL-218–262 | Instance D6 de degré six, conséquences NP53, bornes de degré général, circuits et exclusions locales supplémentaires. | Faire ressortir l’instance D6 sans la transformer en théorème universel. Rendre visible le catalogue de supports encore incomplet. |

Le registre mélange des théorèmes analytiques uniformes, des certificats exacts de domaines finis, des découvertes numériques ensuite certifiées et des propositions dont le statut formel est conditionnel. Par exemple, FCL-060, FCL-064 et FCL-069 sont des classifications de domaines finis trouvées numériquement puis certifiées dans ces domaines; FCL-226 conserve une découverte bornée avec graine et plafond d’essais. Ces éléments ne deviennent pas des théorèmes pour tous les paramètres. Le supplément devrait tenir une colonne distincte pour « preuve analytique », « vérification exacte finie », « découverte numérique » et « compilation Lean ».

Conserver les contre-exemples parmi les résultats, pas seulement les succès : FCL-003 réfute la conjecture de borne 1/2 par le témoin exact 5/12; FCL-007 réfute une contraction de la distance open-loop sous adaptateur causal; FCL-077 expose une énergie singulière infinie; FCL-083 et FCL-135 réfutent des transpositions plus fortes sur variance/profils. FCL-247 conserve aussi des contre-exemples rationnels exacts à des lemmes affaiblis. Ils délimitent les théorèmes positifs et évitent une synthèse à sens unique.

## Fidélité des résultats courants

G034–G040 établissent, dans leurs signatures, les profils, l’énergie IG étendue, les supports singuliers, la récupération entière, les minima par classe et leurs limites. G041 ajoute le minimax causal et les limites opérationnelles sous l’interface à action neutre. G042 couvre budget d’au plus m états, approximation rationnelle exactement normalisée et graines privées finies. G043 réduit les testeurs à tables contingentes et établit l’équivalence de leurs lois avec les politiques comportementales, y compris le supremum sur les graines mesurables intégrées. G044 raccorde la constante D6 aux classes générales compatibles.

Il faut conserver ces bornes de portée dans le texte :

- Le contrat FCL-073/075 original est établi pour m,T ≥ 2, 0 < r < m, avec le contrat d’interface indiqué. Cela ne résout pas le labo entier.
- Pour D6, la limite générale n’est raccordée qu’aux classes compatibles : pour m=16, T=3, r=10, une classe s mod P doit avoir un témoin q₀ avec q₀ mod P=s et q₀ mod 45=7. La constante vaut alors γ·pencilEnergy(θ), γ=2025/524288. Ne pas étendre l’égalité aux classes incompatibles, déclarer P minimale ou égaler les constantes de classes distinctes.
- Les témoins suffisants D/P construits ne sont pas identifiés aux témoins et listes exacts IG.1/IG.2 des notes historiques. L’identité est non vérifiée, mais n’est pas une hypothèse du résultat existentiel original FCL-075.
- La limite D6, son degré exact, les obstructions arithmétiques et les exclusions NP53 ont des preuves analytiques et des contrôles exacts; leur preuve complète n’est pas pour autant compilée en Lean. Les 219 identifiants de l’article ne signifient pas que les 262 affirmations sont formalisées.
- En particulier, Lean établit conditionnellement le contenu de corps du théorème du champ pour un couplage optimal admissible d’énergie E*. Cela ne prouve pas le degré minimal d’un couplage particulier. La borne de séparation en dénominateur puissance −6 est compilée sous sa signature; le transfert à N puissance −270 exige une borne de hauteur des vraies énergies qui reste ouverte en Lean.
- Le source analytique proofs/nonperiodic_sharp_integer_gap.md porte les énoncés NP53.1–6. L’obstruction au rayon fixe, la séparation de dénominateur et les conséquences semilinéaires/Presburger y sont analytiques. Leur compilation complète reste ouverte. Pour éviter de fusionner des signatures différentes, le registre FCL-220 indique explicitement que NP53.2–4 complets restent ouverts en Lean; le manuscrit v0.19 nomme NP53.3–6 comme obligations Lean ouvertes; NP53.5–6 restent analytiques et non formalisés. La synthèse doit rapporter les résultats analytiques comme tels et chaque obligation Lean par sa signature.
- FCL-071 désigne une ancienne borne constructive; G033 apporte une borne inverse-cubique générale à constante et seuil dépendant du format. Les constantes exactes EC.1 et le seuil historique de FCL-071 ne sont pas identifiés à ce nouveau résultat. Ne pas annoncer que la borne historique a été formellement fermée sans cette correspondance.
- Le D6 fixe l’exclusion d’un incrément entier constant sur une classe et une normalisation spécifiées. Il n’exclut ni des dénominateurs croissants, ni une approximation rationnelle arbitraire, ni une bibliothèque de blocs à fréquences variables. Le corollaire Presburger porte sur le graphe des optima exacts D6, pas sur l’impossibilité générale de décrire ou calculer les optima.

Le dernier inventaire de supports affirme que 18 des 154 supports doux auparavant non fermés sont exclus par FCL-261, laissant 136 dans ce sous-catalogue; FCL-262 donne une borne de degré sur une strate/support fixé. Aucun de ces énoncés ne ferme à lui seul la classification globale de toutes les selles/supports.

## Antériorité et conditions avant soumission

manuscripts/degree_six/prior_art_audit.json et .md sont un audit primaire ciblé du D6. Quinze textes ont des passages précisément lus; huit dossiers sont partiels ou non vérifiés; l’audit précise qu’il ne s’agit ni d’une lecture intégrale ni d’une recherche exhaustive. Il attribue les outils de rayon spectral, de c-optimalité, de symétrie/arrondi, de degré algébrique et de Presburger. Il signale des antécédents explicites pour l’irrationalité des plans optimaux. La priorité de la réalisation D6 précise n’est pas établie. L’audit n’est pas une comparaison systématique des 262 entrées du registre.

Avant une soumission, il reste donc à :

1. faire une revue scientifique indépendante de l’ensemble des assertions retenues et de leurs hypothèses, au-delà des contrôles locaux;
2. étendre l’audit d’antériorité par contribution retenue, obtenir ou traiter les sources inaccessibles comme non vérifiées, réconcilier versions finales/corrigenda, et conserver explicitement les recherches négatives bornées;
3. établir un contrat unifié : ordre action/observation, préparation et moment de lecture du label, mémoire initiale et persistante, horloge gratuite, graines système/testeur, adaptateur, quantificateurs sur machine/préparation/politique, horizons, rationalité et présence d’action neutre;
4. séparer les théorèmes exacts, les limites par congruence, les exemples de domaine fini, les preuves analytiques, les certificats exacts et les morceaux Lean compilés;
5. transférer les journaux historiques, IDs, comptes de modules, appels de modèles, SHA détaillés et commandes au supplément de reproductibilité; dans le texte principal ne garder que ce qui permet de vérifier les résultats et leur portée;
6. remplacer « Version de travail locale 0.19-local » par les métadonnées d’auteur/affiliation et les références de soumission validées; définir une disponibilité d’artefacts cohérente. Aucun nom ni aucune licence ne sont inférés dans cet audit.

Sources locales principales : manuscripts/degree_six/main_v0_19.tex, manuscripts/degree_six/prior_art_audit.md, proofs/nonperiodic_sharp_integer_gap.md, reports/claims.json, experiments/lean_global_20261012/validation_044/verification.json et les certificats de experiments/manuscript_general_robustness_d6_sync_20261014/.
