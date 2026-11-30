# finite-causal-lab

**[Extraction ternaire en longueur arbitraire](proofs/switched_parallel_parity.md).** Après $n$ usages indépendants, l’erreur optimale multipliée par $2^n$ tend vers $0{,}48803387\ldots$ sur les longueurs paires et vers $0{,}59931966\ldots$ sur les impaires. Le reste sur l’erreur est au plus $3/(4\cdot 8^n)$. Un protocole entièrement déterministe atteint aussi les deux constantes au premier ordre.

[Étiquettes distribuées, 30 novembre 2026](proofs/distributed_label_cuts.md) — Un chemin commuté à trois sites passe tous les tests de rang pour une étiquette ternaire. Le prix géométrique limite son alphabet commun à deux valeurs en un usage.

Avec quatre triplets équiprobables et des tirages privés, l’[erreur minimale pour trois valeurs uniformes](proofs/switched_ternary_total_variation.md) est $0{,}3285525206332467\ldots$ en variation totale. Le protocole indiqué atteint cette valeur.

Avec [deux usages indépendants](proofs/switched_two_use_total_variation.md), cette erreur descend à **$71/576$**. Les sites utilisent une probabilité privée de $1/6$ dans un seul des quatre modes. Le meilleur protocole déterministe atteint $1/8$.

## Publication GitHub — 14 octobre 2026

Le dépôt est **public** depuis le 14 octobre 2026 : [github.com/Njakasoa/finite-causal-lab](https://github.com/Njakasoa/finite-causal-lab), branche `main`. La publication a été autorisée explicitement par l'auteur. Le push a porté sur les sources, certificats, manuscrits, revues et la vidéo, au commit `ba2abfd` ; les artefacts régénérables (`.olean`, ZIP de revue, copies jetables) sont exclus par `.gitignore`.
- **Ce que vaut cette mise en ligne :** une diffusion publique datée, pas une soumission à une revue. Aucune licence n'est attribuée (tous droits réservés par défaut).
- **Ce qu'elle ne change pas :** la nouveauté et la priorité restent non établies.
- **Mentions antérieures :** « local », « sans commit ni push » ou « aucune publication » décrivent l'état à leur date.
- **Suite :** tout nouveau push, changement de visibilité, licence, soumission ou contact reste soumis à autorisation.

## Revue scientifique locale 0.1 — article et supplément PDF en anglais, 14 octobre 2026

[Article anonyme en anglais](manuscripts/lab_review/main_v0_1.tex) et [PDF](manuscripts/lab_review/main_v0_1.pdf) ; [supplément en anglais](manuscripts/lab_review/supplement_v0_1.tex) et [PDF](manuscripts/lab_review/supplement_v0_1.pdf) : deux versions locales certifiées par le [reçu PDF](experiments/lab_scientific_review_20261014/verification.json). L'article comporte quatre figures vectorielles, avec leurs schémas et valeurs exactes identifiés. Le [catalogue anglais](experiments/lab_scientific_review_20261014/catalogue_english.json) indexe les 262 affirmations historiques en 10 familles, avec hypothèses, portée et niveaux de preuve distincts ; elles ne sont pas toutes des théorèmes validés. La frontière Lean réutilisée est G044 (489 modules, 3144 déclarations auditées, 219 identifiants cités), sans nouveau résultat formalisé.

Quatre exemples finis ont un [contrôle rationnel exact](experiments/lab_scientific_review_20261014/examples/certificate.json) : machine à 3 labels, seuil à 12 labels, marges GH pour 9 contre 11 labels, et perturbation jointe des noyaux. Les conclusions générales invoquent séparément les preuves analytiques et les théorèmes Lean indiqués. L'[audit primaire ciblé](experiments/lab_scientific_review_20261014/literature/primary_audit_sol.json) et son [complément](experiments/lab_scientific_review_20261014/literature/primary_audit_root.json) portent le total à 21 textes distincts lus par passages (15 hérités, 6 ajoutés) ; les dossiers partiels ou inaccessibles restent signalés, sans priorité établie. La première consultation Claude Opus 5.5 High, autorisée pour 45 minutes, a duré 14 min 14 s, un appel, outils désactivés, plafond 128000 tokens, 86866 tokens de sortie dont 59223 de réflexion ; sa [revue éditoriale](experiments/lab_scientific_review_20261014/reviews/claude_scientific_review.json) ne vaut ni preuve ni validation scientifique. Une seconde [consultation indépendante des deux sources anglaises](experiments/lab_scientific_review_20261014/claude_independent_consultation_manifest.json) a reçu un consentement exact distinct et une [adjudication locale](experiments/lab_scientific_review_20261014/reviews/claude_english_independent_root.json) ; elle ne vaut pas davantage validation scientifique. Le contrat explicite action/observation, préparations, quantificateurs et mémoires demeure celui des sources ; aucune publication externe ni mise à jour du goal.


## Manuscrit 0.19-local — robustesse et raccord D6, 14 octobre 2026

[Source 0.19](manuscripts/degree_six/main_v0_19.tex) et [PDF WSL](manuscripts/degree_six/main_v0_19.pdf), 45 pages, synchronisent G042–G044 : budgets k≤m, approximation rationnelle exactement normalisée, tables contingentes et graines privées mesurables, puis constante D6 sur les seules classes compatibles. Le [certificat du manuscrit](experiments/manuscript_general_robustness_d6_sync_20261014/verification.json) lie le rendu et les revues visuelles root/Luna à leurs empreintes. La frontière scientifique reste G044 : 489 modules, 3144 déclarations auditées, 262 affirmations et 46 jalons formels.

Les 14 énoncés, 13 preuves, 15 références et 196 identifiants Lean antérieurs sont préservés littéralement. Quatre énoncés et quatre preuves reformulent des résultats déjà compilés ; 23 identifiants supplémentaires portent l’index à 219. L’archive 0.18 et ses certificats restent intacts. Aucun nouveau résultat de recherche, audit primaire, priorité établie ou publication n’est ajouté.

Le contrat original FCL-073/075 reste établi dans sa portée fixée. L’identité exacte des témoins IG.1/IG.2, les mémoires privées mises à jour, la mesure complète Ω×paths, les variantes spectrales T=0/1 et autres interfaces, FCL-071 historique, NP53.3–6, hauteur, Presburger, corps minimal et exigences pondérées restent séparément ouverts. La nouveauté et la priorité ne sont pas établies. Tout demeure local, sans commit ni push.


## Lean : raccord des constantes D6 et clôture du périmètre demandé — 14 octobre 2026

**Le raccord D6/général est compilé sur les classes compatibles.** Pour m=16, T=3, r=10, une même borne D, famille finie et période suffisante P sont construites depuis le terminal IG général. Si s<P possède un témoin q0 avec q0%P=s et q0%45=7, la vraie constante variationnelle de cette classe vaut gamma·pencilEnergy(theta), gamma=2025/524288, pour la racine physique theta explicitement isolée. Le vrai gap normique tend vers cette constante et les deux déficits opérationnels vers trois fois cette valeur. Le raccord utilise les identités des vrais minima et l’unicité des limites sur q0+45P·n. Aucune égalité n’est affirmée pour une classe incompatible ni entre toutes les classes. Le degré algébrique six est attaché à la même constante.

**Le périmètre original FCL-073/075 est établi dans son contrat.** Pour m,T≥2 et 0<r<m fixés, G034–G044 couvrent tous les vrais minimiseurs, les degrés des deux couches, la famille finie des profils centrés, le développement scalaire, la limite IG atteinte par classe, les supports singuliers et la pseudo-inverse, la récupération nécessaire au limsup, les classes nulles/strictement positives et les conséquences opérationnelles. Une machine commune sert toutes préparations et politiques modulaires adaptatives ; action avant observation, temps externe et toute mémoire persistante comprise dans m états. Les approximants rationnels sont exactement normalisés ; une atteinte rationnelle générale n’est pas annoncée. L’audit indépendant vérifie les exigences mathématiques originales ; la finalisation vérifie séparément registre, documents et préservation.

Le [certificat G044](experiments/lean_global_20261012/validation_044/verification.json) couvre **489 modules et 3144 théorèmes publics audités**, dont 7 nouveaux ; 1 autre(s) déclaration(s) explicite(s) sont compilées. Les 487 objets et 2117 entrées G043 sont préservés ; 2 modules fraîchement recompilés, 51 contrôles de génération et 2150 entrées gelées. Rejeu 27.926 s et contre-vérification indépendante avant registre. Registre : 262 affirmations et 46 jalons formels. Le manuscrit/PDF 0.18 certifié de 43 pages reste intact ; une nouvelle version locale pourra incorporer G042–G044.

**Le labo général reste ouvert.** Les témoins construits D/P ne sont pas identifiés sans preuve à la période précise IG.1 et à la liste précise IG.2. Une période raffinée ne descend pas automatiquement à une période plus grossière. Les mémoires privées mises à jour, la mesure complète Ω×paths, T=0/1 spectral et autres interfaces sont des extensions distinctes du contrat initial. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et audit primaire d’antériorité restent séparément ouverts. Ni résolution de tout le labo, ni période minimale, ni limite unique sans classe, ni nouveauté ou priorité ne sont revendiquées. Claude Opus 5.5 High / Sol Max / Luna Max conservés ; CLI Claude, 128000 tokens de sortie maximum et 45 minutes strictes. Tout local, sans commit, push ni publication.


## Lean : réduction universelle des testeurs privés et terminal rationnel — 14 octobre 2026

**Les tables contingentes et politiques comportementales sont exactement équivalentes.** La factorisation de la vraie loi de préfixe sépare le poids du testeur et le poids interventional de l’environnement. Les poids W et V des tables compatibles construisent une seule politique avant toutes machines, labels et préparations ; W·π=V reste valable lorsque W=0. Le produit indépendant sur tous les nœuds fournit le sens inverse. Les vraies lois jointes préfixe/état, transcripts et préparations sont identifiées pour tout horizon naturel, sans hypothèse d’observations non vides. Le passé retient actions et observations, avec action avant émission.

**Les graines privées mesurables sont raccordées aux vraies lois.** Pour tout espace de probabilité et toute famille de décisions contingentes mesurables, le pushforward sur les tables finies est construit et normalisé. Les intégrales des véritables lois causales conditionnelles sont définies ; intégrabilité et bornitude découlent de leurs probabilités normalisées. Une seule politique comportementale indépendante de M/i/ρ reproduit ces lois. Le vrai supremum sur tous espaces Seed:Type u, toutes tribus, mesures de probabilité, décisions mesurables et préparations est égal au supremum comportemental, pour chaque machine. L’infimum réel, sa formule et son atteinte sont prouvés. Cette portée concerne les lois observables et préfixe/état après intégration ; la mesure jointe complète Ω×paths n’est pas utilisée comme définition et les représentations générales de mémoire privée mise à jour restent séparées.

**Un terminal réunit budget, rationalité et graines mesurables.** Le vrai infimum sur l’union de tous budgets k≤m, restreinte aux encodeurs/noyaux rationnels normalisés, prend le véritable supremum mesurable. Pour m>0, T≥2, labels non vides de cardinal mq+r et réponse L→A→L avec action neutre, il vaut 1−M^(−T), avec le même vrai minimum entier M de G041. La minoration passe par le padding, la majoration construit une machine rationnelle ε-optimale commune avant toutes graines et préparations. Aucune atteinte rationnelle générale n’est affirmée ; aucune graine du testeur n’est accessible à l’encodeur ou au transducteur.

Le [certificat G043](experiments/lean_global_20261012/validation_043/verification.json) couvre **487 modules et 3137 théorèmes publics audités**, dont 71 nouveaux. Les 478 objets et 1986 entrées G042 sont préservés ; 9 modules fraîchement recompilés, 50 contrôles de génération, 2117 entrées gelées et 4976 fichiers historiques protégés. Rejeu 51.966 s, contre-vérification indépendante avant registre. Registre : 262 affirmations et 45 jalons formels. Le manuscrit/PDF 0.18 certifié de 43 pages reste intact ; G042/G043 n’y sont pas encore incorporés.

**L’objectif intégral reste actif, avec un audit de clôture ciblé comme prochaine étape.** Les énoncés originaux FCL-073/075 doivent être confrontés aux résultats G034–G043 ; le raccord explicite des constantes D6/générales reste à isoler des identités de minima et des limites déjà compilées. Les représentations de mémoires privées mises à jour et les variantes T=0/1 spectrales, autres interfaces, observations non indexées par les labels ou absence d’action neutre sont des extensions distinctes, sans obstacle supposé au périmètre original m,T≥2 et 0<r<m. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire restent ouverts dans le labo général. Aucune minimalité de période ni égalité de constantes entre classes distinctes n’est annoncée. Claude Opus 5.5 High, Sol Max et Luna Max conservés ; la consultation Claude précédente est reconstruite indépendamment dans Lean. Tout local, sans commit, push ni publication ; nouveauté non établie.


## Lean : budgets d’états, noyaux rationnels et graines privées finies — 14 octobre 2026

**Le budget d’au plus m états est raccordé exactement.** Le transport par injection et rétraction préserve les vraies lois jointes de chaque préfixe, les transcripts et toutes préparations pour tout horizon. Une seule machine paddée précède toutes les politiques. Le domaine union de tous k≤m est défini séparément ; ses ensembles de valeurs et vrais infimums égalent ceux du budget exact. Le budget zéro est infaisable pour des labels non vides. Pour m>0, T≥2 et une réponse L→A→L avec action neutre, formule spectrale et atteinte G041 s’appliquent au budget d’au plus m.

**Les approximants rationnels causaux sont construits.** Si chaque loi initiale change d’au plus α en TV et chaque noyau JOINT observation/état suivant d’au plus β, l’erreur des vrais transcripts est au plus α+Tβ, uniformément sur toutes les préparations et politiques comportementales adaptatives. Une seule machine rationnelle exactement normalisée approche toute machine réelle, avec support nul conservé exactement. Dans le domaine spectral G041, les vrais infimum d’erreur et supremum de succès rationnels ont les mêmes valeurs que les objectifs réels. Des machines rationnelles ε-optimales communes sont construites ; aucune atteinte rationnelle générale n’est affirmée.

**Une graine initiale privée finie ne change pas le minimax.** La graine est indépendante de la préparation et des tirages de la machine, conservée dans le testeur et absente de tous noyaux M. Sa vraie récursion jointe seed/histoire/état est définie, puis le mélange conditionnel est prouvé. Le supremum sur toutes tailles de graines finies et toutes politiques conditionnelles, puis l’infimum sur les machines, sont exactement identifiés aux valeurs comportementales. La représentation de toute mémoire privée mise à jour, la construction universelle d’une politique équivalente et les graines mesurables arbitraires restent séparées et non compilées ; Claude fournit une preuve analytique ciblée, relue, sans audit primaire de ses références.

Le [certificat G042](experiments/lean_global_20261012/validation_042/verification.json) couvre **478 modules et 3066 théorèmes publics audités**, dont 70 nouveaux ; 22 définitions/abréviations nouvelles sont aussi compilées, soit 92 nouvelles déclarations au total. Les 470 objets et 1881 inputs G041 sont conservés ; 8 modules fraîchement recompilés, 49 contrôles de génération, 1986 entrées gelées et 4976 fichiers historiques protégés. Rejeu 43.939 s, contrôle indépendant avant mutation du registre. Registre : 262 affirmations et 44 jalons formels. Le manuscrit/PDF 0.18 certifié de 43 pages reste intact ; G042 n’y est pas encore incorporé.

**L’objectif intégral reste actif.** FCL-073/075 intégraux, T=0/1 spectral, variantes d’interface, observations générales ou absence d’action neutre, graines générales, correspondances historiques d’énergies/profils, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire restent ouverts. Aucune minimalité de période, égalité de constantes entre classes distinctes ni limite sans restriction de classe n’est annoncée. Claude Opus 5.5 High via CLI WSL, un tour, plafond 128000 et 45 minutes strictes ; Sol Max et Luna Max conservés. Tout local, sans commit, push ni publication ; nouveauté non établie.


## Lean : minimax causal général et limites opérationnelles — 14 octobre 2026

**Le vrai minimax causal général est compilé.** Pour m>0, T≥2 et n=mq+r>0, avec une action neutre, le succès constant optimisé vaut s=M^(−T) et le vrai minimax TV vaut ε=1−M^(−T). M est le vrai minimum entier sur tous les tenseurs naturels de masse n. Une seule machine atteignante, d’état Fin m, sert toutes les préparations et toutes les politiques comportementales adaptatives randomisées. L’action précède l’observation ; l’horloge est externe et l’état porte toute la mémoire persistante. Aucun succès ni optimalité n’est postulé.

**Les calendriers relient les vrais objectifs.** La purification, la redirection, le pruning et la borne spectrale respectent le même budget d’états. Le mot constant est relié à la vraie loi des transcripts. La réalisation contrôlée domine ponctuellement le transcript idéal pour toute politique comportementale, avec une machine commune. Le vrai supremum sur toutes les lois de préparation est défini et égale le supremum ponctuel ; les deux vrais minimax et leur atteinte sont identifiés. Les cellules nulles et blocs vides sont inclus.

**Les limites G040 sont désormais opérationnelles avec les mêmes données.** Pour m,T≥2 et 0<r<m fixés, un seul terminal choisit les mêmes D, famille finie, période suffisante P>0 et constantes C_s avant toutes les classes et toutes les suites q_n→∞ finalement congrues. Les deux déficits opérationnels scalés q_n⁴[1−s_qn/λ_qn^(−T)] et q_n^(T+4)[λ_qn^(−T)−s_qn] tendent vers T C_s. Les valeurs finies atteintes, classes nulles/strictement positives, supports singuliers et exception matricielle de G040 sont préservés. Les bornes éventuelles O(q⁻⁴) et O(q^(−T−4)) sont compilées sans restriction de classe.

**Les identifications D6/général sont exactes.** À T=3, les modèles causaux sont en bijection et leurs erreurs, supremums et infimums s’accordent pour tout q naturel. Une bijection des cellules identifie les domaines indépendants l3, les normes et les deux vrais minima entier/relaxé D6/général, sans hypothèse de profil ni seuil ajouté. La référence scalaire historique conserve son seuil q≥6 ; sa pente et la normalisation gamma sont raccordées.

**FCL-073 et FCL-075 intégraux restent ouverts.** L’identité spectrale et l’atteinte terminales pour T=0/1, budgets d’au plus m états et padding, variantes d’interface, minimax au-delà d’observations indexées par les labels ou sans action neutre, rationalisation causale et approximants rationnels, graines générales et correspondances historiques encore distinctes ne sont pas clos. Le modèle est déjà défini pour tout T, et la domination contrôlée couvre les autres types finis d’observation. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et l’audit précis d’antériorité restent ouverts. Aucune égalité entre constantes de classes distinctes, minimalité de période ou limite sans restriction de classe n’est affirmée. L’objectif intégral demeure actif ; nouveauté et portée majeure externe non établies.

Le [certificat G041](experiments/lean_global_20261012/validation_041/verification.json) couvre **470 modules et 2996 déclarations publiques auditées**, dont 166 nouvelles. Les 446 objets et 1603 entrées G040 sont conservés ; 24 modules fraîchement recompilés, 48 contrôles de génération, 9 dépendances épinglées, 1881 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 76.603 s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 47 essais, dont 16 échecs ou arrêts, conservent 141 traces exactes. Registre : 262 affirmations et 43 jalons formels. Les 32 fichiers manuscrits 0.2–0.17 et 254 artefacts de vérification antérieurs sont préservés ; manuscrit 0.18-local et PDF WSL de 43 pages synchronisés avec G041, 196 identifiants Lean audités, 172 anciens identifiants, 14 énoncés, 13 preuves et 15 références préservés ; revue visuelle indépendante acceptée.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Les consultations archivées ne remplacent pas les preuves indépendamment compilées. CLI WSL, plafond modèle de 128000 tokens par tour, un tour et 45 minutes strictes, sans continuation ni relance automatique. Aucun nouvel audit primaire extérieur. Tout local, sans commit, push ni publication.


## Lean : noyau complet, positivité des classes et déficits — 14 octobre 2026

**Le noyau complet et la pseudo-inverse IG sont compilés.** Sur le véritable espace des potentiels centrés séparément par mode, l’incidence pondérée construit le Laplacien de tout tenseur non négatif. Le noyau est caractérisé par toutes les contraintes de son support. Pour le profil centré et la pente physique positive, l’énergie étendue est finie exactement lorsque le profil annihile ce noyau entier ; sinon elle vaut +∞. La solution normale est construite. La pseudo-inverse de Moore–Penrose satisfait les quatre équations de Penrose, avec produits de projection et adjoints prouvés ; sa formule donne l’énergie finie et tous les maximiseurs modulo le noyau. Cellules nulles et supports déconnectés sont admis, sans inversibilité postulée.

**Les classes nulles et strictement positives sont caractérisées.** Pour m,T≥2 et 0<r<m fixés, une même borne D≥0 et famille finie de profils, puis une période commune P>0, sont construites avant toutes les classes s<P. Dans chacune, la constante réelle C_s est finie, non négative et atteinte par un couplage IG possédant une vraie graine naturelle. C_s=0 équivaut à l’existence d’une taille q≥2mT de la classe satisfaisant les deux divisibilités GH G032, donc M_q=λ_q à une telle taille ; C_s>0 équivaut à l’absence de toute telle taille. La non-vacuité et une fibre faisable sont dérivées, sans profil ni graine minimisante postulés. La période commune est suffisante et sa minimalité n’est pas affirmée.

**La classe nulle donne une égalité entière exacte éventuelle.** Pour le même P, C_s=0 si et seulement si M_q=λ_q pour TOUT q assez grand congru à s modulo P. Une vraie graine de profil exactement nul est récupérée vers une référence canonique rationnelle transportée ; le certificat GH et la comparaison relaxation≤minimum entier≤candidat donnent l’égalité. Le raffinement de période conserve exactement la valeur limite G039. L’exception matricielle à reste nul est incluse.

**Un seul terminal relie les trois limites aux mêmes D, P et C_s.** Pour TOUTE suite naturelle q_n→∞ finalement dans la classe, q_n³(M_qn−λ_qn)→C_s. Les déficits tensoriels q_n⁴[1−(λ_qn/M_qn)^T] et q_n^(T+4)[1/λ_qn^T−1/M_qn^T] tendent tous deux vers T C_s. Les vrais minima et leurs rapports de premier ordre fournissent les dénominateurs positifs, déjà strictement positifs dès q≥1 ; C_s=0 est permis. Ces conséquences portent sur les tenseurs.

**FCL-073 causal, FCL-075 intégral et le raccord D6 opérationnel restent ouverts.** Les identifications complètes générales/causales/opérationnelles, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et l’audit précis d’antériorité ne sont pas clos. Une récupération directe des cibles irrationnelles peut rester une formalisation séparée. Aucune égalité des constantes de classes distinctes ni limite sans restriction de classe n’est affirmée. Le goal intégral demeure actif ; nouveauté et portée majeure externe non établies.

Le [certificat G040](experiments/lean_global_20261012/validation_040/verification.json) couvre **446 modules et 2830 déclarations publiques auditées**, dont 69 nouvelles. Les 434 objets et 1407 entrées G039 sont conservés ; 12 modules fraîchement recompilés, 47 contrôles de génération, 9 dépendances épinglées, 1603 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 47.310 s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 25 essais, dont 10 échecs ou arrêts, conservent 75 traces exactes. Registre : 262 affirmations et 42 jalons formels. Les 30 fichiers manuscrits 0.2–0.16 et 201 artefacts de vérification antérieurs sont préservés ; manuscrit 0.17-local et PDF WSL de 40 pages synchronisés avec G040, 172 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés ; revue visuelle indépendante acceptée.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Les consultations archivées ne remplacent pas les preuves indépendamment compilées. CLI WSL, plafond modèle de 128000 tokens par tour, un tour et 45 minutes strictes, sans continuation ni relance automatique. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.


## Lean : limite entière générale par classe et densité énergétique — 14 octobre 2026

**La limite normique entière générale par classe est compilée.** Pour chaque format fixé m,T≥2 et 0<r<m, Lean construit D≥0, une même famille finie de profils centrés et une période suffisante P>0 avant toutes les classes s<P. Dans chacune, le minimum variationnel sur les couples orientation/profil possédant une vraie graine naturelle GH de cette classe est fini et atteint par un couplage IG faisable. Le vrai écart q_n³(M_qn−λ_qn) converge vers ce minimum pour TOUTE suite q_n→∞ finalement congrue à s modulo P. M_q optimise tous les tenseurs naturels de masse mq+r ; λ_q est le vrai minimum relaxé. La graine n’est jamais supposée minimisante. Les constantes de classes différentes ne sont pas affirmées égales et la période n’est pas déclarée minimale.

**La borne supérieure est construite depuis le candidat énergétique atteint.** La densité rationnelle conserve exactement masse, marges, degrés et support nul dans chaque fibre IG, puis les énergies convergent aussi en EReal, +∞ inclus. Une vraie référence canonique transportée permet de rendre le support dominant positif à coût énergétique arbitrairement petit, puis de rationaliser sans perdre cette positivité. G038 récupère des tenseurs naturels de profil exact sur toute la classe avec offset cellulaire borné. Le défaut AM–GM et le Poincaré de couche localisent tous les vrais maximiseurs, bords inclus. Le test inverse normalisé restitue chacun exactement ; compacité et expansion G036 majorent la vraie norme. Cette majoration donne le limsup du minimum entier ; G037 donne le liminf. Le cas exceptionnel T=2 à reste nul emploie M=λ exact et une constante de classe nulle, sans coercivité supposée.

**FCL-075 intégral et le raccord causal restent ouverts.** Restent classification et positivité des classes obstructives, critère complet du noyau et formule pseudo-inverse, constantes des déficits inverse-puissance et correspondances complètes D6/générales/opérationnelles. Une récupération directe des cibles irrationnelles peut encore être formalisée séparément ; la preuve de limite entière traite déjà les optimiseurs irrationnels par approximation énergétique. FCL-073 causal, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité restent ouverts. Le goal intégral demeure actif.

Le [certificat G039](experiments/lean_global_20261012/validation_039/verification.json) couvre **434 modules et 2761 déclarations publiques auditées**, dont 80 nouvelles. Les 421 objets et 1117 entrées G038 sont conservés ; 13 modules fraîchement recompilés, 46 contrôles de génération, 9 dépendances épinglées, 1407 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 51.532 s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 68 essais, dont 24 échecs, conservent 204 traces exactes. Registre : 262 affirmations et 41 jalons formels. Les 28 fichiers manuscrits 0.2–0.15 et 155 artefacts de vérification antérieurs sont préservés ; manuscrit 0.16-local et PDF WSL de 37 pages synchronisés avec G039, 154 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Consultation abstraite ciblée sur la normalisation terminée en 120.520 s, un tour et 14134 tokens de sortie, dont 8454 de raisonnement, sans fichier privé joint. CLI WSL, plafond 128000 tokens et 45 minutes strictes, sans relance automatique ni Batch. Les résultats retenus sont contre-vérifiés et compilés indépendamment. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.


## Lean : régularisation singulière et récupération entière orientée — 13 octobre 2026

**L’énergie singulière et le retour canonique sont compilés.** L’énergie IG est un supremum EReal sur tous les potentiels centrés. Pour tout mélange (1−η)B+ηB0, avec B0 non négatif, η→0 et finalement 0≤η<1, son énergie converge vers celle de B, y compris +∞. La faisabilité est conservée lorsque B et B0 appartiennent à la même fibre IG. La domination quadratique transfère un majorant réel explicite sans supposer la finitude de toutes les énergies. Les permutations indépendantes des labels de chaque mode transportent exactement domaines, degrés, profils, objectifs, énergie étendue et graines ; les permutations ramenant une orientation donnée au profil canonique sont construites.

**Une seule période positive précède toutes les données de récupération.** Pour m,T≥2 et 0<r<m, Lean construit P>0 avant q0, les groupes hauts, la graine et la cible. Pour toute orientation possédant r labels hauts par mode, toute vraie graine naturelle A0 de structure GH à q0≥2mT et toute cible IG faisable rationnelle B de cette orientation, il construit des tenseurs naturels pour chaque q≥q0 dans la classe q0 modulo P. Marges, support GH et profil centré sont exacts ; les cellules normalisées convergent vers B et |A(e)−qB(e)| possède une borne commune à toutes les tailles et cellules. La graine et les tenseurs récupérés ne sont pas déclarés minimiseurs énergétiques. Ni densité rationnelle ni récupération des cibles irrationnelles ne sont encore prouvées.

**Le contre-exemple exceptionnel est intégré et relié au vrai B0.** À m=4,T=2,r=2,q=16, une graine naturelle structurée et un couplage IG faisable ont une énergie +∞ à la pente physique 1/2. La direction grossière xK est dans le noyau de la référence canonique B0, contrairement au contraste haut-bas uniforme, d’énergie quadratique 4. L’orthogonalité de δ à xK ne suffit donc pas à assurer une énergie finie pour tout couplage plus déconnecté. Le prototype antérieur et ses 63 artefacts restent intacts ; sa promotion à G038 complète les ouvertures historiques décrites plus bas sans réécrire les archives.

**Le limsup général reste ouvert.** G037 conserve l’extraction des vrais minimiseurs et le minimum énergétique fini, atteint, minorant le vrai liminf de chaque classe. Restent la densité affine rationnelle exacte, la majoration de la vraie norme bords inclus et le limsup récupérant ce minimum, puis l’égalité de limite, le critère complet du noyau, la positivité des classes obstructives et les conséquences D6/générales/opérationnelles. Le pont causal général FCL-073, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité restent ouverts. Le goal intégral demeure actif.

Le [certificat G038](experiments/lean_global_20261012/validation_038/verification.json) couvre **421 modules et 2681 déclarations publiques auditées**, dont 105 nouvelles. Les 410 objets et 905 entrées G037 sont conservés ; 11 modules fraîchement recompilés, 45 contrôles de génération, 9 dépendances épinglées, 1117 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 37.229 s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 32 essais, dont 17 échecs, conservent 96 traces exactes. Registre : 262 affirmations et 40 jalons formels. Les 26 fichiers manuscrits 0.2–0.14 et 128 artefacts de vérification antérieurs sont préservés ; manuscrit 0.15-local et PDF WSL de 34 pages synchronisés avec G038, 139 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Aucun nouvel appel Claude pour ce lot : la consultation abstraite terminale antérieure est corrigée et vérifiée indépendamment. CLI WSL, un tour, 128000 tokens de sortie maximum et 45 minutes strictes, sans relance automatique ni Batch. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.


## Développement Lean isolé : énergie IG infinie — 13 octobre 2026

Le prototype local `experiments/general_singular_kernel_counterexample_20261013` compile et passe la contre-vérification Sol/Luna. Pour m=4,T=2,r=2, il construit une vraie graine naturelle GH à q=16, son profil centré δ et un couplage B IG faisable, puis prouve Φ(B,δ)=+∞ avec la pente scalaire effective c=1/2. Un test centré vérifie Q_B(x)=0 et δ·x=−2 ; son homothétie donne J_B(a·x)=a/2 pour tout réel a. Les 15 essais, dont quatre échecs, conservent leurs sources, journaux et paramètres ; l’audit de huit énoncés ne requiert que les axiomes logiques admis.

**Ce prototype est distinct du certificat G037**, qui conserve 410 modules, 2576 déclarations et 39 jalons formels au registre ; le manuscrit0.14 et son PDF WSL de33pages restent intacts. La graine n’est pas affirmée minimisante. La famille pour tout q, sa convergence cellulaire et le raccord Lean entre la direction grossière et le noyau de B0 restent ouverts. La réconciliation rationnelle distingue x_K (signes opposés entre modes) du contraste haut-bas uniforme ; les contre-revues précédentes restent conservées avec ce complément explicite.

Prochaine étape : intégrer le prototype au prochain lot global, puis formaliser domination/régularisation de l’énergie singulière, transport des orientations, densité affine rationnelle et récupération/limsup à période suffisante. FCL-073 causal, FCL-075 intégral, obligations historiques et antériorité restent ouverts. Le goal demeure actif, tout local, sans commit, push ni publication.


## Lean : extraction des vrais minimiseurs, atteinte et liminf IG par classe — 13 octobre 2026

**Les convergences IG ne sont plus des prémisses de l’extraction.** Pour m,T≥2 et 0<r<m fixés, toute suite q_n→∞ de vrais minimiseurs naturels possède une sous-suite strictement croissante où l’orientation haute et le profil centré sont exactement constants. Les cellules A/q et le vrai écart q³(M−λ) convergent conjointement, avec un cluster réel L dans [0,C], C construit par G033. Le tenseur limite satisfait toutes les contraintes IG fermées, le profil est centré et son énergie physique est ≤L. Zéros et supports déconnectés sont admis ; l’orientation peut différer entre modes.

**Le minimum énergétique de classe est fini et atteint, et minore le vrai liminf.** Une borne D et sa famille finie G034 sont choisies une seule fois avant toutes les périodes P>0 et tous les résidus s<P. Le domaine variationnel conserve uniquement les couples (high,δ) de cette famille possédant une VRAIE graine naturelle structurée de la classe à q≥2mT, sans exigence de minimalité de cette graine, et les couplages B faisables pour la même orientation. Les fibres vides contribuent +∞. La compacité de B et la semi-continuité inférieure de l’énergie EReal donnent l’atteinte ; un candidat fini est construit par extraction depuis les vrais minimiseurs de q=s+Pn. Pour toute suite divergente restant finalement dans la classe, ce minimum variationnel minore le liminf EReal exact de q³(M−λ). Aucune graine, convergence, valeur optimale ou limite de cluster n’est postulée dans le terminal global.

**L’égalité de limite IG et le pont causal général restent ouverts.** Une graine à une taille ne prouve pas une récupération sur toute la classe. Restent transport des incréments/orientations, récupération de tous les profils ensemencés, densité et régularisation rationnelles, limsup, période explicite suffisante pour l’égalité, positivité des classes obstructives, formule pseudo-inverse complète, correspondances D6/générales/opérationnelles et causal général FCL-073. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité restent ouverts. Le goal intégral demeure actif et non achevé.

Le [certificat G037](experiments/lean_global_20261012/validation_037/verification.json) couvre **410 modules et 2576 déclarations publiques auditées**, dont 38 nouvelles. Les 395 objets et 735 entrées G036 sont conservés ; 15 modules fraîchement recompilés, 44 contrôles de génération, 9 dépendances épinglées, 905 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 47.076 s, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 26 essais, dont 5 échecs, conservent 78 traces exactes. Registre : 262 affirmations et 39 jalons formels. Les 24 fichiers manuscrits 0.2–0.13 et 110 artefacts de vérification antérieurs sont préservés ; manuscrit 0.14-local et PDF WSL de 33 pages synchronisés avec G037, 124 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. La nouvelle consultation abstraite ciblée sur le limsup est terminée et archivée séparément, sans statut de preuve Lean ; elle ne fournit aucune prémisse à G037. CLI WSL en un tour, 128000 tokens de sortie maximum et 45 minutes strictes, aucun code source joint, pas de relance automatique. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.


Contre-revue de la consultation limsup : un corollaire de finitude universelle dans le format exceptionnel est réfuté par un contre-exemple T=2,m=4,r=2, conservé avec contrôle rationnel exact dans `experiments/claude_general_singular_limsup_abstract_20261013`. Sa formalisation Lean universelle reste ouverte. G037, qui autorise une énergie infinie, n’en dépend pas. Le plan retient seulement les lemmes analytiques à contre-vérifier et à compiler ; il conserve la famille D de G037 plutôt que de supposer fini l’ensemble de toutes les graines structurées.

## Lean : noyau IG singulier et minoration conditionnelle des clusters — 13 octobre 2026

**Le vrai test normalisé IG est compilé, supports singuliers compris.** Au pas d’amplitude q⁻², le produit fini a un reste cubique contrôlé, le centrage pondéré est exact et la correction q⁴ du normaliseur est dérivée. Le test appartient finalement au vrai domaine de T vecteurs indépendants non négatifs de norme ℓT unitaire, bords inclus. L’énergie est un supremum EReal sur tous les potentiels centrés, pouvant valoir +∞. La bijection u=(m/T)x identifie exactement l’objectif −cδ·u/m−Q_B(u)/(2m) à l’objectif physique −cδ·x/T−mQ_B(x)/(2T²). Aucune inversibilité, connexité ni borne positive sur les cellules de B n’est supposée.

**Le raccord GH est exact dans sa portée conditionnelle.** Fixer m,T≥2,0<r<m, un choix high indépendant entre modes mais fixé le long d’un filtre non trivial, q→∞, et des tenseurs naturels de masse mq+r, marges q/q+1 et support GH adjacent finalement. Sous les convergences explicites A/q→B et profil centré→δ, Lean dérive les masses GH, l’évaluation de la référence égale au vrai minimum relaxé λ, qR→−scalarRootSlope·δ/m et les contraintes IG de B (non-négativité, marges unitaires, masse m, support et degrés limites), ainsi que le centrage de δ. Tout cluster fini L du vrai écart q³(norm(A)−λ) vérifie Φ(B,δ)≤L ; si Φ=+∞, cet écart diverge vers +∞. Le cas de reste de couche nul reste inclus.

**La limite IG entière générale et le pont causal restent ouverts.** Le lot ne construit pas l’extraction high/profil/B depuis tous les minimiseurs, ni le liminf global par classe. Restent transport des incréments, graines pour tous les profils/classes, densité et régularisation rationnelles, limsup, finitude et atteinte de l’énergie minimale, vraie limite entière complète et correspondances D6/générales/opérationnelles. FCL-073 conserve ses profils et son développement scalaire G034/G035, mais son pont causal général est ouvert. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées, correspondances historiques et antériorité restent ouverts. L’objectif intégral demeure ouvert et le suivi automatique du goal est de nouveau actif. L’incident transitoire de capacité du modèle, distinct de tout blocage scientifique, est consigné avec sa reprise.

Le [certificat G036](experiments/lean_global_20261012/validation_036/verification.json) couvre **395 modules et 2538 déclarations publiques auditées**, dont 82 nouvelles. Les 381 objets et 695 entrées G035 sont conservés ; 14 modules fraîchement recompilés, 43 contrôles de génération, 9 dépendances épinglées, 735 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 50.388 s, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 77 essais de développement, dont 34 échecs, conservent 231 traces exactes. Deux journaux gardent des conseils informatifs ring_nf, sans avertissement ni erreur. Registre : 262 affirmations et 38 jalons formels. Les 20 artefacts manuscrits0.2–0.11 sont préservés ; manuscrit0.13-local et PDF WSL de 32 pages synchronisés avec G036, 114 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés. La version0.12 reste intacte ; 0.13 explicite q→∞ et les paramètres scalaires généraux.

Orchestration Claude Opus5.5High / Sol Max / Luna Max conservée. Le CLI Claude WSL garde un tour, plafond128000tokens de sortie et45minutes strictes, sans Batch ni relance automatique. La consultation abstraite terminée a fourni le plan analytique, ensuite implémenté et vérifié en Lean ; aucun fichier privé n’y était joint. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.


## Lean : expansion contrôlée des minima et récupération IG construite — 13 octobre 2026

**Le développement scalaire de FCL-073 est compilé pour les vrais minima.** À format fixé m,T≥2 et 0<r<m, poser p=r/m, β=Tr/m−floor(Tr/m), g=Tp(1−p) et V=T²p(1−p)−β(1−β)>0. Pour tout q≥2mT, la vraie racine GH construite satisfait |q(z_q−1)−g/V|≤3mT³2^T/q. La relaxation permet toutes les cellules réelles non négatives à marges naturelles, tandis que le domaine entier impose seulement des cellules naturelles et la masse totale. La norme optimise T vecteurs indépendants non négatifs de norme ℓT unitaire, bords inclus. Le vrai minimum relaxé vérifie |λ_q−q−r/m−g²/(2Vq)|≤19m²T⁸4^T/q². Le vrai minimum sur TOUS les tenseurs naturels de masse mq+r a le même développement au-delà d’un seuil construit, avec constante19m²T⁸4^T+C, où C est dérivée du majorant inverse-cubique G033. Les limites des corrections scalées valent g²/(2V) le long de tout paramètre naturel divergent. Aucun équilibre/support initial des concurrents entiers ni racine asymptotique supposée.

**La récupération IG construit désormais les incréments.** Pour un même groupe haut de cardinal r dans chaque mode, Lean produit une période suffisante P=M_k M_(k+1)>0 et un incrément naturel H=PB₀ avec masse, marges, support et degrés exacts. Le produit des dénominateurs construit K=PMB pour tout B rationnel faisable, cellules nulles comprises. Depuis une vraie graine explicite A₀ centrale et équilibrée à q₀≥2mT, le profil est préservé pour tous les q₀+Pn et les cellules normalisées convergent vers B. B₀ est lui-même rationnel ; A₀+nH converge vers B₀ sans prémisse supplémentaire de couplage. Aucune minimalité de P ni graine pour chaque profil de réseau n’est affirmée.

**FCL-073/075 intégraux restent ouverts.** Pour 073, il reste le pont causal général identifiant le succès robuste à M^(−T). Pour 075, restent le transport des groupes hauts indépendants, les profils/graines par classe, l’énergie singulière, les deux bornes du vrai minimum, la régularisation rationnelle, l’atteinte et la limite générale par classe, puis les conséquences opérationnelles et la correspondance D6/général complète. Les anciennes constantes/seuils FCL-071, obligations arithmétiques/historiques et l’antériorité restent ouverts. Le goal intégral demeure actif.

Le [certificat G035](experiments/lean_global_20261012/validation_035/verification.json) couvre **381 modules et 2456 déclarations publiques auditées**, dont 42 nouvelles. Les 373 objets et 666 entrées G034 sont conservés ; 8 modules fraîchement recompilés, 42 contrôles de génération, 9 dépendances épinglées, 695 entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne 81.680 s. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 59 essais de développement, dont 31 échecs, conservent 177 traces source/journal/paramètres. Registre : 262 affirmations et 37 jalons formels. Les 18 artefacts manuscrits 0.2–0.10 sont préservés ; manuscrit 0.11-local et PDF WSL de 30 pages synchronisés avec G035, 104 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références préservés.

Orchestration Claude Opus 5.5 High, Sol Max et Luna Max conservée. La consultation abstraite sur la minoration IG singulière est terminée et relue : un tour CLI WSL en 174,478 s, 22 295 tokens de sortie, sans fichiers privés joints, sous le plafond de 128 000 tokens et 45 minutes strictes. Sa proposition reste analytique et non compilée ; elle n’est pas une prémisse de G035. Aucun nouvel audit primaire extérieur, nouveauté non établie, tout local, sans commit, push ni publication.


## Lean : profils centrés et première limite scalaire GH — 13 octobre 2026

**Le sous-résultat des profils de FCL-073 est compilé.** Pour chaque format fixé m,T≥2 et 0<r<m, Lean construit D≥0 et Q≥1, puis borne les écarts des degrés GH des DEUX couches de CHAQUE vrai minimiseur naturel de masse mq+r, à chaque mode et label. Le même résultat vaut pour tous les quasi-minimiseurs d’écart≤C/q³, avec C fixé. Les groupes hauts, marges q/q+1, support et masses sont dérivés de G033 ; aucune hypothèse initiale de balance, profil, symétrie ou connexité n’est ajoutée. Leurs profils centrés appartiennent à une seule famille finie indépendante de q, sur le réseau de dénominateur suffisant T·r·(m−r). Cela ne borne pas le nombre de tenseurs réalisant un profil. L’exception T=2,m=2r a exactement le profil GH pour tous ses minimiseurs et tout q≥1.

V>0, les normalisations D6, la vraie racine GH construite et q(z_q−1)→g/V sont également compilés. Les inverse-puissances des vrais minima satisfont les majorants relatif O(q⁻⁴) et absolu O(q⁻(T+4)). Ces conséquences tensorielles restent distinctes du succès causal général. La récupération entière IG est compilée sur toute classe énumérée q₀+P₀n, avec couverture des q≥q₀ du résidu, mais sous hypothèses explicites sur une vraie graine et deux incréments naturels ; domaine, marges, support, profil, offset borné et convergence cellulaire sont prouvés. La période et les incréments canoniques restent à construire.

**FCL-073 et FCL-075 intégraux restent ouverts.** Restent l’expansion contrôlée de λ/M au second ordre, le pont causal général, l’énergie IG singulière, les deux bornes du vrai minimum entier sur chaque classe, la régularisation et les conséquences complètes. Les constantes historiques FCL-071, les obligations arithmétiques/historiques plus larges et l’antériorité restent ouvertes. Le goal FCL-073 puis FCL-075 est actif ; aucun objectif intégral n’est déclaré achevé.

Le [certificat G034](experiments/lean_global_20261012/validation_034/verification.json) couvre **373 modules et 2414 déclarations publiques auditées**, dont 66 nouvelles. Les 364 objets et 638 entrées G033 sont conservés ;9 modules sont fraîchement recompilés,41 générateurs et9 dépendances épinglées contrôlés, avec 666 entrées gelées et 4976 fichiers historiques protégés. Rejeu local hors ligne 45.928 s. Zéro avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 72 tentatives de développement, dont 32 échecs, conservent 216 traces source/journal/paramètres. Registre : 262 affirmations, 36 jalons formels. Manuscrits 0.2–0.9 préservés. Le manuscrit 0.10-local et son PDF WSL de 28 pages sont synchronisés avec G034 : 95 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés.

Orchestration : Claude Opus 5.5 High pour les difficultés majeures, Sol Max pour l’implémentation, Luna Max pour les vérifications. Après choix explicite de l’utilisateur, les futures consultations gardent le CLI WSL, High, timeout 2700 s et plafond maximal 128000 tokens par tour ; le nouveau lanceur limite à un tour, sans relance automatique, et cible une difficulté par consultation. La consultation IG terminée en 33 min 49 s a utilisé deux tours et 220225 tokens cumulés ; ses propositions sont archivées séparément et ne sont pas des prémisses de G034. Tout local, sans commit, push ni publication.


## Lean : structure éventuelle de tous les minimiseurs entiers — 13 octobre 2026

**FCL-072 est formalisé et compilé.** Pour chaque format fixé m,T≥2 et 0<r<m, Lean construit C≥0 et Q≥1, puis prouve pour tout q≥Q que le vrai minimum entier de masse mq+r a un écart compris entre 0 et C/q³ au minimum relaxé. Tous les minimiseurs naturels ont des marges q/q+1. Après choix indépendant de leurs r états hauts dans chaque mode, leur support est dans les couches k et k+1, où k=floor(Tr/m), de masses n−b et b=Tr(q+1)−kn. Aucun équilibre, support, symétrie, connexité ou stationnarité n'est supposé au départ.

Le majorant est dérivé d'une référence GH constante par couche, d'un véritable arrondi naturel, de l'activité des couches dominantes, d'une coercivité par chemins explicites et d'un résidu en q⁻¹. Les concurrents de bord sont inclus. Le cas T=2,m=2r atteint exactement la relaxation pour tout q≥1. **FCL-071 reste partiellement formalisé** : les nouvelles constantes sont grossières et ne remplacent pas une preuve de la formule et du seuil historiques EC.1, ni tous les détails du même témoin dans le cas exceptionnel. Aucun classement interne des tenseurs des deux couches ni formule exacte de l'optimum dans toutes les classes obstructives n'est annoncé.

Le [certificat G033](experiments/lean_global_20261012/validation_033/verification.json) couvre **364 modules et 2348 déclarations publiques auditées**, dont 167 nouvelles. Les 345 objets et 576 entrées G032 sont conservés ; 19 modules sont fraîchement recompilés, 40 générateurs et 9 dépendances épinglées contrôlés, avec 638 entrées gelées. Rejeu local hors ligne : 136,902 s. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 193 essais de développement, échecs compris, ont leurs sources, journaux et paramètres archivés. Registre : 262 affirmations et 35 jalons formels ; versions 0.2–0.8 préservées.

Le pont causal général, les limites IG hors D6, les conséquences arithmétiques complètes, le rattrapage historique et l'antériorité restent ouverts. Une contre-expertise Claude globale et sa contre-revue locale sont conservées séparément ; elles ne remplacent ni preuve Lean ni relecture humaine extérieure. Le manuscrit 0.9-local et son PDF WSL de 27 pages sont synchronisés avec G033 ; les 14 énoncés, 13 preuves et 15 références antérieurs sont préservés, avec 85 identifiants Lean audités. Objectif intégral inachevé ; tout local, sans commit ni publication.

## Lean : critère entier GH.5 et écart strict — 13 octobre 2026

**Le critère entier GH.5 et l'écart strict sont maintenant compilés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, le vrai minimum sur tous les tenseurs naturels de masse n=mq+r égale le minimum relaxé λ si et seulement si T*r divise k*a et T*(m−r) divise (T−k)*a. Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Quand une condition échoue, le vrai minimum entier est strictement supérieur à λ. Les cas b=0, k=0 et k=T−1 sont inclus ; aucune balance, symétrie, connexité ou restriction de support n'est imposée au domaine entier initial.

La nécessité applique la classification G031 au cast réel d'un tenseur naturel qui atteint λ, puis utilise l'intégralité des degrés de la couche k. La suffisance transforme les deux divisibilités en données de degrés entiers et réalise de vraies couches naturelles CP avec leurs masses, supports et marges exacts. Le tenseur somme satisfait le profil GH et atteint donc λ. Le domaine naturel complet est fini et non vide ; son vrai minimum est atteint. Cette finitude et la non-atteinte de λ donnent l'écart strict, sans grille ni solveur flottant. La norme reste le vrai supremum sur T vecteurs indépendants non négatifs de norme lT unitaire, bords inclus.

Les conditions de la couche supérieure sont déduites des deux premières. Pour m=2,r=1, Lean prouve aussi l'équivalence avec T divisant n*k*(k+1), sur les vrais paramètres finis et tout q≥1.

**FCL-062 reste partiellement formalisé** : le critère tensoriel GH.5, la réalisation naturelle et l'écart strict sont compilés ; le transducteur général et le succès robuste λ^(−T) restent ouverts. FCL-061 demeure clos dans sa portée G030/G031. PB/FCL-140 conserve la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. FCL-071/072, les limites IG et le raccord causal généraux, les rayons entiers complets, la hauteur, Presburger, le corps minimal du témoin et la correspondance historique exhaustive restent dans l'objectif.

Le [certificat](experiments/lean_global_20261012/validation_032/verification.json) couvre **345 modules et 2181 déclarations publiques auditées**, dont 19 nouvelles. Les 340 objets et 554 entrées G031 sont conservés ; 5 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 39 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.7 sont préservés ; tous les essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 44.393s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.8-local**, PDF WSL de 27 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 34 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : classification de tous les minimiseurs GH généraux — 13 octobre 2026

**Tous les minimiseurs de la relaxation GH générale sont maintenant caractérisés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, un tenseur réel non négatif de masse n=mq+r à marges naturelles minimise la vraie norme multilinéaire si et seulement s'il possède le profil GH à deux couches. Les groupes hauts, de cardinal r, sont indépendants dans chaque mode. Toutes les marges individuelles valent q/q+1 ; le support est dans les couches k et k+1, de masses a et b ; leurs quatre degrés sont constants et égaux à (T−k)a/(T(m−r)), (T−k−1)b/(T(m−r)), ka/(Tr) et (k+1)b/(Tr). Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Les cas b=0, k=0 et k=T−1 sont inclus.

La nécessité part d'un minimiseur arbitraire du vrai domaine. La sélection des groupes hauts et l'égalité de la sécante entière imposent leurs sommes exactes et le support ; un test strictement positif atteint alors la vraie norme. La stationnarité des mT coordonnées indépendantes, démontrée par variation normalisée, les bornes q<λ<q+1 et l'intégralité des marges imposent l'équilibre individuel. Le double comptage ferme les quatre formules de degrés. La réciproque donne une vraie minimalité globale. Aucun équilibre, support, symétrie, connexité ou stationnarité n'est supposé au départ ; des cellules nulles sont admises. Aucune stationnarité d'un maximiseur arbitraire situé au bord n'est revendiquée.

**FCL-061 est formalisé dans son domaine tensoriel précis**, avec valeur et unique maximum scalaire G030 puis classification complète G031. Le domaine des cellules entières est distinct : FCL-062/GH.5, FCL-071/072, les limites IG et le raccord causal généraux restent ouverts. PB/FCL-140 demeure clos dans la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. NP53.1 et les contre-exemples G029 sont préservés ; rayons entiers complets, hauteur, Presburger, corps minimal du témoin et correspondance historique exhaustive restent dans l'objectif.

Le [certificat](experiments/lean_global_20261012/validation_031/verification.json) couvre **340 modules et 2162 déclarations publiques auditées**, dont 57 nouvelles. Les 331 objets et 526 entrées G030 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 38 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.6 sont préservés ; les 33 essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 43.307s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.7-local**, PDF WSL de 26 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 33 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : valeur exacte du minimum GH général à tout q positif — 13 octobre 2026

**La valeur du vrai minimum relaxé GH est maintenant compilée pour tous m,T≥2, q≥1 et 0<r<m.** Le domaine contient tous les tenseurs réels non négatifs de masse n=mq+r dont les marges à un indice sont naturelles. Le minimum de la vraie norme multilinéaire sur T profils indépendants non négatifs de norme lT unitaire, bords inclus, est égal au supremum sur z>0 du quotient (a z^k+b z^(k+1))/((m−r)+r z^T). Les paramètres sont exacts : H=r(q+1), k=⌊TH/n⌋, b=TH modulo n, a=n−b. Le cas b=0 et les indices k=0,T−1 sont inclus. La racine z>1 est construite à partir de F(1)=T(m−r)r>0 ; son existence n’est pas une prémisse du théorème final. L’unicité du maximiseur scalaire est aussi compilée, après dérivation réelle de la condition stationnaire.

Un vrai candidat est produit par réalisation CP naturelle puis division par une échelle positive. Ses marges sont exactement q/q+1 et sa norme égale le quotient. La borne inférieure compare tous les concurrents réels à marges entières, sans supposer équilibre, support, symétrie ou connexité : elle choisit r marges de somme≥r(q+1) séparément dans chaque mode puis applique la sécante entière. La compacité du domaine, la continuité de la vraie norme, l’atteinte du vrai infimum, les permutations indépendantes, les mélanges contractants et une descente finie vers un minimiseur équilibré sont aussi compilés.

**FCL-061 reste partiellement formalisé** : la valeur exacte et l’atteinte sont établies ; la nécessité de toutes les conditions de couche pour TOUS les minimiseurs reste ouverte. Existence d’un minimiseur équilibré ne signifie pas équilibre de chaque minimiseur. GH.5 entier, FCL-071/072, limites IG et raccord causal généraux, exigences pondérées et anciennes normalisations restent dans l’objectif. PB général conserve sa portée G028 ; NP53.1 et les contre-exemples du jalon G029 sont préservés. Incréments fixes, hauteur et Presburger complets restent ouverts.

Le [certificat](experiments/lean_global_20261012/validation_030/verification.json) couvre **331 modules et 2105 déclarations publiques auditées**, dont 85 nouveaux théorèmes. Les 322 objets et 496 entrées G029 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 37 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.5 sont préservés ; les sources, journaux et paramètres de chaque essai, y compris les échecs, sont archivés. Les sous-agents utilisent Sol, effort Max, jamais Ultra.

Le manuscrit **0.6-local**, PDF WSL de 25 pages, actualise la carte de couverture sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre reste à 262 affirmations et atteint 32 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : corps des optima, noyau spectral général et contre-exemples — 13 octobre 2026

**Les corps des couplages optimaux D6 sont désormais raccordés dans Lean à leur énergie de degré six.** Pour tout profil éventuellement CP sur une classe résiduelle non vide et tout couplage physiquement faisable dont la vraie énergie est E*, Lean extrait une graine CP assez grande, dérive la rationalité et le centrage des charges, puis une solution stationnaire même si le Laplacien est singulier. Le corps des 4096 cellules spatiales contient ℚ(E*), au moins une cellule est irrationnelle et, si toutes sont algébriques, son degré est divisible par 6. L’égalité énergétique optimale est explicite ; ni appartenance au corps, ni inversibilité ou symétrie ne sont supposées. Le dernier wrapper utilise l’algébricité des cellules spatiales, exactement comme le manuscrit. Le degré minimal du corps du témoin particulier reste ouvert.

Le vrai supremum tensoriel à m états et T modes indépendants, ses faces et le changement probabilités/amplitudes sont compilés. Un candidat réel GH est construit à partir de tenseurs naturels CP et sa norme est identifiée sous stationnarité positive explicite. Existence de cette racine, réduction du minimum général, FCL-071/072 et raccord opérationnel général restent ouverts. PB général reste clos dans la portée précise de G028 : même canonique éventuellement CP, minimum sur toute classe admissible non vide, sans classification à petit q.

Deux contre-exemples historiques sont compilés : FCL-083, variance globalement minimale 4/25 mais équation propre perdue et vraie énergie EReal strictement supérieure au test de Rayleigh ; FCL-135, témoin équilibré éventuellement CP sur q≡29mod42 dont l’orbitope complet exclut tout profil CP de norme N0. Pour 083, la comparaison avant/après échange demeure distincte du noyau compilé. Des lemmes de rigidité déduisent une orientation fixe depuis un vrai rayon affine proche ; une séparation uniforme de E* en den(x)^−6 est prouvée. Le liminf strict des incréments fixes, la borne de hauteur des vraies énergies, la constante explicite et Presburger restent ouverts : FCL-220 n’est que partiellement formalisé, FCL-221 reste ouvert.

Le [certificat](experiments/lean_global_20261012/validation_029/verification.json) couvre **322modules et2020déclarations publiques auditées, dont156nouveaux théorèmes**. Les 310 objets et 466 entrées de G028 sont conservés ; les12nouveaux modules sont fraîchement recompilés en83.043s, avec 36 générateurs et 9 dépendances épinglées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les versions 0.2/0.3/0.4 sont préservés ; 109 tentatives de développement, échecs inclus, ont sources, journaux et métadonnées exacts. Le générateur dynamique historique est vérifié sur son instantané G028. Quatre contre-revues, sous-agents Sol Max sans Ultra.

Le manuscrit **0.5-local** et son PDF WSL de 25 pages synchronisent cette frontière. Le registre garde 262 affirmations scientifiques et atteint 31 jalons formels. Aucune nouvelle source primaire extérieure n’a été auditée ; antériorité non établie. Objectif intégral encore inachevé ; tout local, sans commit ni publication.

## Lean : minimum PB général et réalisabilité CP — 13 octobre 2026

**Le minimum PB général sur chaque classe CP admissible non vide est maintenant formalisé et compilé.** Pour m,T≥2 et 0<r<m, tout profil éventuellement CP est réalisé à un indice assez grand, q≥2mT. Le retour construit une population rationnelle équilibrée, efface ses dénominateurs, équilibre les blocs du même clone et revient exactement aux m labels. Le quotient est identifié au même profil canonique dans toute la classe ; sa réalisabilité CP éventuelle, son minimum global et la somme quadratique historique N0 sont déduits. Les périodes sont positives, les résidus valides et les produits pente×période entiers ; une vraie graine CP assez grande témoigne de la non-vacuité de la classe. Aucun classement des optima à petit q n'est affirmé.

Le support IG, ses marges et leur invariance par permutation sont explicites. Les charges centrées et la normalisation sont démontrées pour les profils concernés ; le raccord au dual physique utilise horizon=T. Un vrai couplage faisable et minimisant est construit. Les comparaisons concernent les vrais infima/suprema EReal, y compris +∞ ; aucune unicité ni finitude générale du minimum n'est ajoutée. La dilation est uniquement une comparaison mathématique, sans mémoire opérationnelle supplémentaire. FCL-140 reçoit cette correspondance compilée ; les résultats spectraux/opérationnels généraux hors D6, les conséquences NP53 complètes et le rattrapage historique restent ouverts.

Le [certificat](experiments/lean_global_20261012/validation_028/verification.json) couvre **310 modules et 1864 déclarations auditées, dont 176 nouveaux théorèmes**. Les 289 modules de026 et ses 433 entrées sont conservés ; 21 nouveaux modules sont fraîchement recompilés, avec 35 générateurs, 9 dépendances épinglées et 466 entrées gelées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome. Les 4976 fichiers historiques protégés et les manuscrits0.2/0.3 sont conservés. Rejeu local hors ligne : 73.506s. Sous-agents Sol, effort Max.

Le manuscrit **0.4-local**, PDF WSL de 24 pages, synchronise la nouvelle carte des preuves. Les tentatives CP initiales sans snapshot source sont signalées explicitement ; leurs journaux sont conservés, sans empreinte source reconstituée. Les versions finales sont archivées et fraîchement rejouées. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : fondations PB générales et premières conséquences arithmétiques — 13 octobre 2026

**Les fondations PB sont compilées pour des types finis arbitraires de modes, labels, catégories et couches.** Les vrais suprema/infima EReal, la convexité, l’homogénéité, les mélanges effectifs, la descente entière terminante, les invariants, la dilation, la réplication, la réalisation des populations et le quotient des blocs sont démontrés. L’égalité des énergies de populations et étiquetées inclut +∞ et les catégories absentes. Le raccord aux potentiels centrés exige explicitement des modes/labels non vides, des charges centrées, des marges totales unitaires et horizon≥cardMode. Le minimum est atteint sous modes non vides et faisabilité non vide ; sa finitude n’est pas supposée. Comptes canoniques, somme quadratique et pentes IG sont dérivés avec leurs cas dégénérés.

**PB général complet reste ouvert.** Il faut encore assembler le retour au profil canonique et sa réalisation CP éventuelle pour tous m,T,r. Les 19 premières conséquences arithmétiques compilées établissent l’irrationalité de la valeur de degré six, le degré des corps qu’elle engendre et la séparation du vrai écart normalisé à tout rationnel fixé. Les divisibilités des corps contenant la valeur supposent explicitement son appartenance et la dimension finie ; l’appartenance depuis les cellules d’un couplage optimal, la borne uniforme de hauteur et les conséquences Presburger restent ouvertes.

Le [certificat](experiments/lean_global_20261012/validation_026/verification.json) couvre **289 modules et 1688 déclarations auditées, dont 271 nouveaux théorèmes**. Les 261 modules de025 sont conservés avec sources, journaux et objets certifiés ; les 28 nouveaux modules sont fraîchement recompilés. Aucun avertissement, sorry, admit ou nouvel axiome. Neuf dépendances épinglées, 34 générateurs et 433 entrées gelées ; 399 entrées antérieures et 4976 fichiers historiques protégés sont conservés. Le registre garde 262 affirmations scientifiques et atteint 29 jalons formels. Trois contributeurs internes ont construit/relu des fichiers distincts.

Le manuscrit **0.3-local** et son PDF WSL de 23 pages présentent la carte formelle jusqu’à026 et les obligations encore analytiques. La version0.2 est conservée. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : Taylor sur les segments admissibles et raccord énergétique réel — 13 octobre 2026

**Taylor est compilé pour le vrai fonctionnel probabiliste sur les segments réellement admissibles.** La régularité de tout ordre sur l’ouvert positif, les trois dérivées scalaires et le reste de Lagrange avec facteur 1/6 sont démontrés. Pour A≥0, a>0 et deux extrémités dans [a,1], le vrai reste d’ordre deux satisfait |R|≤5·masse(A)·‖d‖³/(3a³). Les trois normalisations et les bornes coordonnées sont conservées sur tout le segment.

Les essais p*+q⁻²h, h fixe centré par mode, appartiennent finalement aux simplexes avec coordonnées dans [1/64,1] ; leur distance exacte est q⁻²‖h‖. Sous couches non négatives centrales, marges totales exactes q+highIndicator, erreurs de première couche bornées par R≥0 et minorant κq sur chaque cellule centrale, κ>0 fixé, les vrais maximiseurs entrent finalement dans le même intérieur et leur distance à p* est majorée par √K/q². Le seuil est déduit de la localisation globale ; aucune intériorité du maximiseur n’est supposée.

Sous masse 16q+10, intérieur commun et déplacement O(q⁻²), **q³R→0** le long de tout paramètre naturel divergent. Les vrais maximiseurs et les essais ont chacun leur corollaire. Pour les essais, sous couches éventuellement non négatives et centrales, marges exactes, convergence des erreurs vers δ et des cellules normalisées vers C, le gain du vrai fonctionnel multiplié par q³ tend vers **−15·dot(δ,h)/128−8·quadratic(C,h)/9**. Pour h=−135u/2048, u centré par mode, cette limite est **γ·objective(C,δ,u)**, γ=2025/524288. Les limites singulières ou non connexes sont admises ; le minorant strict des cellules centrales appartient uniquement au résultat de localisation des maximiseurs.

La [validation gelée](experiments/lean_global_20261012/validation_025/verification.json) couvre **261 modules et 1417 déclarations auditées, dont 46 nouveaux théorèmes**. Les 250modules du certificat 024 sont conservés avec leurs sources, journaux et empreintes d’artefacts ; les 11 nouveaux modules sont recompilés dans le rejeu de cette extension. Les artefacts compilés des 261 modules sont archivés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-trois générateurs, neuf dépendances épinglées,399 entrées gelées ;383 entrées antérieures et 4976 fichiers historiques conservés. Vingt-huit jalons formels ; 262 affirmations scientifiques inchangées.

**Les douze obligations D6 de calcul différentiel de la liste sont désormais compilées.** L’objectif intégral reste actif : les formats IG généraux, autres nombres de tours/états, exigences pondérées, conversion des anciennes normalisations, conséquences arithmétiques/de rigidité et contre-exemples historiques restent à formaliser dans leurs signatures complètes. Aucune dérivée aux coordonnées probabilistes nulles n’est affirmée ; la courbure globale au bord conserve sa preuve AM–GM. Nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : gradient résiduel et matrice hessienne en coordonnées — 13 octobre 2026

**Le gradient résiduel et la matrice de la vraie hessienne sont compilés dans les 48 coordonnées probabilistes.** La base, son expansion et le raccord du vrai gradient aux marges pondérées sont démontrés pour tout tenseur réel et toute amplitude strictement positive. Sous support central, marges totales q+highIndicator, t≥1 et stationnarité scalaire explicites, le gradient est la somme de scalarQuotient(q,t)/3 et du résidu (1−t)t^(1−3σ)δ/3 ; l’exposant est entier et peut valoir −2. Au point scalaire construit pour q≥6, cette constante vaut λ_q/3. La constante s’annule sur toute direction centrée séparément dans chaque mode.

Les dérivées d’une cellule jusqu’à l’ordre trois s’annulent dès qu’une coordonnée différentiée en est absente. Les formules premières et secondes sont explicites ; deux coordonnées distinctes d’un même mode donnent un coefficient hessien nul sur tout l’ouvert positif. Au point uniforme, la diagonale vaut −32/9 fois la marge totale, les coefficients entre modes valent 16/9 fois la marge des deux sommets, et la diagonale d’un couplage faisable vaut −32/9. Les identités acceptent des poids réels signés.

Les coefficients hessiens normalisés convergent au point de référence construit le long de tout paramètre naturel divergent sous convergence cellulaire normalisée, limites singulières comprises. Sous support central et marges éventuellement exacts et convergence des erreurs de première couche vers δ, le vrai gradient résiduel multiplié par q converge vers **−15δ/128**. Ces hypothèses sont distinctes de celles des seules limites hessiennes.

Le [rejeu intégral](experiments/lean_global_20261012/validation_024/verification.json) valide **250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-deux générateurs, neuf dépendances épinglées et 383 entrées gelées ; les 372 entrées du jalon023 et 4976 fichiers historiques sont conservés. Vingt-sept jalons formels ; toujours 262 affirmations scientifiques.

**Taylor sur les segments réellement admissibles reste ouvert**, ainsi que les conséquences arithmétiques/de rigidité et le rattrapage historique intégral hors D6. Les dérivées sont prises dans l’ouvert positif ; la courbure globale au bord conserve sa preuve AM–GM. Objectif intégral actif, nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : vraies dérivées, hessienne et limite du Laplacien — 13 octobre 2026

**Les vraies dérivées de Fréchet d’ordres un, deux et trois du fonctionnel probabiliste sont compilées sur l’ouvert positif.** Le raccord p=x³ identifie exactement son maximum sur trois simplexes fermés à la vraie norme tensorielle, coordonnées nulles incluses. Les tableaux dérivés sont identifiés aux itérées réelles de fderiv par égalités locales, pas seulement définis par leurs coefficients attendus.

Le monôme d’exposants 1/3 possède la formule hessienne négative en trois différences et les coefficients troisièmes 10/27, −2/27 et 1/27. Pour A≥0, a>0 et a≤p_ri≤1, les normes opératorielles sont majorées par **2·masse(A)/a²** et **10·masse(A)/a³** ; pour la masse 16q+10, les bornes sont explicites en q. Aucun support connexe ni cellule strictement positive n’est requis. Les identités de dérivation elles-mêmes admettent des tenseurs réels signés.

La hessienne normalisée converge en norme opératorielle sous convergence cellulaire de A/q et convergence du point probabiliste vers1/16. Au point uniforme, sa forme bilinéaire vaut **−16/9·bilinear(B,z,w)=−16/9·dot(laplace B z,w)**. Le point scalaire de référence effectivement construit converge vers l’uniforme et reste dans [1/32,1] pour q≥6. Le raccord vaut le long de tout paramètre naturel divergent et de toute limite de couches, singulière comprise, sans positivité des cellules limites.

Le [rejeu intégral](experiments/lean_global_20261012/validation_023/verification.json) valide **244 modules et 1335 déclarations auditées, dont 83 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente et un générateurs, neuf dépendances épinglées, 372 entrées gelées ; les 356 entrées022 et 4976 fichiers historiques sont conservés. Vingt-six jalons formels ; toujours 262 affirmations scientifiques.

**Restent le gradient résiduel en coordonnées, les coefficients matriciels détaillés et le reste de Taylor sur les segments réellement admissibles**, puis les conséquences arithmétiques/de rigidité et le rattrapage historique intégral, notamment les formats généraux hors D6. La courbure au bord reste prouvée par AM–GM ; aucune dérivabilité aux coordonnées nulles n’est affirmée. Objectif intégral actif ; nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : minimax causal D6 atteint et limites opérationnelles — 13 octobre 2026

**Le minimax causal original est identifié et atteint pour tout q naturel, y compris 0 : ε_q=1−M_q⁻³.** Une machine commune est construite à partir d’un vrai minimiseur entier et d’un calendrier spectral optimal. L’encodeur lit le label une fois ; les trois noyaux reçoivent seulement temps externe, état courant et action. Ils tirent une proposition z, émettent z+a modulo 16q+10, puis mettent à jour l’état à partir de z. Toute mémoire persistante reste dans Fin16.

L’identité du transcript complet est compilée sous chaque table déterministe adaptative : l’injectivité de la réponse impose trois propositions égales au label pour le transcript idéal, dont la probabilité est exactement le produit des poids d’incidence. La réduction des testeurs déjà compilée donne la majoration du vrai supremum comportemental. Elle rejoint la minoration du jalon021 ; un choix de machine optimale, indépendant des préparations et testeurs, atteint l’infimum.

Le supremum sur toutes les préparations mélangées et son minimax sont égaux aux versions ponctuelles originales. Une même machine optimale garantit la borne pour toutes les politiques comportementales, tous les espaces de graine privés indépendants finis ou probabilisés à fibres de tables mesurables, et tous les mélanges de préparations. Aucune graine partagée avec le simulateur n’est introduite.

Le succès s_q est défini par 1−ε_q, puis prouvé égal à M_q⁻³. Il est strictement positif et q³s_q→1 sur tous les q. Les déficits relatif q⁴(1−s_q/λ_q⁻³) et absolu q⁷(λ_q⁻³−s_q) tendent vers 3γ·pencilEnergy(θ) sur toute la classe q≡7 mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun et toutes les suites divergentes finalement dans la classe sont couverts. λ_q⁻³ reste une référence tensorielle ; aucun modèle causal relaxé distinct n’est affirmé.

Le [rejeu intégral](experiments/lean_global_20261012/validation_022/verification.json) valide **233 modules et 1252 déclarations auditées, dont 38 nouveaux théorèmes**, en deux lots bornés (382.808 s et 545.030 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 341 entrées du jalon021 et les 4976 fichiers historiques protégés sont conservés. Vingt-cinq jalons formels ; toujours 262 affirmations scientifiques.

**L’objectif intégral reste actif.** Le raccord causal D6 est clos ; restent dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et formalisation exhaustive des affirmations historiques, notamment formats IG généraux, autres nombres de tours/états, exigences pondérées et anciennes conjectures réfutées. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite de degré six restent compilés. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : optimalité spectrale des calendriers et minoration causale — 13 octobre 2026

**La valeur spectrale des calendriers est compilée, supports singuliers inclus.** Pour tout ensemble fini non vide de labels et trois fonctions de blocs dans Fin16, A compte exactement leurs intersections avec multiplicité. Une même famille de vraies lois normalisées, supportées sur chaque bloc occupé, garantit à chaque label un produit de poids au moins ν(A)⁻³. Toute autre famille normalisée a au moins un label dont le produit est au plus ν(A)⁻³. La norme est le vrai maximum sur trois profils indépendants non négatifs de somme des cubes1, coordonnées nulles comprises.

La borne nécessaire utilise une identité AM–GM cubique et la normalisation des lignes, sans hypothèse de support. Pour l’atteinte, une variation additive et sa normalisation cubique donnent une condition nécessaire valable au bord. La positivité et les équations de stationnarité de chaque vrai maximiseur d’un tenseur strictement positif sont démontrées. Les poids d’incidence proposés sont complétés en lois sans diminuer les poids utiles. La régularisation positive rationnelle, la compacité des lignes et la continuité de la vraie norme traitent ensuite cellules nulles, supports disjoints, blocs vides et arêtes parallèles. Aucun label ni état supplémentaire n’est introduit.

Tout tenseur entier D6 est ainsi réalisé spectralement, pour tout q naturel, y compris0. Depuis les vrais transcripts aux actions nulles, Lean prouve également **1−M_q⁻³≤d6WorstCaseError(q,M)** pour toute machine, puis **1−M_q⁻³≤ε_q** pour le minimax original. Ce sont des minorations opérationnelles ; l’égalité n’est pas encore conclue.

Le [rejeu intégral](experiments/lean_global_20261012/validation_021/verification.json) valide **225 modules et1214déclarations auditées, dont57nouveaux théorèmes**, en deux lots bornés (384.542 s et 521.319 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les322entrées du jalon020 et les4976fichiers historiques protégés sont conservés. Vingt-quatre jalons formels ; toujours262affirmations scientifiques.

**Restent le transport contrôlé des actions et l’inégalité opérationnelle opposée**, nécessaires à ε_q=1−M_q⁻³ et à l’interprétation causale des limites inverses cubiques. Dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques restent également ouverts. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : forme normale causale et réalisation des calendriers — 13 octobre 2026

**La forme normale causale aux actions constantes est compilée.** Lean relie d’abord la probabilité du transcript original à la somme exacte des chemins d’états cachés. Pour toute machine sur des alphabets finis et un type d’état fini non vide, un encodeur déterministe et des redirections après émission donnent une même machine calendaire qui améliore simultanément les succès de tous les labels. Le succès calendaire est le produit exact de trois poids d’incidence.

L’élagage déplace les émissions hors bloc vers un représentant du bloc occupé, sans division. Il conserve la normalisation, augmente tous les poids utiles et couvre les blocs de masse initiale nulle. Les blocs vides gardent une ligne arbitraire normalisée. Aucune mémoire ni lecture du label n’est ajoutée aux transitions.

Pour tout q naturel, y compris 0, toute machine D6 admet un calendrier supporté dont les erreurs aux actions nulles sont label par label inférieures ou égales aux siennes. Tous les succès calendaires sont au moins 1−son erreur maximale originale. Le calendrier donne un vrai tenseur naturel de masse16q+10 ; réciproquement tout tenseur de ce domaine est réalisé par une bijection entre labels et cellules avec leurs multiplicités.

Le [rejeu intégral](experiments/lean_global_20261012/validation_020/verification.json) valide **213 modules et 1157 déclarations auditées, dont 32 nouveaux théorèmes**, en deux lots bornés (375.425 s et 485.603 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 307 entrées du jalon019 et les 4976 fichiers historiques protégés sont conservés. Vingt-trois jalons formels ; toujours 262 affirmations scientifiques.

**La formule spectrale et le transport contrôlé restent ouverts.** La domination prouvée ici concerne les actions constantes, en particulier nulles ; elle n’affirme pas encore une domination pour toutes les politiques. Restent atteinte spectrale sur supports singuliers, transport causal des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : graines indépendantes et testeur déterministe maximal — 13 octobre 2026

**La réduction exacte des testeurs est compilée.** Pour toute politique comportementale à trois tours, Lean construit une loi sur les tables déterministes, dépendant seulement de cette politique. Pour toute machine et tout label, le transcript complet est exactement le mélange de ses transcripts déterministes selon cette même loi. Les tables incluent tous les historiques, même ceux de probabilité nulle.

Une exécution explicite conserve la graine privée finie dans la mémoire du testeur, avec indépendance vis-à-vis de l’initialisation et des tirages de la machine. Tout espace probabilisé de graine, même infini, est également couvert pour un programme vers les tables dont toutes les fibres sont mesurables : la loi projetée et l’identité intégrale des probabilités de transcript sont démontrées. La machine reçoit toujours seulement temps, état et action.

Pour tout q naturel, y compris 0, et toute machine D6 à seize états, **sup comportemental = maximum déterministe = sup des programmes à graine indépendante**, pour tout espace probabilisé fixé. Un label et une table déterministe atteignent la valeur ; une graine constante les réalise. Il s’agit d’une égalité des erreurs maximales, sans construction revendiquée d’une politique comportementale équivalente à chaque mélange fixé.

Le [rejeu intégral](experiments/lean_global_20261012/validation_019/verification.json) valide **204 modules et 1125 déclarations auditées, dont 34 nouveaux théorèmes**, en deux lots bornés (375.578 s et 459.418 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 292 entrées du jalon018 et les 4976 fichiers historiques protégés sont conservés. Vingt-deux jalons formels ; toujours 262 affirmations scientifiques.

**La réduction spectrale opérationnelle reste ouverte.** Restent forme normale causale, optimalité spectrale avec composantes et zéros, transport des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. Courbure au bord, majorant universel q⁻³, PB global D6 et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : limites inverses cubiques et contrat causal — 13 octobre 2026

**Les conséquences tensorielles inverses cubiques et les fondations du contrat causal sont compilées.** Les vrais minima M_q et λ_q sont strictement positifs pour tout q naturel, y compris0, et M_q/q→1 sur tous les q. Avec C=γ·pencilEnergy(θ), γ=2025/524288, Lean prouve **q⁴(1−M_q⁻³/λ_q⁻³)→3C** et **q⁷(λ_q⁻³−M_q⁻³)→3C** sur toute la classe q≡7mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun contrôle les deux expressions ; toute suite naturelle divergente finalement dans la classe est couverte. Les factorisations et non-annulations sont démontrées.

Le modèle causal définit de vraies lois finies normalisées du transcript complet : trois tours, action avant observation, encodeur lisant le label une seule fois, noyaux recevant seulement temps externe, état et action, seize états comptant toute mémoire persistante, tirages privés frais et politiques comportementales adaptatives indépendantes. Le minimax est défini par infimum sur une machine commune puis supremum sur labels et politiques. Ses bornes0≤ε≤1, l’identité TV=1−probabilité du transcript idéal sous politique déterministe et la borne pour tout mélange de préparations sont prouvées.

Le [rejeu intégral](experiments/lean_global_20261012/validation_018/verification.json) valide **195 modules et1091déclarations auditées, dont35nouveaux théorèmes**, en deux lots bornés (387.392 s et 436.563 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les278entrées du jalon017 et les4976fichiers historiques protégés sont conservés. Vingt et un jalons formels ; toujours262affirmations scientifiques.

**Le raccord opérationnel reste ouvert.** Les deux limites précédentes sont des expressions tensorielles ; aucune égalité du succès causal avec M_q⁻³ n’est supposée ou conclue. Restent réduction des testeurs à graine indépendante persistante aux politiques comportementales, forme normale causale, formule spectrale et transport des actions, dérivées/hessienne explicites et autres conséquences arithmétiques/de rigidité, ainsi que le rattrapage exhaustif des affirmations historiques. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : vraie limite des minima et degré six — 13 octobre 2026

**La vraie limite des minima tensoriels sur toute la classe q≡7mod45 est compilée.** Pour θ dans l’intervalle isolant et thetaPoly(θ)=0, Lean prouve **q³(M_q−λ_q)→(2025/524288)·pencilEnergy(θ)**, et le polynôme minimal de cette limite sur ℚ a exactement le degré six. Pour tout ε>0, un seuil commun couvre tous les q naturels de cette classe ; toute suite naturelle divergente finalement dans la classe a la même limite. L’énoncé final ne suppose ni choix de minimiseurs, ni profil, ni couplage, ni positivité des cellules, ni cluster ou limite de Taylor.

La majoration utilise des paramètres rationnels dans l’intervalle isolant et une régularisation rationnelle positive dont la borne énergétique approche celle du candidat. Un entier D=45m>0 efface tous les dénominateurs. La graine canonique d’indice k%m, augmentée de (k/m) incréments naturels, donne un vrai tenseur entier au paramètre97+45k avec masse16q+10, support central, marges totales q/q+1 et profil exactement charge. Un numérateur dépendant d’un résidu fini divisé par q tend vers zéro : les cellules convergent sur toute la suite. La majoration positive et la minoration globale PB ferment ensuite la limite effective.

Le [rejeu intégral](experiments/lean_global_20261012/validation_017/verification.json) valide **188 modules et 1056 déclarations auditées, dont 42 nouveaux théorèmes**, en deux lots bornés (393.406 s et 419.243 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les265entrées du jalon016 et les4976fichiers historiques protégés sont conservés. Vingt jalons formels ; toujours262affirmations scientifiques.

**L’objectif intégral reste actif.** PB global et la limite des vrais minima D6 sont clos ; restent la correspondance explicite des dérivées/hessienne dans les coordonnées cubiques, le raccord opérationnel causal, les conséquences arithmétiques et de rigidité, et le rattrapage exhaustif des affirmations historiques. La preuve de limite suit une voie polynomiale exacte, sans revendiquer la formalisation de dérivées non encore énoncées. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : limite effective des normes à couplage central positif — 13 octobre 2026

**La majoration et l’égalité de limite pour les vrais tenseurs à limite centrale positive sont compilées.** Pour toute suite naturelle q_n→∞ et toute suite de couches réelles ou entières finalement non négatives, centrales et de marges totales q_n+highIndicator, si leurs cellules divisées par q_n convergent vers C et leurs erreurs de première couche vers δ, et si chaque cellule centrale fusionnée de C est strictement positive, alors **q_n³(ν(A_n)−λ_qn)→γ·energy(C,δ)**, avec γ=2025/524288. La faisabilité de C, la minoration commune des cellules, la borne des profils, la compacité des amplitudes des vrais maximiseurs, leur centrage limite et la finitude de l’énergie sont démontrées. L’identité exacte des amplitudes et des trois contraintes de cubes contrôle le reste cubique ; aucune limite de Taylor, intériorité initiale, inversion ou symétrie des maximiseurs n’est supposée. Une extraction appliquée à chaque sous-suite qui violerait la borne ferme la majoration de toute la suite. La borne inférieure reste valable sur les faces singulières ; l’égalité de limite de ce jalon requiert explicitement la positivité centrale de C.

Le [rejeu intégral](experiments/lean_global_20261012/validation_016/verification.json) valide **180 modules et 1014 déclarations auditées, dont 31 nouveaux théorèmes**, en deux lots bornés (393.871 s et 394.245 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 250 entrées du jalon 015 et les 4976 fichiers historiques protégés sont conservés. Dix-neuf jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** La minoration asymptotique globale des vrais minima est compilée, mais leur majoration vers la constante précise requiert encore l’approximation positive rationnelle du candidat et une récupération entière au profil exact. L’identité explicite de dérivées/hessienne dans les coordonnées cubiques reste distincte de la voie polynomiale exacte utilisée ici. Limite complète des minima, raccord causal, conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : extraction des minimiseurs et minoration asymptotique globale — 13 octobre 2026

**L’extraction depuis les vrais minimiseurs et la minoration asymptotique globale sont compilées.** Pour toute suite naturelle q_n→∞, des minimiseurs effectifs sont choisis et alignés sur les labels canoniques. Une sous-suite conserve exactement un profil δ de la famille finie ; les deux couches divisées par q_n et le vrai écart q_n³(M_qn−λ_qn) convergent simultanément. La faisabilité du couplage limite C est déduite des cellules et des marges, cellules limites nulles incluses. Toutes les conditions CP du profil entier sont démontrées, puis reliées à un plan réalisant δ. Les vrais tests donnent energy(C,δ)≤L/γ, et PB impose γE_*≤L pour q_n≡7mod45 finalement, avec γ=2025/524288 et E_*=pencilEnergy(θ), θ la racine isolée du certificat. En appliquant cette extraction à toute sous-suite qui violerait la borne, Lean prouve : **pour tout ε>0, il existe Q tel que pour tout q≥Q avec q≡7mod45, q³(M_q−λ_q)>γE_*−ε**. Ce dernier énoncé ne suppose ni profil, ni centralité, ni couplage faisable, ni convergence de minimiseurs.

Le [rejeu intégral](experiments/lean_global_20261012/validation_015/verification.json) valide **171 modules et 983 déclarations auditées, dont 24 nouveaux théorèmes**, en deux lots bornés (399.049 s et 373.206 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 236 entrées du jalon 014 et les 4976 fichiers historiques protégés sont conservés. Dix-huit jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Restent la majoration asymptotique à limite centrale positive, le contrôle supérieur des amplitudes des maximiseurs et la correspondance hessienne, la récupération entière au profil exact et la limite complète. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Courbure globale au bord et majorant C0/q³ restent validés. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : vrais tests asymptotiques et minoration des clusters — 12 octobre 2026

**Les vrais tests tensoriels et leur limite variationnelle sont compilés.** Une expansion exacte en amplitudes donne les termes linéaire, quadratique et le reste cubique. Le centrage pondéré et trois normalisations indépendantes construisent des tests finalement admissibles. La correction de chaque normalisateur provient de N³U=1, sans dérivée supposée. Pour toute suite centrale équilibrée dont les cellules fusionnées divisées par q et les profils de première couche convergent vers un couplage explicitement faisable C et un profil δ, et tout potentiel centré p, les valeurs des tests multipliées par q³ convergent vers γ·objective(C,δ,p), γ=2025/524288. Les tests sont effectivement dominés par la vraie norme. Tout cluster fini L de q³(ν(A_q)−λ_q) impose energy(C,δ)≤L/γ dans EReal, y compris lorsque C est singulier ou comporte des cellules nulles. Le résultat vaut le long de toute suite naturelle divergente, sous-suites comprises.

Le [rejeu intégral](experiments/lean_global_20261012/validation_014/verification.json) valide **162 modules et 959 déclarations auditées, dont 48 nouveaux théorèmes**, en deux lots bornés (394.441 s et 345.199 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les221entrées du jalon013 et les4976fichiers historiques protégés sont conservés. Dix-sept jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** La faisabilité du couplage limite est encore une hypothèse explicite du théorème de cluster ; les suites ne sont pas encore extraites des vrais minimiseurs. Restent extraction compacte, faisabilité des couplages et profils limites, majoration asymptotique à limite positive, correspondance hessienne, récupération entière et limite complète sur q≡7mod45. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : équilibre individuel et famille finie des profils — 12 octobre 2026

**La stabilité structurelle uniforme des tenseurs proches est compilée.** Pour tout K≥0, au-delà d’un seuil commun, tous les tenseurs entiers de masse 16q+10 avec ν(A)−λ_q≤K/q³ ont exactement les degrés q et q+1 dans leurs groupes dérivés six/dix. Des permutations indépendantes construites les alignent sur les labels canoniques, en conservant masse, norme et marges. Le support canonique central et les deux couches effectives sont déduits, sans équilibre ou positivité des cellules supposés.

Le test polynomial à un mode donne un gain ≥sV/2. Ses résidus vérifient ρ_i²≤131072K/q² ; tout degré entier incorrect impose |ρ_i|≥1/8 pour q≥48. Après équilibre, l’identité stationnaire donne δ_i²≤33554432K pour chaque coordonnée du profil de première couche. Les tables 45δ sont entières pour tout q ; leurs bornes définissent une même famille finie indépendante de q. Tous les vrais minimiseurs entiers sont couverts. Aucune congruence n’est nécessaire pour cette étape de stabilité.

Le [rejeu intégral](experiments/lean_global_20261012/validation_013/verification.json) valide **153 modules et 911 déclarations auditées, dont 59 nouveaux théorèmes**, en deux lots bornés (388.658 s et 315.771 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 205 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Seize jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Restent Taylor, hessienne, contrôle des couplages limites singuliers, extraction compacte, faisabilité des profils limites et récupération pour la limite tensorielle complète. La stabilité ne fournit pas une minoration de toutes les cellules des tenseurs proches ; cette hypothèse reste explicite dans la localisation des maximiseurs. Raccord causal, conséquences et rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : séparation des niveaux et centralité dérivée — 12 octobre 2026

**La séparation des niveaux et la centralité globale dans les groupes dérivés sont compilées.** Pour tout K≥0, au-delà d’un seuil commun à tous les q et tenseurs entiers de masse 16q+10 avec ν(A)−λ_q≤K/q³, les opérateurs de lissage construits ne mélangent aucun niveau bas et haut. Les labels du tenseur initial sont répartis en six bas et dix hauts par mode, avec sommes exactes de degrés 6q et 10(q+1). Toute cellule des couches zéro ou trois est nulle. Le résultat couvre simultanément tous les vrais minimiseurs entiers.

La normalisation de trois profils indépendants, y compris un mode nul, est compilée. Pour q≥40, l’écart scalaire bas/haut vaut au moins 45/(1024q). La finitude des matrices fournit un seuil uniforme excluant les mélanges ; leurs actions transposées sur les marges sont prouvées. Une cellule extérieure de masse au moins un force une perte de norme ≥(45/1024)²/(4q²), incompatible avec K/q³ à grand q. Les groupes, leur comptage, leurs moments de degrés et la centralité sont des conclusions du constructeur, sans équilibre individuel ou support central supposés.

Le [rejeu intégral](experiments/lean_global_20261012/validation_012/verification.json) valide **142 modules et 852 déclarations auditées, dont 62 nouveaux théorèmes**, en deux lots bornés (402.716 s et 280.615 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 186 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Quinze jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Il faut encore aligner les groupes dérivés sur les labels canoniques, prouver l’équilibre individuel des degrés et borner les profils de première couche, puis achever Taylor, extraction et récupération. La centralité démontrée porte sur les groupes construits ; l’équilibre central complet n’est pas revendiqué. Raccord causal, conséquences et rattrapage historique restent ouverts. Manuscrit et PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : lissage fini, adjoints et défaut cubique — 12 octobre 2026

**Le lissage fini effectif est compilé.** Toute trajectoire d’équilibrage de marges naturelles initialement dans [q−N,q+N] comporte au plus24N²pas, avec écarts entre2et2N. Les mots, leurs opérateurs tensoriels et leurs matrices appartiennent à des familles finies indépendantes de q. Pour tout K≥0, une même famille équilibre tous les tenseurs entiers de masse16q+10 avec ν(A)−λ_q≤K/q³, pour tous les q≥6. Le tenseur lissé conserve masse, non-négativité et marges entières ; sa norme diminue et ses six marges q et dix marges q+1 par mode sont déduites.

L’adjoint exact, dans l’ordre de composition correct, est compilé. Ses matrices sont bistochastiques ; tous leurs coefficients positifs ont une minoration positive commune. Les sommes des cubes des trois modes diminuent sur tout profil non négatif, coordonnées nulles incluses. Lean prouve les identités polynomiales de variance et de défaut cubique pondéré, et le défaut quantitatif d’une ligne mélangeant deux coordonnées séparées. Le test scalaire du tenseur équilibré est ramené au tenseur original, avec le véritable λ_q dans l’inégalité.

Le [rejeu intégral](experiments/lean_global_20261012/validation_011/verification.json) valide **128 modules et790déclarations auditées, dont64nouveaux théorèmes et une instance de finitude**, en deux lots bornés (494.952s et 273.661s). Aucun avertissement, sorry, admit ou nouvel axiome. Les169entrées du jalon précédent et les4976fichiers historiques protégés sont inchangés. Quatorze jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Il faut encore exclure les mélanges entre niveaux pour q assez grand, puis prouver centralité et équilibre individuel de tous les tenseurs proches, borner les profils de première couche et achever Taylor, extraction et récupération. Raccord causal, conséquences et rattrapage historique restent ouverts. Courbure au bord et majorant C0/q³ demeurent validés. Manuscrit/PDF inchangés ; priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : localisation des maximiseurs et offsets des marges — 12 octobre 2026

**La localisation des maximiseurs et la première étape globale de stabilité sont compilées.** Pour un tenseur central équilibré à cellules ≥κq et profil borné par R, tout maximiseur est à distance O(q⁻²) du test scalaire en coordonnées cubiques, sans intériorité supposée. Une limite centrale strictement positive fournit la minoration uniforme et place finalement tous les maximiseurs dans le même domaine 1/64<p_ti≤1. Lean prouve aussi 0≤λ_q−q−5/8≤2/q pour q≥6 et q(λ_q−q−5/8)→2025/16384.

Pour tout tenseur réel non négatif de masse n>0, chaque mode satisfait Σ_i(d_i−n/16)²≤32n(ν(A)−n/16), marges nulles comprises. Donc, pour tout K≥0, tout entier q≥6 et tout A entier avec ν(A)−λ_q≤K/q³, Σ_i(d_i−q)²≤832(2+K)+25/4. Les tables des offsets de marges totales appartiennent à une famille finie commune, sans support central ou équilibre individuel supposés. Cette famille concerne les marges totales ; les profils de première couche restent à contrôler.

Le [rejeu intégral](experiments/lean_global_20261012/validation_010/verification.json) valide **116 modules, 725 déclarations auditées dont 39 nouveaux théorèmes**, en deux lots bornés (504.803s et 205.169s). Chaque module est recompilé ; sources, objets et journaux sont contrôlés avant reprise et après chaque lot. Aucun avertissement, sorry ou nouvel axiome. Les155entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Treize jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaines obligations : matrices de lissage finies, exclusion du mélange entre niveaux, centralité et équilibre de tous les tenseurs proches, bornitude des profils de première couche, Taylor, extraction et récupération pour la limite complète. Raccord causal, conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : courbure globale au bord et majorant de norme en q⁻³ — 12 octobre 2026

**La courbure globale et le majorant effectif sont compilés.** Pour tout entier q≥7200, sans restriction de congruence, Lean prouve 0≤M_q−λ_q≤C0/q³ pour les véritables minima tensoriels, avec C0=64·1800·16²·48²·47·2880²=26488523603312640000. La courbure porte sur trois vecteurs ℓ3 indépendants et tout leur domaine fermé, coordonnées nulles comprises. Le graphe central, sa coercivité, la tangente exacte et le résidu d’ordre1/q sont démontrés ; les hypothèses de masse, marges, support, positivité q/7200 et erreurs<2880 sont déduites du constructeur entier universel. La constante du manuscrit est conservée.

Le [rejeu intégral](experiments/lean_global_20261012/validation_009/verification.json) valide **107 modules, 686 déclarations auditées dont 57 nouveaux théorèmes**, en deux lots bornés (437.888s et 147.432s). Chaque module est recompilé ; sources, objets et journaux du premier lot sont contrôlés avant reprise. Aucun avertissement, sorry ou nouvel axiome. Les138entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Douze jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaines obligations : stabilité des maximiseurs, estimations de Taylor, extraction et récupération, puis limite complète. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : construction entière uniforme après arrondi — 12 octobre 2026

**Pour tout q≥7200, un véritable tenseur entier de masse16q+10 est construit avec marges totales q/q+1 et support central.** Ses cellules de couche sont naturelles, non négatives et au moins q/7200 sur chaque cellule permise. L’erreur de chacune des4096cellules fusionnées au tenseur relaxé de référence et l’erreur de chacun des48degrés de première couche sont strictement inférieures à2880. Le constructeur couvre tous les q≥7200, sans restriction de congruence ni recherche bornée de résidus, avec restes et déficits nuls inclus.

Le [rejeu intégral](experiments/lean_global_20261012/validation_008/verification.json) valide **95modules,629déclarations auditées dont46nouveaux théorèmes**, en deux lots bornés (444.655s et 110.863s). Les entrées et les objets compilés du premier lot sont contrôlés avant la reprise ; chaque module est effectivement recompilé. Aucun avertissement, sorry ou nouvel axiome. Les125entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Le registre contient onze jalons formels et toujours262affirmations scientifiques.

**Le majorant de norme en q⁻³ n’est pas encore compilé.** Prochaine étape : courbure globale jusqu’au bord, puis gradient résiduel et majorant, avant stabilité, Taylor, extraction et récupération. Le point2 complet, le raccord causal, les conséquences et le rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : équivalence CP pour tous les profils D6 — 12 octobre 2026

**Pour tout q naturel tel que q≡7mod45 et tout profil réel δ, les conditions CP explicites sont équivalentes à l’existence d’un véritable plan entier central réalisant δ.** La suffisance ne suppose ni grand q, ni profil canonique, ni degrés strictement positifs, ni symétrie. Les affectations finies et les calendriers à trois modes sont construits avec comptes nuls inclus. Les plans sont raccordés au vrai domaine tensoriel entier et au minimum M_q. Ce résultat porte sur la famille D6, sans assertion CP générale à tout format ou horizon.

Le [rejeu intégral](experiments/lean_global_20261012/validation_007/verification.json) passe en 542.097s : **87 modules, 583 déclarations auditées dont 22 nouveaux théorèmes**, sans avertissement, sorry ni nouvel axiome. Les 113 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Le registre contient dix jalons formels et toujours 262 affirmations scientifiques.

**Le point2 complet et le rattrapage intégral restent ouverts.** Prochaine étape : réparation entière des marges après arrondi pour tous les q≥7200, puis majorant uniforme en q⁻³, courbure, stabilité, Taylor, extraction et récupération. Le raccord causal et les conséquences restent à formaliser. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : identité exacte de la relaxation scalaire — 12 octobre 2026

**Pour tout q≥6, le véritable minimum relaxé λ_q est égal au maximum scalaire et à la norme du tenseur central de référence.** La minoration utilise un vrai test ℓ3 à deux niveaux sur toutes les couches0à3 ; le minimiseur équilibré est construit, sans symétrie ou support central supposés. La majoration découle d’un certificat AM–GM pondéré contre tous les vecteurs indépendants admissibles, y compris au bord. Les marges pondérées stationnaires sont calculées exactement. Lean prouve aussi q+5/8≤λ_q≤q+1 pour q≥6 et λ_q/q→1.

Le [rejeu intégral](experiments/lean_global_20261012/validation_006/verification.json) passe en 513.589s : **81modules,561déclarations auditées dont37nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les102entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Le registre contient neuf jalons formels et toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaine obligation : construire un majorant entier uniforme d’ordre q⁻³, puis prouver courbure, stabilité, Taylor, extraction et récupération pour conclure la limite complète. CP général, raccord causal et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

## Lean : relaxation tensorielle à marges équilibrées — 12 octobre 2026

Les permutations indépendantes des étiquettes préservent la véritable norme multilinéaire ; leurs mélanges convexes la contractent. Chaque transfert entier d’une unité de marge est réalisé par un tenseur réel non négatif conservant la masse et les marges entières. La décroissance stricte des carrés naturels donne une chaîne terminante sans borne de recherche. Les niveaux q/q+1 et les comptes six bas/dix hauts sont déduits des degrés, sans alignement de catégories supposé. **Le vrai minimum relaxé λ_q est atteint par un tel tenseur équilibré pour tout q naturel.**

Le [rejeu intégral](experiments/lean_global_20261012/validation_005/verification.json) passe en 509.465s : **75modules,524déclarations auditées dont24nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les93entrées du jalon précédent et les4976fichiers historiques protégés restent inchangés. Le registre contient huit jalons formels et toujours262affirmations scientifiques.

**L’identification de λ_q au maximum scalaire reste ouverte** : il faut encore prouver la minoration par les couches et la norme exacte du tenseur de référence. CP général, majorant entier en q⁻³, courbure, stabilité, Taylor, récupération, limite complète, raccord causal et rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

## Lean : véritables minima tensoriels et maximiseur scalaire — 12 octobre 2026

La norme multilinéaire ℓ3 porte désormais sur trois vecteurs indépendants ; son maximum est atteint et continu en les4096coefficients. Les véritables domaines entiers de masse16q+10 et leur relaxation conservant les marges entières ont des minima atteints, avec λ_q≤M_q. Les plans CP sont reliés à ces tenseurs. Le maximiseur scalaire est construit, unique et global pour q≥6 ; Lean prouve q(t_q−1)→45/128 sans supposer sa stationnarité. Le tenseur central de référence est admissible et donne λ_q≤q+1.

Le [rejeu intégral](experiments/lean_global_20261012/validation_004/verification.json) passe en 507.843s : **71modules,500déclarations auditées dont84nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les78entrées du jalon PB et les4976 fichiers historiques protégés restent inchangés. Le registre contient sept jalons formels et toujours262affirmations scientifiques.

**La formule identifiant le vrai minimum relaxé au maximum scalaire reste à démontrer.** CP général, majorant entier en q⁻³, courbure, stabilité, Taylor, récupération, limite complète, raccord causal et rattrapage historique restent ouverts. Prochaine étape : contraction lors de l’équilibrage des marges et réduction de la relaxation aux deux couches. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

## Lean : PB D6 global et minimum atteint — 12 octobre 2026

PB D6 compare désormais tous les profils satisfaisant les conditions CP de degrés explicites, contre tous les couplages admissibles, y compris singuliers et d’énergie infinie. Les conditions sont aussi déduites des véritables plans entiers `RealizesProfile`, sans centrage ajouté comme hypothèse. Le profil canonique atteint le minimum global sur les profils réalisés pour tout **q≥97, q≡7 mod45**. Les transferts et clones sont construits ; aucune accessibilité `ProfileMoves` ni recherche bornée de profils n’est supposée.

Le [rejeu intégral](experiments/lean_global_20261012/validation_003/verification.json) passe en 431.725 s : **61 modules, 416 déclarations auditées dont 68 nouveaux théorèmes**, sans avertissement, sorry ou nouvel axiome. Les 62 entrées du jalon précédent et les 4 976 fichiers historiques protégés sont conservés. Manuscrit et PDF restent inchangés ; priorité historique non établie.

**CP général, la limite tensorielle complète et le rattrapage intégral restent ouverts.** Prochaine étape : définir les véritables domaines tensoriels, leurs maxima et minima, puis démontrer les estimations analytiques du raccord. La construction CP générale, la réduction causale et les conséquences restent dans le périmètre. Voir [le plan](formal/degree_six/FORMALIZATION_PLAN.md). Objectif actif ; tout local, sans commit ni publication.

## Lean : équilibrages terminants et clones entiers — 12 octobre 2026

Le dual centré est relié au dual non restreint pour les charges centrées et marges normalisées. Les transferts entre modes terminent sans borne de recherche et conservent rationalité, non-négativité, effectifs et contraintes linéaires. Un facteur entier positif efface tous les dénominateurs ; des partitions finies réalisent les populations. Sur ces clones, les degrés de chaque bloc sont équilibrés par une chaîne terminante conservant bornes, sommes de degrés et certificat énergétique. La construction composée et les lemmes de comptes à deux niveaux sont compilés.

Le [rejeu intégral](experiments/lean_global_20261012/validation_002/verification.json) passe en 388.496s : 49 modules et 348 déclarations auditées, dont 87 nouvelles (83 théorèmes et quatre constructeurs), sans avertissement, sorry ou nouvel axiome. Les sources des jalons précédents, le manuscrit et le PDF sont conservés. **PB global et la limite tensorielle restent ouverts dans Lean** : il faut spécialiser les comptes à D6, identifier le quotient canonique et raccorder tous les profils CP, puis prouver les estimations asymptotiques. Objectif intégral actif ; tout local, sans commit ni publication. Voir [le plan](formal/degree_six/FORMALIZATION_PLAN.md).

## Rattrapage Lean : agrégation, levage et réplication — 12 octobre 2026

La nouvelle consigne est enregistrée dans AGENTS.md : achever le rattrapage formel avant de reprendre les recherches, puis formaliser en Lean avant chaque commit de recherche. Le [plan complet](formal/degree_six/FORMALIZATION_PLAN.md) conserve PB global, la limite tensorielle et les autres obligations historiques ; aucun jalon partiel ne clôt cet objectif.

Le levage uniforme et l’agrégation sont maintenant compilés pour des partitions finies quelconques, avec catégories absentes, support et marges de chaque couche. Une identité de variance donne l’égalité des énergies EReal et l’équivalence constructive des certificats. La réplication est réversible aux seuils R/sR pour tout entier s>0. Le raccord au certificat canonique D6 est compilé.

Le [rejeu intégral](experiments/lean_global_20261012/validation_001/verification.json) passe en 356.303s :36modules,261déclarations auditées dont47nouvelles, sans avertissement,sorry ni nouvel axiome. Les sources Lean préexistantes, le manuscrit et le PDF sont conservés. **PB global et la limite q³(Mq−λq)→C restent ouverts dans Lean.** Prochaines obligations : dual physique général non restreint, symétrie des modes et équilibrage rationnel terminant, puis fermeture PB et estimations asymptotiques. Tout reste local ; objectif actif, aucun nouveau résultat de recherche ni commit. Détails : [session](experiments/lean_global_20261012/session.md).

## Profils D6 : CP canonique et composants PB/asymptotiques — 12 octobre 2026

Le [compagnon Lean 0.3](formal/degree_six/README.md) relie le certificat de degré six à une réalisation entière du même profil pour **tout q≥97, q≡7mod45**, par graine et incrément exacts. Les comparaisons par mélanges/permutations, la convexité des populations, leur dilation, la borne F≥‖δ‖²/3, la régularisation des faces singulières, la normalisation Γ et le raccord scalaire sont compilés. Le raccord de Taylor et l’union des soixante résidus ont des théorèmes aux hypothèses explicites.

Le [rejeu complet](experiments/lean_profiles_20261012/validation_001/verification.json) passe en328,351s :29modules,214déclarations auditées dont84nouvelles, sans avertissement,sorry ni axiome ajouté.

**Jalon partiel : PB global, CP pour tout profil et la limite des normes spectrales ne sont pas encore formalisés.** Il reste à prouver l’agrégation, la réplication et le retour des clones à seize étiquettes, puis les estimations et extractions analytiques. Les nouvelles preuves n’assument pas ces conclusions sous forme d’axiomes. Voir [portée et suite précise](experiments/lean_profiles_20261012/session.md). Manuscrit et PDF inchangés; tout reste local, priorité historique non établie.

## Couplage D6 : faisabilité et optimalité formalisées — 12 octobre 2026

Le [compagnon Lean](formal/degree_six/README.md) prouve maintenant la positivité des quatorze masses, les 96 marges étiquetées, le centrage du potentiel, la stationnarité et le minimum atteint de l’énergie, de degré six, **à profil D6 fixé**. La comparaison quantifie sur tous les couplages admissibles, sans symétrie ni inversibilité supposée, avec valeurs étendues pour les faces singulières. Hypothèses et frontière sont explicites. Le [rejeu intégral](experiments/lean_coupling_20261012/validation_001/verification.json) passe en 269,699 s : 17 modules recompilés, 130 déclarations auditées, sans avertissement, `sorry` ni axiome ajouté. PB entre profils, CP, IG et raccord asymptotique restent à formaliser. Sources Lean algébriques, manuscrit et PDF historiques préservés. Tout reste local; priorité historique non établie.

## Certificat algébrique D6 formalisé dans Lean — 12 octobre 2026

Le [projet Lean local](formal/degree_six/README.md) vérifie désormais l’existence et l’unicité de la racine réelle isolée, l’irréductibilité sur ℚ des polynômes de θ et de E, le raccord exact à E=bᵀP(θ)⁻¹b et les degrés six de θ, E et C=2025E/524288. Les hypothèses et la frontière de la formalisation sont explicites. Lean 4.34.1 et Mathlib sont figés; le [rejeu intégral](experiments/lean_degree_six_20261012/validation_001/verification.json) passe en 130,837 s, neuf modules, 63 déclarations auditées, sans `sorry` ni axiome ajouté. Optimalité du couplage et raccord asymptotique IG/CP/PB restent à formaliser. Priorité historique non établie. Tout reste local.


## PDF du manuscrit généré sous WSL — 12 octobre 2026

Le [PDF local du manuscrit D6](manuscripts/degree_six/main.pdf), version0.2, est disponible: **20 pages**, compilées avec Tectonic0.17.0 sous WSL2. Les seules corrections du source sont typographiques; références résolues, aucun caractère manquant. Journaux, paramètres et empreintes: [compilation WSL](experiments/manuscript_pdf_wsl_20261012/). Le prochain jalon reste la relecture indépendante et l’approfondissement bibliographique. Aucune publication ni formalisation logique ajoutée.

## Manuscrit D6 version 0.2 — preuves détaillées, 12 octobre 2026

Le [manuscrit local](manuscripts/degree_six/README.md) intègre maintenant les preuves de stabilité et de courbure: asymptotique scalaire, estimation globale jusqu’au bord des simplexes, construction entière donnant le majorant en q⁻³, structure de tous les tenseurs proches et identification variationnelle, avec traitement des faces singulières. La [revue de chaîne analytique](manuscripts/degree_six/proof_review.md) précise chaque obligation et ses limites. Ces preuves se lisent dans le manuscrit sans consulter les notes locales.

Les constantes et la construction entière sont contrôlées exactement sur les 2 700 résidus d’une période. Les données D6 et les artefacts historiques restent conservés; aucune nouvelle affirmation mathématique n’est ajoutée. L’audit ciblé de quinze textes, ses huit lacunes et la priorité historique non établie restent inchangés. Prochain jalon: relecture scientifique indépendante de l’ensemble et approfondissement bibliographique. Compilation PDF toujours indisponible dans cet environnement. Tout reste local.

## Premier manuscrit local — 12 octobre 2026

La priorité choisie est désormais le [manuscrit de degré six](manuscripts/degree_six/README.md), version 0.1 : résultat D6, certificat explicite, limite IG/CP/PB et conséquences arithmétiques NP53. L’[audit primaire](manuscripts/degree_six/prior_art_audit.md) compare quinze textes sur des passages ciblés; huit dossiers partiels ou non vérifiés restent signalés. Priorité historique non établie. Les replays exacts D6 et NP53 passent. Le PDF ne peut pas encore être compilé dans l’environnement actuel; le source LaTeX est conservé.

Prochain jalon : développer et relire les estimations de stabilité et de courbure, aujourd’hui condensées dans le manuscrit, puis approfondir les lacunes d’antériorité. Les pistes164/165 et les136supports ouverts restent conservées; elles ne conditionnent pas D6. Tout reste local, sans publication.


## Historique de reprise avant le choix du manuscrit

Reprise du 12 octobre : round79 validé et contrôlé de nouveau. Prochain
objectif proposé et critères : [suite80](reports/round80_next_steps.md).

## Jalon79 — degré local≤6 et rattrapage Claude

R79/FCL-262 borne à6 le degré d’un corps réel commun aux contrastes,
potentiel physique, masses et énergie d’une selle complète à profilCP fixé
sur les quatre cartes douces113/161/164/165. Les duaux complets peuvent
être choisis dans ce corps. Le circuit doux réduit la stationnarité de5à4
dimensions ; sa composante normale reconstruit la masse douce sans division
par zéro. Le cas plat est exclu sous hard1000strict. Quatre identités, six
motifs durs et24compressions passent en Fraction ; contre-revue favorable.
Les bords et singletons sont conservés. Aucune nouvelle selle ni exclusion,
aucun alignement ajouté à164/165, aucune borne universelle6 annoncés.

L’audit des consultations retrouve seulement deux autorisations manquées,
68 et74, désormais reçues explicitement.74 a terminé en502.310s ; sa
contre-revue corrige deux erreurs, sur l’implication PB déjà démontrée75
et sur les bornes de contraste saturées.68 a terminé en1042.535s sans prouver sa cible ;
les deux modèles servis sont confirmés et seuls les prompts historiques
autorisés ont été transmis. Aucun autre accord précis manqué identifié. L’ancien échec56
portait sur une exposition déjà résolue parEF56 ; aucune relance obsolète.
ClaudeOpus5.5HighviaWSL,timeout3600s ; agentsSol6.1Max.

Borne universelle32 et degré maximal d’instance certifié6 inchangés ;
136supports indépendants restent non fermés. Priorité historique,
formalisation compilée et percée majeure externe non établies. Objectif
majeur actif. Rejeu79 terminé PASS : trois contrôles hors ligne.
Reprise du 12 octobre confirmée ; voir experiments/round79/session_terminal.md.
Voir reports/round79_review.md et reports/round79_claude_recovery.md.


## Jalon78 — dix-huit supports indépendants exclus et raccord D6→113+

IC78/FCL-261 exclut18supports doux indépendants :
16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151.
Toutes leurs phases physiques SC51 et les deux signes sont couverts sous
IG/CP/PB,T3,k1,huit populations positives,c,h>0,hard1000strict et exposition
des supports entiers, même à masse nulle. Restent136des154supports.
Les plafonds l,r<3K sont prouvés par des identités Farkas rationnelles ;
51domaines entiers finis sont donc exhaustifs.159pinceaux et275points de bord
sont contrôlés exactement,43singletons conservés.16/17 ont aussi une preuve
analytique par les seules marges douces.214sur664obligations sont exclues.

FCL-259 corrige le suivi récent : D6/52 réalise déjà113+ avec14masses positives,
14égalités et14écarts stricts. Le degré6 était établi au tour52 ; ce tour
raccorde son indice et prouve l’obstruction à une selle en corps de degré≤2.
Son complément a soft161 mais hard1110 : il ne réalise pas161/hard1000.
Les cartes113,161,164,165 restent non exclues ; parmi leurs7obligations
signées,113+ est réalisée et optimale,6n’ont pas ce raccord connu.
Compatibilité avec H0∪H1 ne signifie pas alignement forcé, notamment164/165.
Les formulations historiques77 plus fortes sont rectifiées ici ; leurs
artefacts gelés restent conservés.

SG78/FCL-260 prouve la connexion avec des populations nulles sur les seules
catégories présentes, sansCP sur cette frontière. La dimension physique est
N−3 ; aucune matrice5 positive n’est annoncée siN<8.80motifs et1840coupures
sont reconstruits indépendamment. Combiné avecSG77, ce résultat couvre la
régularité de la branche canoniqueCP non négative pourc,h>0 ; les phases de
frontière et le raccord causal global demandent encore leurs preuves.

Deux consultations publiques Claude Opus5.5High terminées en346,318s et
261,864s, timeout3600s chacune. AgentsCodex de recherche Sol6.1Max.
L’audit corrige des sur-affirmations sur les racines intérieures et les
familles singulières ; aucun algorithme complet ni famille entièreIG importé.
Deux textes primaires proches confirment que le mécanisme géométriqueED6
est classique. La priorité du résultat causal n’est pas établie.

Borne universelle32 et degré maximal certifié6 inchangés. Aucune formalisation
compilée ou percée majeure externe établie ; objectif majeur actif.
Voir reports/round78_review.md et reports/round78_validation.json.


## Jalon77 — toutes les cartes mixtes restantes sont compatibles avec H0∪H1

MM77/FCL-256 exclut48,49,51,109,110,111,112,162 : treize obligations signées,
190 simplexes, 1173150 positions Bernstein,
955785 coefficients positifs, 342 faces nulles non physiques.
Le contrat conserve IG/CP/PB,T=3,huit populations positives,c,h>0,hard1000
strict,une paire dure et sept colonnes douces tendues pour le même dual.
Masses nulles, singularités et deux angles restent admis ; les diagonales
supplémentaires sont raccordées à DL65 sur59/116/117/167.
Restent113,161,164,165 et sept obligations signées ; aucune hors H0∪H1
dans ce catalogue. Leur réalisation et leur optimalité restent ouvertes.

SG77/FCL-257 prouve la connexion du graphe catégoriel des deux couches sous
CP et huit populations positives. Les4140partitions sont classées ; les
huit découpages possibles sont éliminés analytiquement. Le bloc énergétique
invariant projeté5 est défini positif même aux masses nulles. Le raccord
indépendant par127coupures et les contre-exemples hors contrat sont conservés.
La condition PD de IC76 est automatique sur un transport réellement admissible
sous ce contrat ; les154supports indépendants restent non fermés.

FCL-258 conserve des outils rationnels de faisceaux et de quadriques, avec
preuves analytiques et dix groupes exacts illustratifs. Deux revues publiques
Claude Opus5.5High terminées en287,789s et249,896s, chacune avec timeout3600s.
Un facteur2 erroné de Taylor est corrigé ; aucune donnée interne74 transmise.
Trois agents Sol6.1Max pour construction, noyaux et contre-revue. Les sources
primaires Chung et Boyd–Vandenberghe sont lues de façon ciblée, sans audit
global de priorité. Les outils génériques ne sont pas des théorèmes causaux.

Populations absentes et raccord global restent ouverts. Borne universelle32
et degré maximal certifié6 inchangés. Aucune formalisation compilée, priorité
historique ou percée majeure externe établie ; objectif majeur actif.
Voir reports/round77_review.md et reports/round77_validation.json.


Validation77 finale PASS : quatorze contrôles réellement rejoués depuis les
quatre nouvelles affectations du lanceur global en 259.427s ;
parties de 19.303, 131.125, 66.450, 42.550s, chacune sous540s. Les4010fichiers historiques
hors six suivis et255affirmations antérieures sont conservés ; registre258,
inventaire4198empreintes. Les75corruptions de certificats sont rejetées.
Le premier gel et son rejeu partiel, interrompu pour corriger le sens de la
paramétrisation P:R5→H5⊂R8 dans le rapport, sont archivés ; la preuve SG gelée
était correcte. Correction relue favorablement, puis14contrôles réexécutés.
Deux consultations Claude publiques terminées, timeout3600s ; aucun processus77
actif. Borne universelle32 inchangée ; objectif majeur actif, non atteint.


## Jalon 76 — dix cartes mixtes exclues et réduction des supports indépendants

MM76/FCL-253 ferme 188–193 et 206–209 sous IG/CP/PB, T=3, huit populations
entières positives, c,h>0, hard1000 strict, une paire dure et sept colonnes
douces tendues pour le même dual. Quinze nouvelles obligations signées sont
vérifiées ; cinq signes négatifs utilisent MM74. Deux reconstructions exactes
concordent sur 232 simplexes et 1104510 positions Bernstein,
dont 915195 positives ; 366 faces nulles sont non physiques.
Les deux angles, masses nulles et singularités sont conservés. Les huit
colonnes diagonales supplémentaires sont raccordées par DL65 aux unions196/197.
Audit : 44 domaines, 308 coûts manquants, 49 corruptions rejetées.

FCL-254 reconstruit les 158 supports sans circuit : 55 de rang5, 103 de rang6.
Quatre incompatibilités de marges imposent une population nulle ; 154 supports
restent non fermés. À profil rationnel fixé, la branche définie positive se
réduit à une unique éventuelle racine de degré au plus6. Le prix dual libre
de rang5 est conservé ; l'inventaire ne garantit pas la positivité définie.
Les cas singuliers et intervalles dégénérés restent ouverts.

FCL-255 conserve des exemples SDP classiques exacts : irrationalité malgré
Slater et unicité ; défaut de complémentarité stricte et droite KKT complexe
malgré un unique optimum réel PSD. Le primaire NRS est lu de façon ciblée ;
aucun degré générique n'est transféré au labo. Claude Opus 5.5 High a terminé
normalement en389,519s avec timeout3600s ; un facteur2 erroné est corrigé et
vérifié. Trois agents Sol 6.1 Max pour la recherche locale. Le seul prompt
Claude76 est public ; aucune donnée interne74 transmise.

Restent 12 étiquettes mixtes, 8 hors H0∪H1 et 20 obligations signées, 13 hors
H0∪H1. Les quatre compatibles113,161,164,165 n'ont toujours pas de réalisation
ou optimalité démontrée. Populations absentes et raccord global restent ouverts.
Borne universelle32 et degré maximal certifié6 inchangés ; aucune formalisation
compilée, priorité historique ou percée majeure établie. Objectif majeur actif.
Voir reports/round76_review.md et le rejeu borné reports/round76_validation.json.


Validation76 finale PASS : quinze contrôles réellement rejoués depuis les
quatre nouvelles affectations du lanceur global en 269.014s ;
parties de 13.999, 52.997, 155.015, 47.004s, chacune sous540s. Les3813fichiers historiques
hors sixsuivis et252affirmations antérieures sont conservés ; registre255,
inventaire4002empreintes. Le premier échec d'interface de statut est archivé ;
le diagnostic borné conserve son statut et tous ses champs scientifiques.
La correction reçoit une revue indépendante favorable. Tous les processus76
sont terminés. Les415tests historiques inchangés et Claude ne sont pas
relancés. Voir reports/round76_validation.json et
experiments/round76/session_terminal.md. Objectif majeur actif.

## Jalon 75 — six cartes exclues et identité structurelle PB

MM75/FCL-250 exclut126,127,128,129,216,217 pour les deux signes sous
IG/CP/PB, T=3, huit populations entières positives, c,h>0, hard1000 strict,
une paire dure utilisable et sept colonnes douces tendues pour un même dual.
Les masses nulles, singularités et deux contrastes indépendants sont conservés.
Deux reconstructions exactes concordent sur228simplexes et1059960positions
Bernstein, dont935023positives ;371faces nulles sont non physiques.
Les diagonales126..129 utilisent DL65 sur les unions116/117 ; aucune masse
supplémentaire n'est retirée sans ce raccord.196coûts réduits sont audités,
36corruptions rejetées. Voir proofs/mixed_mass_obstructions_75.md.

FCL-251 décompose PB en sommes non négatives, avec défaut de stationnarité
explicite et borne coercive. Sous stationnarité complète, masses admissibles
et tous les coûts réduits valides, PB est déjà une conséquence des autres
conditions.47contextes et1316représentations de prix sont vérifiés exactement ;
aucune exclusion supplémentaire n'en est déduite.

FCL-252 documente une limite classique des certificats Bernstein, source
primaire Sloth2017 lue et inférences locales distinguées. Claude Opus5.5High
a terminé normalement la revue publique en482,392s avec timeout3600s.
Les identités retenues sont vérifiées exactement ; aucun contenu interne74
transmis. Son prompt privé reste en attente de l'accord précis déjà demandé
après rejet automatique. Trois agents Sol6.1Max pour la recherche locale.

Restent22étiquettes mixtes,18horsH0∪H1 et35obligations signées,28horsH0∪H1.
Les quatre compatibles113,161,164,165 n'ont pas de réalisation ou optimalité
démontrée.158supports sans circuit, populations absentes et raccord global
restent ouverts. Borne32 et degré maximal certifié6 inchangés ; aucune
formalisation compilée, priorité historique ou percée majeure établie.
Objectif majeur actif. Rejeu borné en trois parties et conservation historique
consignés dans reports/round75_validation.json ; bilan scientifique dans
reports/round75_review.md.


Validation75 finale PASS : onze contrôles réellement rejoués depuis les
trois nouvelles affectations du lanceur global, en 612.827s
agrégées ; parties de167,311s,235,109s et210,407s, chacune sous540s.
Les tranchesPB24/23 couvrent exactement les47contextes canoniques.
Les3683fichiers historiques hors sixsuivis et249affirmations antérieures
sont préservés ; registre252, inventaire3806empreintes. Tous les calculs75
et revues sont terminés. Les415tests historiques inchangés ne sont pas
relancés. Voir reports/round75_validation.json et
experiments/round75/session_terminal.md. Objectif majeur actif.

## Jalon 74 — deux cartes mixtes supplémentaires exclues

MM74 ferme les cartes 144 et 145 pour les deux signes, sous IG/CP/PB, T=3,
huit populations entières positives, c,h>0, hard1000 strict, une paire dure
utilisable et sept colonnes douces tendues pour le même dual. Les masses
nulles, singularités et deux contrastes indépendants sont conservés.

FCL-248 rend explicites dix obstructions signées de marges par covecteurs
Farkas exacts. FCL-249 ferme 144−/144+/145+ par la masse douce ligne00 et
les deux gradients, puis utilise 145− de FCL-248. Le certificat et sa
reconstruction indépendante couvrent 90 simplexes, 329 670 positions de
coefficients Bernstein, 310 915 positifs et 79 faces nulles non physiques.
La frontière a=b n’ajoute aucune colonne pour 144/145 ; 109+ utilise DL65
sur sa diagonale, sans supprimer silencieusement une masse additionnelle.

Restent 28 étiquettes mixtes, 24 hors H0∪H1, et 47 contextes signés après les
obstructions 74. Les quatre compatibles 113, 161, 164, 165 n’ont pas pour autant
une réalisation ou optimalité démontrée. Les 158 supports sans circuit,
populations absentes et raccord global restent ouverts. Borne universelle 32
et degré maximal certifié 6 inchangés. Pas de formalisation compilée,
priorité externe nouvelle ou percée majeure établie. Objectif majeur actif.

Trois agents Sol 6.1 Max ont assuré construction et contre-vérifications.
Le contrôle de jauges PB vérifie 60 identités de contextes signés, sans
nouvelle exclusion. Claude Opus 5.5 High est prévu avec un timeout d’une heure pour
ce problème approfondi, mais le contrôle automatique a rejeté l’envoi du
nouveau payload interne 74 avant création du processus ; autorisation
spécifique demandée et en attente. Aucun contenu 74 transmis à Claude.
Voir proofs/mixed_mass_obstructions.md et reports/round74_review.md.

Validation74 finale PASS : huit contrôles réellement rejoués depuis le
raccord global en 60.706 s. Les 3 581 fichiers historiques hors
six fichiers de suivi et les 247 affirmations antérieures sont préservés ;
registre 249, inventaire 3 679 empreintes. Les trois agents74 ont terminé.
Les 415 tests historiques inchangés ne sont pas relancés. Voir
reports/round74_validation.json et experiments/round74/session_terminal.md.

## Jalon 73 — complément d’audit public OpenAI math

Deux agents Luna Max ont examiné la mémoire finie (famille 140), le transport
Monge/Coulomb 373, Brenier 374 et des certificats 087, au commit public
fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb. Ce complément préserve l’audit
antérieur. Sources primaires et passages de preuve ciblés lus ; aucun
théorème externe global certifié ni compilation Lean.

FCL-247 conserve trois contre-exemples rationnels classiques : marginales
identiques sans lois signal-message identiques ; succès uniforme après
moyenne sur les graines sans graine fixe universelle ; impossibilité de partage
par carte déterministe malgré un noyau stochastique réalisable. La borne
sur l’état terminal de la famille 140 ne borne pas notre transcript complet. Un test
de capacité de branches demanderait un support local certifié ; les coupes
ordinaires sont déjà des conséquences de nos marges.

Claude Opus 5.5 High a terminé une contrelecture favorable des deux
lemmes publics sous leurs hypothèses. La revue souligne l’indépendance
conjointe, les lois de paires et le prior conditionnel ; fixer une graine
préserve un succès moyen, sans fournir une graine universelle pour chaque
signal. Aucun théorème gaussien global n’est certifié par cette revue.
Le seul prompt envoyé à Claude contient des extraits publics ; outils
désactivés, timeout de 3 600 s. L’échec initial par plafond de sortie est archivé et
une unique relance du même payload a augmenté le plafond de sortie.
Aucun envoi du prompt interne 68. Aucun code tiers exécuté ni installation.
Pour les prochaines tâches approfondies, préférence utilisateur : Claude
Opus 5.5 High avec timeout de 3 600 s ; agents Codex de recherche Sol 6.1
Max. Luna Max reste réservé ici à l’audit documentaire demandé.

Les résultats72 restent inchangés : 30 mixtes ouvertes, 26 hors H0∪H1,
158 sans circuit, populations absentes et raccord global ouverts ; borne 32
et degré maximal certifié 6 inchangés. Aucune priorité historique nouvelle
ou percée majeure établie. Objectif majeur actif. Voir
reports/round73_openai_math_audit.md et experiments/round73/session.md.

Validation73 finale PASS : trois contre-exemples rejoués depuis le
raccord global en 1.937 s ; 10 410 empreintes publiques vérifiées,
3 535 fichiers historiques hors suivi et 246 affirmations préservés.
Registre247, inventaire3577. Le comptage ne vaut pas audit exhaustif des
sources. Voir reports/round73_validation.json et
experiments/round73/session_terminal.md. Tous les agents73 ont terminé.

## Jalon 72 — douze cartes mixtes exclues uniformément

CO72/FCL-246 exclut les cartes 50, 52, 53, 74, 75, 76, 77, 107, 108,
163, 172 et 173 pour les deux signes, sous IG/CP/PB, T=3, huit populations
entières positives, c>0, h>0, hard1000 strict, exactement une paire dure
utilisable et sept colonnes douces tendues pour le même dual. Les masses
nulles et matrices singulières restent admises. Les moyennes conditionnelles
imposent t≥1/2 et une borne contradictoire propre à chaque groupe.

L'audit indépendant vérifie 115 bornes de compagnons, 176 coefficients
Bernstein et 36 identités CO avec les deux directions libres. Les diagonales
a=b sont traitées directement. Le raccord du support contrôle 1 372 coûts
réduits sur 98 domaines ; les 28 colonnes supplémentaires possibles se
raccordent exactement aux doubles liaisons déjà exclues par DL65.

MX72 reconstruit les quatorze masses, sans inverser la matrice énergétique :
96 contextes signés de sur-couverture, dont 84 d'ordre physique, et 2 208
identités exactes. Les contrastes a=z/X et b=u/X restent indépendants.
Neuf racines issues d'un pilote borné sont certifiées dans des boîtes
rationnelles et rejetées ; ce diagnostic ne ferme aucune autre carte.

Restent 30 cartes mixtes, dont 26 hors H0∪H1 ; les quatre compatibles
113, 161, 164, 165 ne sont pas pour autant réalisées ou optimales.
Les 158 supports sans circuit, populations absentes et raccord global
restent ouverts. Borne universelle 32 et degré maximal certifié 6 inchangés.
Aucune formalisation compilée, priorité historique nouvelle ou percée
majeure externe établie. L'objectif majeur reste actif.

Trois revues Sol 6.1 Max favorables. Claude Opus 5.5 High reste prévu avec
un timeout de 3 600 s ; l'accord précis pour le seul prompt68 déjà préparé
reste en attente après rejet automatique. Aucun appel Claude72, push ou
publication. Voir proofs/mixed_co_obstructions.md,
proofs/mixed_full_stationarity_reconstruction.md et reports/round72_review.md.

Validation72 finale PASS : huit contrôles réellement rejoués depuis le
raccord global en 112.846 s. Les 3 434 fichiers
historiques hors six suivis et les 245 affirmations antérieures sont
préservés ; registre246, inventaire3 531 empreintes. Tous les calculs72
sont terminés. Les415 tests historiques inchangés ne sont pas relancés.
Voir reports/round72_validation.json et experiments/round72/session_terminal.md.

## Jalon 71 — les neuf cartes pures ligne sont exclues sous contrat

PL71/FCL-245 exclut uniformément la dernière carte 114−. Avec PL66–PL70,
les neuf étiquettes 54, 55, 56, 57, 114, 115, 166, 194 et 195 sont fermées.
Le contrat requiert IG/CP/PB, T=3, huit populations entières positives,
c=2l−r>0, h=2r−l>0, hard1000 strict, exactement une paire dure utilisable
et les sept colonnes douces tendues pour le même dual. Les masses nulles
et matrices singulières restent admises. Aucun transfert automatique
aux sous-supports dont les colonnes cessent d'être tendues.

La réduction entière k≤4A et 26 cellules donnent 130 130 positions de
coefficients, 67 680 positifs et 126 faces physiquement exclues. Les deux
branches A=1, k=2/3 sont fermées par trois séparateurs de masse et
d'exposition : 2 340 coefficients strictement positifs, listes rationnelles
et empreintes comparées directement au certificat canonique. L'audit
indépendant contrôle couverture, transformations et inverses de base.
NR71 vérifie aussi 46 identités de reconstruction, outil auxiliaire.

Les contre-exemples CP70 à Q<0 et les essais infructueux restent conservés.
Les trois revues Sol 6.1 Max sont favorables. Voir
proofs/pure_line_last_card_obstruction.md,
proofs/pure_line_integer_profile_reduction.md et reports/round71_review.md.

H0∪H1 reste ouvert : 42 cartes mixtes, 158 sans circuit, populations
absentes et raccord global demandent encore leurs propres arguments.
Borne universelle 32 et degré maximal certifié 6 inchangés. Aucune
formalisation compilée, nouvelle priorité historique ou percée majeure
externe établie. L'objectif majeur reste actif.

Claude Opus 5.5 High est prévu avec un timeout de 3 600 s. Le seul prompt68
préparé attend l'accord précis déjà demandé après rejet automatique ;
aucun appel Claude71. Aucun push ou publication.

Validation 71 finale PASS : huit contrôles réellement rejoués depuis le
raccord global en 75,603 s. Les 3 345 fichiers historiques hors six suivis
et les 244 affirmations antérieures sont préservés ; registre 245,
inventaire 3 430 empreintes. Tous les calculs 71 sont terminés.
Les 415 tests historiques inchangés ne sont pas relancés. Voir
reports/round71_validation.json et experiments/round71/session_terminal.md.

## Jalon70 — seule la carte pure ligne114− reste ouverte

PL70/FCL-244 exclut uniformément114+ et115+ par l'identité
E=36*C*(p+q)*Q : cinq cellules,25025positions de coefficients,
18060positifs et19faces physiquement exclues. La reconstruction indépendante
contrôle matrices, domaines, couverture et inverse de base. Masses nulles
et matrices singulières restent admises ; sept colonnes douces tendues
pour le même dual sont requises.

Avec PL66–PL69, seule114−,hard10,t>1,l≠r demeure ouverte parmi les
cartes pures ligne. Sa réduction entière donne a0≥2 ou a0=1,k1..4.
NR70 prouve ∂tNh<0 uniformément pourk2/3 par30coefficients stricts,
minima45 et17919/64 ; cela prépare la reconstruction de t sans exclure114−.
Deux profils relaxés non entiers ont Q<0, même avec a<1. Les échecs
de subdivisions et ces contre-exemples sont conservés.
Deux profilsCPintérieurs ont aussiQ<0 : ajouter CP seul ne suffit pas.

Les7918contrôles sans racine restent bornés. Une bande distincte jusqu'à
l=1000 contient1900profilsCPmarginaux et1479racines, toutes rejetées
par l'exposition. Ce diagnostic n'est pas une exclusion uniforme114−.
Les42cartes mixtes,158sans circuit,populations absentes et raccord global
restent distincts. H0∪H1 ouvert, borne32 et degré maximal certifié6
inchangés ; aucune formalisation compilée, priorité historique ou percée
majeure établie. Objectif majeur actif.

Voir proofs/pure_line_positive_resultant_obstruction.md,
reports/round70_review.md et reports/round70_next_steps.md.
Trois contre-revues Sol6.1Max, aucun Astra. Claude Opus5.5High reste
prévu avec timeout3600s : son prompt68 précis attend l'accord déjà demandé
après rejet automatique ; aucun nouvel envoi. Pas de push ou publication.

Validation70 finale PASS : treize contrôles réellement rejoués depuis le
raccord global corrigé en181,523s. Les3243fichiers historiques hors six
fichiers de suivi et les243affirmations antérieures sont préservés ;
registre244, inventaire3341empreintes. Le premier défaut de chemin de
sortie reste archivé ; un adaptateur contre-relu redirige la seule écriture,
avec calcul et sources gelés inchangés. Tous les calculs70 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon69 — les cartes114/115 se réduisent à trois cas asymétriques

PL69/FCL-243 exclut les 14 contextes signés autres que hard10,t>1
par 290 cellules : 1 133 550 positions de coefficients, 936 124 positifs
et 1 102 faces physiquement exclues. La cellule restante du diagnostic68
est fermée par la somme de deux témoins. Un contrôle indépendant reconstruit
la couverture et les coefficients ; aucune exception arithmétique de face.

Les marges excluent115− dans hard10,t>1. Sur l=r, CP et les marges
éliminent114+ et115+ ; la famille restante114− est exclue uniformément
par un résultant à 35 coefficients Bernstein strictement positifs, minimum
1701/64. Les masses nulles et matrices singulières restent admises.

Restent seulement114−,114+,115+ avec hard10,t>1 et l≠r dans ces deux
cartes, toujours sous sept colonnes douces tendues, IG/CP/PB et huit
populations positives. Les 42 cartes mixtes, 158 sans circuit, populations
absentes et raccord global restent distincts. H0∪H1 demeure ouvert ; borne32
et degré maximal certifié6 inchangés. Pas de formalisation compilée, de
nouvelle priorité historique ou de percée majeure établie. Objectif actif.

Le balayage exact 3≤l,r≤12 et ses 97 résultants sans racine restent bornés.
Les échecs de multiplicateurs et la comparaison CO locale réfutée sont
conservés. Voir proofs/pure_line_asymmetric_reduction_final.md,
reports/round69_review.md et reports/round69_next_steps.md.

Claude Opus5.5 High reste prévu avec timeout3600s. L'envoi du seul prompt68
attend l'accord précis déjà demandé après rejet automatique ; aucun nouvel
appel Claude. Trois contre-revues Sol6.1Max, aucun Astra. Pas de push.

Validation69 finale PASS : sept contrôles scientifiques réellement rejoués
par le raccord global en135,435s. Les3176fichiers historiques hors six
fichiers de suivi et les242affirmations antérieures sont préservés ;
registre243, inventaire3240empreintes. Tous les calculs69 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon68 — cartes54/55 exclues, deux cartes pures ligne restent ouvertes

PL68/FCL-242 exclut54 et55 pour les deux signes sous IG/CP/PB, T3,
huit populations entières positives et hard strict1000. Les sept colonnes
douces sont tendues ; masses nulles et matrices singulières restent admises.
Les66cellules sont vérifiées par deux constructions exactes indépendantes :
217800positions de coefficients,174063positifs,268faces physiquement
exclues, aucune exception arithmétique. Seuls les14signes de masses
interviennent dans les témoins, après réduction de l'intervalle par CO.

Le lot reconstruit aussi uniformément les deux masses sur22contextes signés
54/55/114/115 : covecteur d'échelle à charge positive, deux compatibilités,
308formules de masses et moyennes conditionnelles exactes Shigh/Alow.
Contre-revue Sol6.1Max favorable ; aucune formalisation compilée.

Restent114/115 pures ligne,42mixtes et158sans circuit. Les nouveaux
diagnostics ne clôturent pas114/115. H0∪H1 reste ouvert, borne32 et degré
maximal certifié6 inchangés ; priorité historique et percée majeure non
établies. Objectif majeur actif. Voir proofs/pure_line_54_55_obstruction.md,
reports/round68_review.md, reports/round68_next_steps.md et
reports/round68_validation.json.

Claude Opus5.5High reste préparé avec timeout3600s. L'envoi du seul prompt68
attend l'accord précis demandé après rejet du contrôle automatique ; aucun
processus ni résultat Claude68. Aucun Astra. Pas de push ou publication.

Validation68 finale PASS : trois contrôles scientifiques rejoués par le
raccord global en45,313s. Les3124fichiers historiques hors six fichiers de
suivi et les241affirmations antérieures sont préservés ; registre242,
inventaire3173empreintes. Tous les processus de calcul68 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon67 — deux cartes exclues par la stationnarité complète

PL67/FCL-241 exclut56 et57 pour les deux signes sous IG/CP/PB, T3,
huit populations entières positives et hard strict1000. Les sept colonnes
douces doivent être tendues ; les masses nulles et matrices singulières
restent admises. Le cas57− est raccordé à l'obstruction marginale PL66.

Les cinq équations reconstruisent les deux masses libres. Leurs quatorze
signes et trois contraintes d'échelle donnent un certificat rationnel
uniforme sur80cellules. Deux constructions exactes concordent :396000
positions de coefficients,335447positifs,293faces exclues. Trois faces
sont des profils précis non entier ou nonCP ; aucune face convexe entre
profils nonCP distincts n'est supprimée. Preuve contre-relue favorablement.

Restent54,55,114,115 pures ligne,42mixtes et158sans circuit. H0∪H1
reste ouvert, borne32 inchangée, degré maximal certifié6 ; pas de
formalisation compilée, priorité historique ou percée majeure établie.
Voir proofs/pure_line_full_mass_obstruction.md, reports/round67_review.md,
reports/round67_next_steps.md et reports/round67_validation.json.

Un appel Claude Opus5.5 High terminé en674,593s, timeout3600s demandé
par l'utilisateur, sans résultat mathématique exploitable importé. Le délai
d'une heure remplace l'ancienne consigne sans limite. Sol6.1Max pour la
contre-revue ; aucun Astra. Objectif majeur actif.

Validation67 finale PASS : trois contrôles scientifiques réellement rejoués
par le raccord global en40,349s. Les3070fichiers historiques hors six
fichiers de suivi et les240affirmations antérieures sont préservés ;
registre241, inventaire3121empreintes. Tous les processus67 sont terminés.
Les415tests historiques inchangés ne sont pas relancés.

## Jalon66 — trois supports purs ligne sont exclus

PL66/FCL-240 exclut les cartes166,194,195 pour les deux signes sous
IG/CP/PB, T3, huit populations entières positives et hard strict1000.
Les masses nulles et matrices singulières restent admises. 195− n'a aucun
profil physique ; les cinq autres cas ont Ga+cGt>0 sur133cellules et une
demi-droite entière de t, alors que la stationnarité exige Ga=Gt=0.

Deux contrôles exacts concordent :735570positions de coefficients,
658551positifs et228faces physiquement exclues. Les38modèles signés,
les domaines et couvertures sont contre-vérifiés indépendamment.
En complément, les marges excluent57− et CO donne t≤2a pour les neuf
cartes pures ligne. Les essais sur56±/57+ restent insuffisants et sont conservés.

Restent six étiquettes pures ligne54,55,56,57,114,115,42 mixtes et158sans
circuit. H0∪H1 demeure ouvert, la borne32 inchangée et la percée majeure
non établie. Pas de formalisation compilée. Voir
proofs/pure_line_halfline_obstruction.md, reports/round66_review.md et
reports/round66_next_steps.md. L'audit demandé sur openai/math, mené par
deux agents Luna Max, est consigné dans reports/openai_math_audit.md.

## Jalon65 — les sept doubles liaisons sont exclues

DL65/FCL-239 ferme les14 cas signés58/59/116/117/167/196/197 sous
IG/CP/PB, T3, huit populations entières positives et hard strict1000.
Les masses nulles et matrices singulières restent admises.

Le dernier cas196− exige de conserver l’intégralité des populations :
a0≥2, ou a0=1 avec r−b0=1 ou≥2. Sur ces trois branches,33 cellules
portent des certificats G+cNθ>0, c≤0, incompatibles avec G=0 etNθ≥0.
Les54450 coefficients sont non négatifs, dont36143 positifs ; modèles,
couvertures, transformations et frontières sont contre-vérifiés indépendamment.
Les13 autres cas sont raccordés aux preuves et contrôles64.

Les42 étiquettes mixtes,9 pures ligne et158 sans circuit restent des
obligations distinctes ; aucune exclusion automatique de sous-supports.
H0∪H1 reste ouvert, la borne32 inchangée et la percée majeure non établie.
Trois replays scientifiques PASS en67,761s ;238 affirmations antérieures
préservées, registre239. Pas de formalisation compilée. Voir proofs/double_link_integer_obstruction.md,
reports/round65_review.md et reports/round65_next_steps.md.

## Jalon63 — les quatre cartes strictes pure cube sont exclues

Les cartes78,79,218,219 sont désormais exclues pour les deux signes comme
points-selles énergétiques globaux sous IG/CP/PB. La nouvelle borne ST63
et des polynômes tangentiels strictement positifs ferment les six cas qui
restaient après79. Pour78−, le seul profil possible avec r=3 est non CP ;
le domaine r≥4 est traité uniformément. Masses nulles et matrices singulières
restent incluses.

Le nouveau certificat couvre106simplexes :1033032coefficients rationnels
non négatifs, avec contrôle strict des3286faces et contre-audit indépendant
des transformations et de la couverture géométrique. Les preuves analytiques
sont contre-relues ; aucune formalisation compilée n'est annoncée.

Ce résultat ferme la sous-branche pure cube1000 étudiée, pas toutes les faces
à une paire dure. H0∪H1 reste ouvert, la borne universelle32 inchangée et
la portée majeure non établie. Quatre replays scientifiques sont intégrés
au lanceur global ; registre238,236anciennes affirmations préservées.
Voir reports/round63_validation.json, reports/round63_review.md et
experiments/round63_review/card78_obstruction.md.

## Jalon62 — carte79 exclue uniformément, masses nulles comprises

PC62.79 exclut la carte pure cube79 pour les deux signes. Le signe négatif
contredit les marges ; le signe positif se réduit à trois familles entières.
Un polynôme tangentiel strictement positif contredit la stationnarité,
sans inversion de matrice ni hypothèse de positivité de toutes les masses.
Deux reconstructions exactes concordent :256coefficients Bernstein,
248positifs et8nuls, avec minoration stricte sur chaque famille.

Séparément, le contrôle fini de120profils CP exclut les480cartes archivées :
450par marges impossibles et30par signes exacts. Il ne prouve aucune
exclusion uniforme des trois autres cartes78,218,219. Une inégalité de
marge omise a été corrigée ; le diagnostic erroné reste conservé.

La couverture H0∪H1 reste ouverte, la borne32 inchangée et la portée
majeure non établie. Six contrôles rejoués depuis le lanceur global en
25,966s ;234anciennes affirmations préservées, registre236. Validation
consignée dans reports/round62_validation.json.
Voir experiments/round62_pure_cube/card79_obstruction.md et
experiments/round62_uniform/reconstruction.md.

## Jalon61 — exclusion d’un rayon sans contraste saturé

Pour le rayon positif du potentiel exposant CT29, les équations AL etAH
imposent des intervalles d’échelle disjoints. Seize certificats rationnels
primaux-duaux donnent une séparation des réponses d’au moins281/384.
Aucune échelle positive ne permet la stationnarité, même quand tous les
contrastes restent strictement sous leur borne. Ce résultat concerne une
direction fixe, pas toutes les faces ni tous les optima.

Le scan de20profils à8–10tours reste numérique ; son candidat principal
redevient scalaire après raffinement. La couverture H0∪H1 reste ouverte,
la borne générale32 inchangée et la portée majeure non établie.
Voir experiments/round61/ray_stationarity.md.

## Revue Claude56 — issue terminale après le jalon60

L’appel unique a terminé sur une erreur API de limite de sortie128000tokens,
après5677secondes, sans timeout imposé. Aucune revue mathématique exploitable
n’a été reçue ou intégrée, aucune relance effectuée. Provenance conservée
sous experiments/round60_claude_outcome/. La recherche locale reste active.

## Jalon60 — critère local d’alignement et obstruction stationnaire

Un rectangle de quatre colonnes serrées à contraste strictement positif
force y=0 ouY=0. Quinze occurrences sont vérifiées exactement dans trois
témoins déjà certifiés. L’existence d’un tel rectangle à tout optimum
reste ouverte ; les deux candidats flottants raffinés ne la réfutent pas.

Le potentiel exposant CT29 divisé par8 respecte les bornes des contrastes
mais reste hors des deux plans. Toute complétion de sa face exposée échoue
à la stationnarité : défaut de l’équation AL au moins151/640.

Si un optimum appartient à l’un des deux plans, la borne de degré devient12.
Cette implication est conditionnelle : la borne universelle établie reste32,
le plus grand degré exact certifié reste6, la percée majeure non établie.
Voir experiments/round60/exposure_stationarity.md et
experiments/round60_review/conditional_degree.md.

## Jalon59 — un décalage intergroupe non nul est nécessaire

O59/FCL-232 réfute la suppression universelle de la coordonnée y, même
avec huit catégories présentes. Pour m29T5r23q287mod345, le potentiel
optimal est unique et y=−18375/201452299. Le certificat rationnel contrôle
88orbites, couvrant12775350cellules étiquetées par symétrie.

Une seconde construction complète les marques du témoin NS58 : classe
m23T5r10q229mod325, même énergie, y=−17515/656100279 dans l'ordre des
groupes conservé. Les congruences CP sont vérifiées séparément.

Cette réfutation n'interdit pas une autre réduction, éventuellement sur
plusieurs hyperplans. Le scan de100profils ne prouve aucune couverture
universelle par les deux plans échangés par complément. La borne32 reste
inchangée ; aucun degré>6 ni portée majeure externe établi.
Voir proofs/nonzero_intergroup_offset.md et reports/round59_next_steps.md.

## Jalon58 — un optimum central non scalaire, mais rationnel

NS58/FCL-231 certifie le profil m23T5r10q81mod325 :
E=704326304/218700093 et C_IG=37197232930000/12668659314119091.
Son potentiel optimal est unique et non proportionnel aux charges. Les
deux moyennes de couche599/325et811/325 sont centrales, entre1et4.
La non-scalarité n'implique donc pas une nouvelle irrationalité.

Le certificat rationnel à14orbites contrôle le dual sur108orbites, les
marges et la stationnarité. Le relèvement couvre3887000cellules étiquetées ;
la connexité du témoin prouve l'unicité du potentiel. L'écart exact à la
borne arithmétique vaut134981099/47045597605664.

Preuve analytique et vérifications exactes séparées ; pas de formalisation
compilée, de degré>6 ou de priorité historique. L'objectif majeur reste
actif ; voir proofs/central_nonscalar_five_round.md et reports/round58_next_steps.md.

## Jalon57 — optimum exact à quatre tours et exclusion énergétique EF56

SO57/FCL-229 certifie, pour m9T4r5q6mod40, l'énergie16854/7949 et la
constante IG4494400/558234423. Un témoin rationnel à16orbites satisfait
les marges, la stationnarité et le dual complet sur4400cellules. Le potentiel
optimal est unique ; le couplage ne l'est pas nécessairement.
Toute la face EF56 de ce profil, extrémités comprises et avec n'importe
quelle complétion admissible, reste à distance énergétique au moins
15730400/63186601 de l'optimum.

EE57/FCL-230 exclut plus généralement la saturation énergétique simultanée
des sept orbites EF56 pour les profils à quatre tours, groupes2+2 et huit
catégories non vides. Preuve analytique uniforme, échanges polynomiaux
contrôlés exactement ; les autres circuits ne sont pas exclus.

Contre-revues root/Sol6.1Max favorables, pas de formalisation compilée.
Le balayage de160profils et quatre essais à cinq tours restent numériques.
Aucun degré supérieur à six, priorité historique ou portée majeure externe
établi. Objectif actif ; voir proofs/four_round_scalar_optimum.md,
proofs/energetic_exclusion_ef56.md et reports/round57_next_steps.md.

## Jalon56 — circuit de rang cinq avec marges CP et exposition stricte

EF56 réunit trois conditions : circuit à quatre tours de variation de rang5,
marges CP strictement positives pour m9T4r5q6mod40 et minorant quadratique
dont exactement sept orbites sont serrées. Les27autres slacks sont stricts,
certifiés dans un corps quadratique par deux reconstructions exactes distinctes.

Le premier candidat CR55 ne satisfaisait pas cette exposition stricte :
une huitième orbite est forcée par une identité de milieu. Sa compression
sur les potentiels exposants a rang3 ; aucune borne énergétique n'en découle.
Les erreurs de signe dual et de jauges de calcul sont conservées et corrigées.

Ce jalon ne prouve ni stationnarité énergétique, ni optimum global IG,
ni degré de valeur supérieur à six. Prochaine obligation : point-selle des
deux couches. Preuve et contrôles dans proofs/exposed_rank_five_circuit.md.
Nouveauté spécifique et portée majeure extérieure non établies.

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


## Jalon54 — degré algébrique au plus32 à tout horizon

DG54/FCL-223 donne une borne explicite universelle : toute constante
asymptotique IG a degré algébrique≤32, indépendamment de m et T, sous
le contrat IG/CP/PB. Chaque horizon est fixé pendant la limite en q.
La réduction CS à cinq coordonnées devient un minimax quadratique en
quatre variables après normalisation. Q54/FCL-222 traite les dégénérescences
par une perturbation rationnelle unique et une spécialisation non nulle.

Preuve analytique contre-relue Sol6.1Max ; ClaudeOpus5.5High retrouve
indépendamment la borne32 du lemme générique. Le comptage critique est
classique, dû à Nie–Ranestad. Pas de formalisation compilée, de solveur
exécuté ni d'optimum à taille finie. La borne32 n'est pas annoncée optimale ;
D6 donne une borne inférieure6 et la borne FD reste plus fine à trois tours.
Nouveauté spécifique et portée majeure externe non établies.
Voir proofs/universal_degree_thirty_two.md et literature/round54.md.


## Jalon53 — limites des constructions additives fixes

NP53/FCL-220–221 déduit de D6 une obstruction quantitative : aucun incrément
entier fixe de calendrier n'atteint le coefficient asymptotique optimal de
la classe m16,T3,r10,q≡7mod45. À dénominateur N fixé, la perte est minorée
par une constante explicite fois N^-270, borne conservatrice non pratique.
Le corps collectif des coordonnées de tout optimum algébrique contient
celui de la valeur, de degré6 ; les matrices singulières sont incluses.

Aucune partie infinie du graphe des calendriers exactement optimaux n'est
semilinéaire ni définissable en arithmétique additive de Presburger.
Il s'agit de leur construction en fonction de q, pas de mémoire temporelle
ou d'indécidabilité. Les arrondis variables restent possibles.

Preuve analytique contre-relue et contrôles exacts ciblés séparés ; pas de
formalisation compilée. Nouveauté spécifique et portée majeure externe
non établies. Voir proofs/nonperiodic_sharp_integer_gap.md et
literature/round53.md. Validation finale consignée dans reports/round53_validation.json.


## Résultat52 — irrationalité globale et borne six atteinte

**D6/FCL-218 : une constante IG de degré exactement six est certifiée.**
Pour m=16,T=3,r=10,q≡7 modulo45, le coefficient limite de
q³(M_q−lambda_q) est irrationnel. Le résultat réfute la rationalité
universelle et atteint la borne FD dans son propre domaine.

Deux reconstructions exactes indépendantes contrôlent le polynôme,
l'irréductibilité modulo53, le degré de l'énergie, les14 masses, le dual
complet,96 marges et48 stationnarités sur2880 triples autorisés.
Le support positif est connexe ; PB transfère l'optimalité au problème
global et IG/CP donne la limite. Aucun optimum à q fini n'est annoncé.
Voir [la preuve D6](proofs/degree_six_integer_gap.md) et
[l'audit primaire52](literature/round52.md).

Reproduction ciblée : `python3 -B -m experiments.round52.reproduce`
(cinq contrôles exacts, environ16secondes).

Il s'agit d'une avancée substantielle du laboratoire. L'irrationalité en
optimisation conique est connue ; la nouveauté spécifique IG reste candidate,
la priorité historique et la portée majeure externe non établies.
Les mentions antérieures de rationalité ouverte ci-dessous sont historiques.


**La branche à une paire dure dispose maintenant d’un catalogue structurel exact.**
[SP51](proofs/single_pair_support_reduction.md) réduit les liaisons mixtes ;
[SC51](proofs/single_pair_soft_catalogue.md) couvre222supports doux. Leurs
78circuits non triviaux sont classés et projetés exactement. Ces réductions
ne prouvent pas encore leur exclusion énergétique ni la rationalité générale.
Voir la [revue51](reports/round51_review.md).

**La branche à deux paires dures est exclue sous le contrat TP39.**
[LC50](proofs/low_collision_obstruction.md) ferme la collision basse complète
par164835coefficients exacts. [TP50](proofs/two_hard_pair_exclusion.md)
raccorde les104cas de collision aux240cas hors collision déjà couverts.
La branche à une paire dure et la rationalité générale restent ouvertes.
Voir la [revue50](reports/round50_review.md) ; aucune priorité historique revendiquée.

**Le catalogue de 240 cas hors collision est maintenant entièrement couvert.**
Les quatre résultats49 ferment les14cas signés restants :
[ML49](proofs/middle_low_minus_obstruction.md),
[P01L49](proofs/p01_low_minus_obstruction.md),
[P01H49](proofs/p01_high_obstruction.md) et
[EX49](proofs/extreme_stationarity_obstruction.md).
Les trois certificats totalisent2178540coefficients reconstruits indépendamment.
EX49 apporte une contradiction analytique :X≥2/3 contreX≤1/2.
Les collisions actives complètes et le raccord vers la rationalité générale
restent à traiter. Aucune nouveauté historique revendiquée.
Voir la [revue49](reports/round49_review.md) et les [étapes suivantes](reports/round49_next_steps.md).

**Deux obstructions critiques réduisent le catalogue de 34 à 14 cas ouverts.**
[MH48](proofs/middle_high_plus_obstruction.md) ferme p10/A<B haut/s+ ;
[P1148](proofs/central_p11_obstruction.md) exclut p11 dans les deux ordres
et pour les deux signes. Les identités sans division incluent les matrices
singulières.721455 coefficients sont reconstruits indépendamment ;20 cas
signés supplémentaires sont exclus,**7 restent après complément**.
La rationalité centrale générale et les collisions actives complètes
restent ouvertes. Voir la [revue48](reports/round48_review.md).

**La branche médiane bas/s+ est entièrement exclue.**
[ML47](proofs/middle_low_plus_obstruction.md) combine l'équation critique
avec une contrainte de masse ;124170 coefficients sont reconstruits
indépendamment,62 faces contrôlées et20 mutations scientifiques rejetées.
Avec MR46 et le complément, deux cas signés supplémentaires sont fermés :
**34 cas restent ouverts,17 après complément.** La rationalité centrale
générale demeure ouverte. Voir la [revue47](reports/round47_review.md).

**Deux obstructions réduisent les régions de paramètres encore possibles.**
[MS46](proofs/middle_stationarity_region.md) certifie28 simplexes par les
bornes de stationnarité ; [MR46](proofs/middle_reverse_region.md) en exclut
un autre par projection selonν. Les87385 coefficients sont vérifiés
indépendamment. Il reste21 simplexes non exclus parmi les50 étudiés après45 ;
ce comptage ne mesure ni un volume ni des phases entières. **Les36 cas
signés restent ouverts.** Voir la [revue46](reports/round46_review.md).


**Une obstruction planaire ferme quatre cas supplémentaires.**
[MP45](proofs/middle_planar_obstruction.md) exclut p10/A<B dans le triangle
haut avec s=−1, ses sous-supports et leur complément. Les3780 coefficients
sont vérifiés indépendamment ; aucune inversion du polynôme critique
n'est utilisée. **36 cas signés restent ouverts**,18 après complément.

**Le système projeté du support médian p10/A<B est inversible.**
[MD44](proofs/middle_support_determinant.md) établit D>0 sur les quatre
domaines nécessaires et λ∈[0,1], bords inclus. Les92400 coefficients sont
reconstruits indépendamment. Ce lemme ne ferme aucun cas :40 cas signés
restent ouverts. Voir la [revue44](reports/round44_review.md).
Validation ciblée44 PASS :415 tests,29 mutations et cinq contrôles nouveaux
réellement reproduits depuis le lanceur global.

**Les deux supports bas sont entièrement exclus sous leur contrat.**
[LB43](proofs/lower_physical_obstruction.md) combine la racine unique42
avec un certificat conditionnel : toute racine impose u>x, incompatible
avec la branche.64260coefficients nouveaux sont vérifiés indépendamment.
Les masses nulles, les deux ordres et le complément sont inclus ;24cas
signés supplémentaires sont exclus,40restent ouverts.
Voir la [revue43](reports/round43_review.md). La rationalité centrale
générale et la nouveauté historique restent ouvertes.
Validation ciblée43 PASS :415tests et39mutations rejetées.

**Les supports bas admettent au plus un candidat critique.**
[LD42](proofs/lower_support_determinant.md) rend leur système projeté
inversible ; [LP42](proofs/lower_support_obstruction.md) impose une unique
racine éventuelle, simple, avecλ>1/2 etC(1)<0. Deux vraies classes IG
réfutent la positivité universelle deC, mais leurs points contrôlés sont
inadmissibles comme optima. Les64cas signés restent ouverts.
Voir la [revue42](reports/round42_review.md). Rationalité centrale,
nouveauté historique et portée majeure restent non établies.
Validation ciblée42 PASS :415tests et103mutations rejetées.

**Le support central p01 est exclu dans l’ordre u≤z.**
[CL41](proofs/central_p01_events.md) utilise une identité d’adjugée sans
division et184800coefficients exacts sur112simplexes. Les masses nulles,
matrices singulières, sous-supports et complément sont inclus ; une
collision active avec colonnes supplémentaires reste distincte. Le
catalogue conserve64cas signés ouverts. Voir la [revue41](reports/round41_review.md).
La rationalité centrale générale et la nouveauté historique restent ouvertes.
Validation ciblée41 PASS :415tests et75mutations rejetées.



Un laboratoire exact sur la simplification des processus finis sous expériences
adaptatives : erreurs garanties, mémoire persistante et composition.


**Deux nouvelles familles de supports centraux sont exclues.**
[EG40](proofs/extreme_two_pair_bound.md) impose λ<1/4 au support extrême
π2λ, puis exclut l’ordre u≤z. [CL40](proofs/central_line_events.md)
exclut le support de ligne p10 dans cet ordre, par une partition exacte
des intervalles. Les cas singuliers sont traités ; une collision n’est
couverte que sous l’hypothèse explicite de support contenu. Le catalogue
conserve72cas signés ouverts, contre100 avant ce tour.
Voir la [revue40](reports/round40_review.md). La rationalité centrale
générale, la nouveauté historique et la portée majeure restent ouvertes.
Validation ciblée40 PASS :415tests,59mutations rejetées et nouveaux
certificats reproduits ; les anciens résultats scientifiques sont inchangés.


**Une famille de supports centraux est exclue sans recherche bornée.**
La [preuve TP39](proofs/central_two_pair_general.md) classe120 phases et
exclut le support doux du prixπ=λ ainsi que ses sous-supports :24 phases,
avec extension à u=z et aux matrices singulières. Les4363065 coefficients
exacts sont reconstruits indépendamment sur81 simplexes. Les autres
supports centraux et la rationalité générale restent ouverts. Voir la
[revue39](reports/round39_review.md) pour la portée et les échecs conservés.
Validation intégrale39 PASS :415 tests,57 mutations rejetées ; toutes
les reproductions exactes réussies en commandes séparées sous600s.

**Une branche centrale dure est désormais exclue pour tous ses paramètres.**
La [preuve CU38](proofs/central_branch_universal.md) combine une borne de
stationnarité avec un certificat polynomial sur16 domaines et un complément
entier exhaustif. Elle conserve le support et les égalités CH ; les autres
branches centrales et la rationalité générale restent ouvertes.

**L’ordre entre modes est réfuté même au centre strict.**
Le [certificat CC38](proofs/strict_central_order_counterexample.md) donne
un potentiel optimal unique avec x>u alors que les deux moyennes sont
dans(1,2). Le critère portant sur le type dominant reste compatible avec
ce témoin rationnel ; la rationalité générale reste ouverte.

Validation intégrale38 :415 tests et toutes les reproductions exactes
réussies ;58 mutations rejetées. Voir la [revue38](reports/round38_review.md).

**Rationalité démontrée pour tous les régimes extérieurs à trois tours.**
Les preuves [RF37](proofs/rare_feasibility.md) et
[RB37](proofs/rare_boundary_feasibility.md) ferment le régime rare/rare,
frontières comprises ; complément et résultats antérieurs couvrent les deux
moyennes hors de l’intervalle ouvert (1,2), dans le cadre T3,k1,c,h>0.
[RC37](proofs/rare_optimal_construction.md) construit les témoins rationnels
et décrit les optima. Les118470 coefficients des certificats sont vérifiés
indépendamment en arithmétique exacte. Les régimes centraux et la nouveauté
historique restent ouverts.

**Trois tours : témoins optimaux dans un corps de degré au plus six.**
La [preuve AW](proofs/three_round_algebraic_witnesses.md), relue indépendamment,
étend la borne de degré à un potentiel et un couplage optimaux dans un même
corps. Le [corollaire IT](proofs/three_round_integer_type_boundary.md) couvre
tous les paramètres IG à trois tours. Les couplages optimaux du profil
canonique fixé forment un polytope défini sur ce corps ; cela ne prouve pas
leur rationalité universelle.

La [preuve HM](proofs/hard_face_margin_constraints.md) donne trois inégalités
exactes pour chaque motif de face dure exposable. Leur échec simultané
suffit à la rationalité. L'exposition d'une face reste distincte de son
optimalité énergétique. IT fournit aussi un témoin compact de la valeur
1/81 déjà prouvée par CG16 ; aucune nouvelle valeur n'est revendiquée.

Preuves analytiques et contrôles exacts séparés. La revue Claude a terminé
en16minutes16secondes avec le délai1800secondes ; aucun exemple IG
irrationnel obtenu. Voir la [revue34](reports/round34_review.md).
Nouveauté historique, portée majeure et formalisation compilée non établies.
Validation intégrale34 PASS :415tests et toutes les reproductions exactes ;
45mutations rejetées dans le nouveau lot.

**Trois tours : degré global au plus six sans localisation — 11 octobre2026.**
La [preuve FD](proofs/full_three_round_degree.md), relue indépendamment,
traite les115circuits complets de chaque couche. Dans le régime
T3,k1,h>0,rfH non entier, l'énergie globale et C_IG ont degré algébrique≤6,
sans supposer l'optimum sur la face de variance ni l'ordre des contrastes.
Un critère supplémentaire suffit à leur rationalité. La rationalité
universelle et la nouveauté historique restent ouvertes.

L'[ordre faible global est réfuté](proofs/canonical_contrast_order.md)
par un vrai optimum rationnel à28états. La [preuve OV](proofs/outer_variance_rationality.md)
préserve la rationalité extérieure sous localisation, sans cet ordre.
Le [critère CI](proofs/scalar_attainment_intervals.md) décide exactement
l'atteinte de la borne scalaire pour les profils répliqués, en temps
polynomial binaire, et construit un témoin comprimé sur au plus8orbites.
Il classe aussi les dilations rendant le profil répliqué.

Revue croisée Sol6.1Max/ClaudeOpus5.5High ; le comptage initial103 de Claude
est corrigé à115 avec les circuits omis conservés. Preuves analytiques et
certificats exacts sont distingués ; aucune formalisation compilée ni
percée majeure externe revendiquée. Validation intégrale PASS :415tests
et toutes les reproductions exactes. Voir la [revue33](reports/round33_review.md).

**Rationalité structurelle et nouvelles familles exactes — 11 octobre2026.**
La [preuve RC](proofs/repeated_three_category_rationality.md) donne un
potentiel et un couplage optimaux rationnels lorsque T−1 modes identiques
occupent au plus trois catégories et qu'un mode reste seul. Tous les
couplages optimaux forment alors un polytope rationnel. À trois tours,
une éventuelle irrationalité globale exige les quatre catégories du groupe
répété ; la face de variance est dans ce cas réalisable, sans localisation
énergétique générale prouvée.

[OH](proofs/odd_horizon_corner_classes.md) construit une infinité de classes
SA globalement résolues à chaque horizon impair ; les fractions concernées
sont impossibles aux horizons pairs. [ID](proofs/interior_corner_dilation.md)
résout la famille intérieure m=8s,r=5s,T=3,q≡19mod45,s=4+3n : énergie41s/64,
coefficient83025/16777216, et localisation de tous les optima canoniques
sur la face de variance. L'équilibrage modal améliore strictement l'énergie
par rapport au clone SA de même norme.

Preuves relues, certificats rationnels indépendants. Validation32 PASS :
415tests et toutes les reproductions,34altérations rejetées dans le nouveau lot.
Nouveauté historique et portée majeure restent non établies. Objectif actif.

**La face arithmétique canonique peut être vide — 11 octobre2026.**
La [preuve VF](proofs/canonical_variance_face.md) réfute une localisation
universelle de l'optimum sur la face de variance arithmétique minimale.
Une famille infinie impose une masse positive hors de cette face ; un autre
exemple a les deux moyennes centrales et la face vide dans chaque couche.
VF donne aussi un critère exact de faisabilité à trois tours, garanti lorsque
les quatre catégories du groupe répété sont présentes. La faisabilité ne
suffit pas à prouver l'optimalité énergétique sur cette face.

La [preuve CO](proofs/global_contrast_order.md) borne chaque contraste global
par1/(T−1) et certifie une nouvelle valeur globale rationnelle à22états.
Elle réfute une tentative de comparaison des groupes couche par couche,
sans trancher l'ordre faible des contrastes. Preuves relues et vérifications
rationnelles indépendantes.
La [preuve SA](proofs/single_active_mode_rationality.md) résout en outre
une famille infinie malgré V vide : la symétrie impose un unique couplage
invariant, B0. Une formule globale vaut à tout horizon admissible ;
contrôles exacts à3et5tours. Validation intégrale PASS :415tests et toutes les reproductions exactes.
Nouveauté historique et portée majeure restent non établies. Objectif actif.

**Valeur globale exacte en temps polynomial binaire — 11 octobre2026.**
La [preuve BX](proofs/binary_complexity_global_value.md), contre-relue par Sol,
donne un algorithme théorique polynomial dans la taille binaire complète de
m,T,r,q. Elle combine le profil canonique PB, un oracle entier convexe sur
huit comptes, l'optimisation convexe et une reconstruction algébrique certifiée.
La sortie est un polynôme minimal et un intervalle isolant pour la valeur
asymptotique IG. Aucun calendrier à q fini n'est produit.

Cette amélioration dépasse la dépendance en T numérique de UD. Aucun moteur
KP, ellipsoïde, QE ou KLL n'est implémenté : les [contrôles rationnels](experiments/round30/oracle_verification.json)
vérifient les formules sur des cas finis, séparément de la preuve générale.
Deux certificats de séparation portent sur des horizons de40et100bits sans
énumération. Les [outils classiques sont attribués](literature/round30.md).
Nouveauté historique, importance majeure externe et formalisation compilée
restent non établies ; rationalité universelle ouverte. Objectif toujours actif.
Voir la [revue30](reports/round30_review.md).

## Jalon précédent : support constant

**Un optimum global sur au plus 16 orbites — 10 octobre 2026.**
La [preuve CS](proofs/constant_support_global_optimizer.md) donne un couplage
limite optimal porté par au plus **16 orbites**, indépendamment de la mémoire
m et de l’horizon T. Une orbite peut contenir beaucoup de cellules ; cette
borne ne réduit pas à16 le nombre d’états persistants.

La [preuve PB](proofs/population_balancing_global.md) sélectionne un profil
canonique global. CS ramène ensuite la formulation UD à **17 variables réelles**
et O(T^5)contraintes quadratiques. Un témoin algébrique existe dans un corps
de degré absolument borné, et des témoins rationnels l’approchent sur le même
support. L’algorithme exact polynomial en T numérique reste théorique ; aucun
moteur d’élimination réelle n’est exécuté.

La [preuve NX](proofs/sparse_marking_rationality.md) établit aussi une nouvelle
classe de rationalité à trois tours sous deux inégalités explicites, tandis
qu’un [contre-exemple exact](proofs/canonical_two_group_rationality.md) réfute
l’égalité des contrastes optimaux entre groupes de modes.

Preuves analytiques relues et contrôles rationnels séparés. La nouveauté
historique, la portée majeure externe et la formalisation compilée restent
non établies ; voir [l’audit primaire](literature/round29.md) et
[la revue](reports/round29_review.md). La rationalité globale générale et
les optima à q fini restent ouverts. L’objectif de recherche demeure actif.

## Reproduire

Python **3.12+**, bibliothèque standard uniquement ; aucune installation nécessaire :

```bash
python3 reproduce.py
```

La commande lance les tests, régénère les certificats déterministes,
compare leurs octets aux archives puis exécute les vérificateurs indépendants. Un seul
processus enfant à la fois, limite de 600 secondes par commande. Les données
archivées ne sont pas écrasées. Versions, empreintes et mesures se trouvent dans
`experiments/results/run.json`, les manifestes des boucles et
`reports/round34_validation.log`. Les415tests passent en48.496secondes ;
la reproduction intégrale34 est PASS en233.027secondes murales.
Le nouveau lot contrôle51empreintes et rejette45certificats volontairement
altérés ; ses certificats se régénèrent aux octets identiques. Les archives
des boucles antérieures restent vérifiées par leurs propres manifestes.

La reproduction inclut les 34 cas et 4 régimes étoile antérieurs, une exclusion
globale couvrant 10 histogrammes, les 256 paires initiales, **81 témoins pondérés**
et **40 optima encadrés en rationnels**. Les implications universelles utilisent
les preuves analytiques identifiées dans chaque certificat ; les tests ne les
remplacent pas.

La sixième boucle ajoute **28 lois conditionnelles complètes**, trois calculs
adaptatifs exhaustifs et un contre-exemple séparé avec graine extérieure.
La septième couvre exactement **288 925 matrices entières**, les 36 matrices
binaires du cas témoin et **23 lois conditionnelles** supplémentaires.
La huitième certifie trois optima à quatre états sur un domaine de
**12 302 424 matrices**, par exclusion exacte des marges puis énumération,
et cinq constructions d'approximation en dimension cinq à dix.
La dixième ajoute **16 constructions à deux arrondis**, avec encadrements
rationnels de largeur 2^−192 et 85 mineurs dominants positifs recalculés
indépendamment. Ces témoins n'ajoutent aucune optimalité finie certifiée.
La onzième ajoute **12 modèles et 278 lois complètes** ; elle classe aussi
les calendriers optimaux de deux problèmes à trois tours, parmi **4 224
tenseurs**, par 144 exclusions rationnelles sur 146 types de symétrie.
La douzième ajoute trois classifications sur **120784 tenseurs**, ainsi
que deux témoins rationnels élémentaires pour les petits cas de la preuve.
La treizième ajoute **19 modèles**, 241 noyaux et 232 produits exacts,
ainsi que quatre classifications couvrant **13 183 296 tenseurs** par
quotient et exclusion analytique des marges déséquilibrées.
La quatorzième ajoute **19 modèles**, 152 noyaux et 675 produits exacts,
deux classifications couvrant **9 033 664 tenseurs**, et trois témoins
rationnels qui traitent les petits cas de la preuve générale.
La quinzième ajoute **26 modèles comprimés**, 278 noyaux et 954 cellules
représentant 52 482 labels, avec contrôle exact des probabilités par label.
La seizième ajoute **5 contrôles quadratiques**, une direction divergente,
21 multisets exhaustifs et **20 constructions commensurables** couvrant
les quatre branches de parité. Les 53 nouveaux tests contrôlent aussi
le rejet de certificats altérés en conservant certaines marges.
La dix-septième ajoute **24 constructions binaires**, un contre-exemple
à la suffisance de la variance minimale et **21 tests** supplémentaires.
La dix-huitième ajoute **4 graines ternaires**, 3 témoins limites,
9 régularisations, 2 592 calendriers de récupération et **12 tests**.
La dix-neuvième ajoute un certificat dual sur90cellules,864calendriers,
quatre témoins ternaires à cinq tours et **16 tests**.
La vingtième ajoute une famille infinie, un certificat algébrique universel,
une revue indépendante de86identités et **10 tests** supplémentaires.

La vingt et unième rend explicites les profils entiers réalisables et leur
période suffisante : par exemple27→3 pour m4,T3,r1. Elle ajoute85profils,
170réalisations,56couches génériques, une comparaison exhaustive indépendante
sur59911multisets et15tests. Elle classe aussi une sortie de face de variance
pour des profils contraints non minimaux : aucune nouvelle constante globale
ne suit de ces contre-exemples. Preuves CP dans `proofs/variance_escape.md`
et VP dans `proofs/variance_escape_profiles.md` ; audit primaire Gale1957.

Commandes individuelles :

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m experiments.run --output /tmp/finite-causal-results
python3 certificates/verify.py /tmp/finite-causal-results/certificate.json
```

## Une condition exacte d’égalité globale

Sous h>0, la [preuve EF](proofs/equal_fraction_obstruction.md) ferme la
question laissée ouverte par SE : C_s atteint la borne de norme si et
seulement si fL=fH=f et Tf est entier. La valeur est alors
c_IG²f(1−f)/2. La construction conserve toutes les marges de couche,
y compris quand rf n’est pas entier, grâce au [critère PG](proofs/two_group_parity_criterion.md)
sur huit comptes. Elle fournit un couplage limite rationnel.

Les certificats vérifient70bases, huit directions d’arêtes, trois témoins
globaux et six graines entières. Deux Farkas réfutent l’extension à tous
les profils minimaux ; vingt altérations sont rejetées. La preuve universelle
ne dépend pas des scans finis. La rationalité des classes strictes reste
ouverte ; [audit primaire](literature/round26.md), nouveauté et portée majeure
non établies, aucune formalisation compilée.

## Réplication, rationalité et séparation des profils

[RP](proofs/replication_global_rationality.md) et EP garantissent la rationalité
globale lorsque rfH est entier, à tout horizon. Trois témoins supplémentaires
aux horizons4,5,6 sont certifiés. La [borne AM](proofs/asymmetric_minimal_profiles.md)
mesure le coût du déséquilibre modal sur la grille minimale et clôt deux
classes antérieures : énergies288/107 et1567500/247501, avec une unique orbite
de profil optimal dans chaque classe. Cela n’implique pas l’unicité du couplage.

Les sections suivantes retracent les jalons antérieurs ; leurs questions
ouvertes sont à lire à la date de chaque jalon. PB/UD remplacent désormais
la liste discrète résiduelle UR/BR et sa dimension dépendant de T.

## Un domaine global de recherche beaucoup plus petit

La [preuve UR](proofs/uniform_profile_radius.md) donne pour T≥3 une borne
explicite sur tous les profils optimaux. Avec BR, il suffit d'examiner
O_T(m^(T−1)) profils à horizon fixé. Le calcul continu utilise encore
l'algorithme théorique FA ; aucun moteur d'élimination n'est exécuté.

La [preuve BP](proofs/balanced_profile_obstruction.md) calcule deux nouveaux
minima globaux et exclut les18anciens candidats irrationnels globaux :
quinze sont dominés, trois fermés rationnellement. Douze énergies à profil
fixé restent ouvertes. La [famille SE](proofs/scalar_equality_product.md),
proposée par Claude puis corrigée et vérifiée, atteint une borne explicite
pour une infinité de paramètres non commensurables. Ces résultats ne
résolvent pas la rationalité globale générale. L'[audit primaire](literature/round25.md)
attribue les outils connus ; nouveauté et importance majeure restent ouvertes.

## Un profil irrationnel à trois tours

La [preuve IP réduite](proofs/reduced_irrational_profile.md) donne un profil CP
réalisable à quatre états et trois tours dont l’énergie optimale est
irrationnelle de degré4 : E≈52.4033740715007. Un certificat algébrique
sur les54cellules et un vérificateur indépendant établissent l’optimalité.
Le couplage optimal est unique ; aucun optimum entièrement rationnel
n’existe pour ce profil. Des masses rationnelles et un dual exact donnent
néanmoins un encadrement de largeur inférieure à2^−100.

Cela réfute la rationalité de tous les profils, après le théorème à deux
tours. La rationalité des constantes globales IG reste ouverte : notre
profil est non minimal et le minimum global de sa classe vaut zéro.
L’[audit primaire](literature/round24.md) attribue les outils coniques connus ;
la nouveauté historique et la portée majeure restent non établies.
La [réduction RT–K](proofs/invariant_profile_rationality.md), proposée par Claude
puis vérifiée, garantit la rationalité pour certaines classes de profils
à petite dimension invariante.

## Rationalité à deux tours et supports optimaux

La [preuve TR](proofs/two_round_profile_rationality.md) établit la rationalité
de l’énergie optimale de tous les profils CP à deux tours. Après élimination
d’un bloc forcé nul, un programme quadratique sur deux suites triées donne
une valeur quadratique rationnelle par morceaux et un témoin rationnel.
Les constantes globales à deux tours étaient déjà connues ; TR décrit
chaque profil admissible, sans calculer l’optimum spectral à q fini.

Pour les horizons supérieurs, [AO](proofs/algebraic_profile_obstruction.md)
donne un critère de rationalité sur le support effectif d’un optimum, puis
le renforce par factorisation récursive. Un certificat impose un optimum
au bord d’une face entièrement factorisable. Une autre face échoue au
critère simple mais admet un arbre à quatre branches rationnelles.
Cela élimine de faux candidats irrationnels, sans démontrer la rationalité
générale ni produire d’exemple irrationnel.
La [famille MS](proofs/second_moment_rationality.md), proposée par Claude puis
complétée et relue, donne aussi une formule à trois branches pour certains
profils symétriques à trois tours. [OP](proofs/boundary_optimal_polytope.md)
classe tous les optima comprimés du cas de bord par un trapèze rationnel.

Les [archives](experiments/round23_algebraic/RESULTS.md) ferment233des251profils
antérieurs ;18restent ouverts. Le lot vérifie263certificats de profils
(certains se recoupent),100bases et l’arbre rationnel. Les16certificats TR
contrôlent300inégalités duales complètes. Les [textes primaires proches](literature/round23.md)
attribuent les outils classiques ; nouveauté et portée majeure restent ouvertes.

## À horizon fixé, une dimension indépendante de la mémoire

La [réduction BR](proofs/block_profile_reduction.md) équilibre les degrés dans
chaque bloc mode/type. La [preuve FA](proofs/fixed_horizon_algebraicity.md)
ramène alors chaque profil à au plus4^T masses et un bloc PSD de taille4T+1.
La constante asymptotique IG est algébrique réelle, avec un degré borné par
T seul, indépendamment de m,r et de la classe arithmétique.

Cette preuve donne un algorithme exact théorique polynomial en m numérique
à T fixé. L’élimination réelle des quantificateurs n’est pas implémentée ;
les certificats contrôlent des compressions rationnelles finies. La preuve
ne donne ni rationalité générale ni optimum général à q fini. Les outils
classiques de symétrie et d’élimination sont [attribués](literature/round22.md).
La nouveauté de l’application à IG et son importance restent ouvertes.

Le [critère MF](proofs/minimal_profile_face.md) fournit une rationalité
conditionnelle et ferme exactement un profil à douze tours sur24orbites,
sans revendiquer le minimum global sur tous les profils. Les [archives de
la boucle22](experiments/round22/notes.md) conservent les recherches négatives,
les deux revues déléguées et les commandes reproductibles.

## Une constante exacte pour une famille infinie

Pour tout r pair>=4, m=2r+1,T=3 et q≡1+3r/2 modulo3r(r+1)/gcd(r+2,6),
la [preuve FX](proofs/forced_covariance_exact.md) donne

    q³(M_q−lambda_q) →
    3r²(r+1)²(108r⁴+5r³−160r²−28r+48)
    /[16(2r+1)^5(12r⁴+13r³−12r²−18r−4)].

La [construction FC](proofs/forced_covariance_family.md) explique pourquoi
la borne scalaire est strictement trop faible : une covariance est imposée
par les incidences d'un sommet marqué. La variance minimale reste réalisable.
Un certificat sur13orbites prouve l'optimum global ; les graines entières
et IG justifient le passage à la limite. r=2 conserve la formule VO ci-dessous.

Le vérificateur indépendant prouve les identités par une borne de degré352
et353 évaluations exactes, et les signes par des coefficients positifs.
Ces arguments établissent une portée universelle, au-delà des instances
finies. Aucun optimum exact général à q fini, aucune nouveauté historique
ni formalisation compilée ne sont revendiqués.

## Une obstruction structurelle à la borne scalaire

Pour m=5,T=3,n=5q+2 et q≡4 modulo9, la [preuve VO](proofs/variance_attainment_obstruction.md)
donne q³(M_q−lambda_q)→11502/978125, strictement au-dessus de la borne
scalaire324/27875. La variance minimale est réalisable, mais aucun témoin
qui la réalise au profil minimal ne satisfait l’équation propre requise.
Le coefficient exact est certifié par une inégalité duale sur toutes les
90cellules centrales et par une récupération entière sur la classe modulo9.

Le [critère SC](proofs/symmetry_covariance_criterion.md) ramène cette condition
propre à des équations linéaires de covariance après symétrisation. Le
[contrôle ternaire à cinq tours](proofs/attainment_obstruction_notes.md)
atteint au contraire la borne dans toutes ses classes. Les [archives](experiments/round19/RESULTS.md)
contiennent les témoins, les échecs et16nouveaux tests. Délégation équilibrée :
un lot Sol6.1Max et une revue ClaudeOpus5.5High, avec modèle servi vérifié.
L’[audit primaire](literature/round19.md) attribue les outils connus ; aucune
nouveauté, percée majeure ou formalisation compilée n’est établie.

## Trois états et quatre tours : une nouvelle classe explicite

Pour n=3q+1, la [preuve TF](proofs/ternary_four_gap.md) donne la limite
de q³(M_q−lambda_q) dans chaque classe modulo4 :

| q modulo4 | Coefficient |
|---|---|
| 0 ou2 | 16/2025 |
| 1 | 0 : relaxation atteinte exactement |
| 3 | 64/10125 |

Le [lemme AC](proofs/arithmetic_curvature_bound.md) renforce la borne
énergétique générale par une variance arithmétique dans chaque couche.
La [construction](proofs/ternary_four_construction.md) réalise l’égalité
propre et fournit les graines entières dans toutes les classes.
Les déficits relatif et absolu de succès aux échelles q⁴ et q⁸ ont
coefficient quatre fois celui du tableau. Le contrat garde un encodeur
et un transducteur communs à toutes préparations et politiques adaptatives,
action avant observation, trois états persistants et horloge externe.

Les [certificats exacts](experiments/round18/RESULTS.md) couvrent quatre
graines, trois témoins limites et neuf régularisations ; un vérificateur
séparé contrôle2592calendriers. La preuve générale ne dépend pas de ces
tests finis. Les valeurs exactes générales à q fini restent ouvertes.
L’[audit primaire](literature/round18.md) attribue les outils connus ;
aucune priorité, percée majeure ou formalisation compilée n’est établie.

## Deux états : coefficient explicite pour tous les horizons

La [preuve BO](proofs/binary_odd_gap.md) calcule désormais le coefficient
asymptotique pour tout horizon impair T=2k+1 fixé et n=2q+1. Poser

    c=T/(T²−1), theta=partie_fractionnaire[k(q−k)/T],
    v=T theta(1−theta), tau=partie_fractionnaire(k theta).

Dans chaque classe modulo T, si theta>0,

    q³(M_q−lambda_q) → c²v / [2(T−4tau(1−tau)/v)].

Si theta=0, GH est atteint exactement dès le régime stabilisé. Pour
T=5, les cinq constantes sont 25/5472, 25/4288, 0, 25/4288, 25/5472.
Avec le résultat commensurable, cela couvre tous les horizons à deux
états : aux horizons pairs, la constante vaut0 pour T≡2 modulo4 et
1/(8T²) pour T≡0 modulo4. Les tailles n paires atteignent GH exactement.

La preuve exclut les profils de degrés moins équilibrés, construit une
direction propre optimale et réalise les graines dans chaque classe.
Un contre-exemple montre que marges et variance minimales ne suffisent
pas à assurer l'optimalité de l'énergie. Les 24 témoins exacts et ce
contre-exemple sont [archivés](experiments/round17/RESULTS.md).
Les valeurs exactes à q fini restent ouvertes au-delà des cas déjà résolus.
Relecture par le même agent dans cette boucle ; aucune expertise externe
ni formalisation compilée. L'[audit primaire](literature/round17.md)
attribue les outils connus et ne démontre pas la nouveauté.

## Coefficient principal de l’écart entier, à toute mémoire et tout horizon fixés

Le [théorème général](proofs/integer_gap_limit.md) établit maintenant
l’existence de la limite de q³(M_q−lambda_q) dans chaque classe d’une
période arithmétique explicite. Ici M_q est la norme minimale entière
pour n=mq+r et lambda_q la relaxation GH. La constante est donnée par
un minimum sur des profils entiers réalisables et un programme continu
d’énergie de Laplacien. Elle est strictement positive quand la relaxation
n’est pas atteignable, et nulle dans les classes d’atteinte exacte.

Le [théorème commensurable](proofs/commensurate_integer_gap.md) donne
une formule fermée pour TOUS m,T,r fixés tels que m divise Tr. Poser

    k=Tr/m, f=partie_fractionnaire[k(T−k−1)/T].

Alors, le long de tous les entiers q,

    q³(M_q−lambda_q) → C=f(1−f)/(2T²).

Si f=0, la relaxation est exactement atteinte dès que les couches sont
stabilisées. Sinon, le déficit relatif de succès est équivalent à
TC/q⁴, et son déficit absolu à TC/q^(T+4). Par exemple, C=1/81 pour
m=3,T=3,r=1 ; C=1/128 pour m=2,T=4,r=1 ; C=1/512 pour m=2,T=8,r=1.
Ces résultats concernent les probabilités optimisées, avec UN encodeur
et UN transducteur pour toutes les préparations et politiques adaptatives.
Toutes les mémoires persistantes restent comptées.

La preuve construit simultanément les nombres d’indices hauts et de
sommets marqués, corrige une obstruction de parité, puis réalise exactement
les degrés par couches. Les limites déconnectées exigent une régularisation :
un [contre-exemple](proofs/integer_gap_variational_construction.md) donne
une vraie constante 27/320 alors que le calcul local au point uniforme
ne donne que 27/640. Les profils et le support seuls ne déterminent pas
la constante de chaque calendrier.

Les preuves ont plusieurs relectures internes. L’[audit primaire](literature/round16.md)
attribue notamment le programme continu au c-optimal design connu ;
il n’établit ni priorité de la limite entière ni percée majeure.
Les valeurs exactes à q fini et la classification générale des calendriers
optimaux restent ouvertes. Aucune formalisation compilée.

## Toute mémoire et tout horizon fixés : structure et approximation asymptotique

Le [théorème général](proofs/eventual_integer_structure.md) traite les
classes entières où la relaxation GH n'est pas atteinte. Fixer m,T>=2
et 0<r<m, puis faire croître q avec n=mq+r. Pour q assez grand,
**tous les calendriers optimaux** ont des marges q/q+1 et sont portés
sur les deux couches k,k+1, où k=floor(Tr/m). Les couches comptent
le nombre de tours où un label appartient à l'un des r grands blocs.
Le seuil dépend de m,T,r : il n'est pas uniforme en l'horizon.

La [construction explicite](proofs/eventual_layer_construction.md) donne
un calendrier entier dont la norme satisfait

    lambda_q <= norme construite <= lambda_q+C/q^3,

avec C et un seuil de construction explicites ; lambda_q est l'optimum
relâché GH. Les degrés de couche de tous les optima restent à distance
bornée des degrés relaxés. Leurs profils centrés forment donc une liste
finie à m,T,r fixés, sans que cela borne le nombre de calendriers.

Pour le succès robuste optimal s_q, cela donne

    lambda_q^(-T)−s_q = O(q^(-(T+4))),
    déficit relatif = O(q^(-4)).

Ces garanties concernent les probabilités optimisées du calendrier.
Les [témoins rationnels comprimés](experiments/round15_construction/RESULTS.md)
emploient des poids fixés : leur faisabilité est vérifiée séparément,
sans leur attribuer automatiquement cette précision asymptotique.
Le même encodeur et les mêmes noyaux servent toutes les préparations
et politiques adaptatives, avec m états persistants, temps externe et
action avant observation. La preuve universelle n'utilise pas les tests
finis comme prémisses.

La preuve est relue ; l'[audit primaire](literature/round15.md) attribue
les outils connus sans établir la nouveauté. Le résultat ne calcule pas
l'optimum exact de chaque classe obstructive ni un seuil structural
minimal. Aucune formalisation compilée ni percée majeure certifiée.

## Deux états, quatre tours : valeur exacte et tous les calendriers optimaux

La [preuve globale](proofs/binary_four_round_global.md) résout le contrat
robuste pour tout n : un même encodeur et les mêmes noyaux fonctionnent
pour toutes les préparations et toutes les politiques adaptatives, avec
action avant observation, deux états persistants et temps externe.

Pour n=2q+1, q>=1, tous les calendriers optimaux sont, à symétries près,
les tenseurs dont les seules cellules non nulles sont

    A_01=1, A_02=A_13=u, A_03=A_12=v,
    A_023=A_123=1, u+v=q−1, u,v entiers non négatifs.

Les indices donnent les tours dont le label appartient au grand bloc.
Tous les partages u,v ont la même valeur ; ils donnent exactement
floor((q−1)/2)+1 calendriers distincts modulo les symétries. La preuve
exclut d'abord les marges déséquilibrées et les cellules extérieures aux
couches2/3, puis résout le domaine restant. Elle couvre tous les noyaux
par la forme normale, sans extrapolation d'une recherche finie.

Pour q>=2, poser h=q−1 et N(y)=h+2y−h y^4. La racine admissible unique
y>1, N(y)>0 de N(y)^4(h+y)=y^8(h+2y+y^5) donne x=N(y)/y^4 et

    succès optimal = 1/[(x+h)(h+y)(h+2y)(x+h+y)].

L'erreur TV minimax est un moins ce succès. Pour n=3, le succès vaut
(9−sqrt(17))/32 ; pour n=2q pair, q^(-4) ; n<=2 permet la reproduction exacte.
Les poids x,1,y normalisés dans les blocs donnent les noyaux optimaux réels.
Les [19 modèles rationnels](experiments/round14_models/RESULTS.md), jusqu'à
201 préparations, approchent leur optimum à moins de 2^−96 en succès.
Le [vérificateur séparé](certificates/binary_four_round_models.py) recalcule
les probabilités, transitions, racines et bornes de Rayleigh.

Les cas n=9 et11 sont aussi [certifiés par énumération](proofs/binary_four_round_counterexamples.md).
L'[audit primaire](literature/round14.md) attribue les outils connus mais
n'établit pas la priorité de cette classification. La preuve analytique
est relue dans la session ; aucune formalisation compilée ni percée majeure
certifiée. Les optima entiers exacts à q fini restent ouverts pour les
paramètres généraux ; leur coefficient asymptotique est traité ci-dessus.

## Toute mémoire et tout horizon : une borne exacte et ses classes d'atteinte

La [preuve générale](proofs/general_horizon_integer_margins.md) détermine
le minimum de la norme tensorielle sur les tenseurs réels non négatifs
dont **toutes les marges sont entières**, pour toute taille m et tout
horizon T>=2. Elle classe tous les cas d'égalité et caractérise ceux qui
admettent un calendrier entier, donc un simulateur réellement optimal.
Les marges entières sont essentielles à cette relaxation.

Pour n=mq+r, q>=1 et 0<r<m, poser l=m−r, puis

    k=floor[T r(q+1)/n], b=T r(q+1)−nk, a=n−b.

Alors le succès robuste s est au plus lambda^(-T), où

    lambda=max_(z>0) (a z^k+b z^(k+1))/(l+r z^T).

Une unique racine positive z>1 d'un polynôme explicite donne ce maximum.
La borne est atteinte par un calendrier entier **si et seulement si**

    Tr divise ka et Tl divise (T−k)a.

Une construction cyclique fournit alors les partitions et les noyaux.
Tous les minimiseurs de la relaxation ont des marges q/q+1 et portent
sur les deux couches adjacentes k,k+1, avec degrés constants dans chaque
couche. La preuve établit ces contraintes sans les supposer au départ.
Les minimiseurs peuvent appartenir à plusieurs orbites distinctes.

La borne améliore strictement l'ancienne borne entropique lorsque b>0.
Quand les divisibilités échouent, l'optimum entier est strictement inférieur
à lambda^(-T), et sa valeur générale reste ouverte. Les cas m|n, n<=m
ou T=1 gardent leurs formules élémentaires précédentes.

Les [19 témoins rationnels](experiments/round13_models/RESULTS.md) ont
un succès distant de moins de 2^−80 de leur borne supérieure calculée.
Le [vérificateur indépendant](certificates/integer_margin_horizon.py)
contrôle probabilités, transitions, marges et encadrements. Les garanties
sur toutes préparations et politiques reposent sur la preuve analytique
et le contrat commun E,Q, avec m états persistants, temps externe et
action avant observation ; aucune mémoire partagée extérieure.

En parallèle, les cas à deux états n=5/7 et T=4/5 sont
[classés exactement](proofs/binary_horizon_counterexamples.md), avec
respectivement 1,2,2,2 orbites optimales. Ils réfutent la simple répétition
d'un optimum à deux tours pour obtenir un optimum à quatre tours.
L'[audit primaire](literature/round13.md) attribue le cas matriciel T=2
et les outils classiques. L'originalité de l'extension T>=3 et son
importance scientifique restent non établies ; aucune formalisation compilée.

## Deux états, trois tours : optimum exact pour tout nombre de préparations

La [preuve globale](proofs/binary_three_round_corners.md) résout le contrat
robuste à deux états et trois émissions pour tout n. Le même encodeur et
les mêmes noyaux doivent fonctionner pour toutes les préparations et toutes
les politiques adaptatives ; le temps est externe, sans mémoire cachée.

Pour n=2q, le succès optimal vaut q^(-3). Pour n=2q+1, un calendrier
optimal se décrit par un tenseur 2×2×2 : ses deux coins sont nuls, ses
trois cellules à un bit égal à1 contiennent a_i labels et leurs compléments
a_i+1 labels, où les a_i sont les trois entiers les plus équilibrés de
somme q−1. C’est l’unique orbite optimale, à permutations des tours et
échanges des deux états près. Sa [valeur exacte](proofs/binary_three_round_construction.md)
s’obtient par une seule équation scalaire à racine positive admissible unique.
L’erreur TV est un moins ce succès ; n<=2 permet la reproduction exacte.

L’équilibre des marges et l’absence des coins sont démontrés sur **tous**
les concurrents. Une estimation de concavité compare l’écart d’arrondi
au coût strict d’un coin ; deux comparaisons rationnelles traitent les
petits cas. Le théorème est entièrement analytique et ne repose pas sur
une extrapolation numérique. La [relaxation réelle à marges entières](proofs/binary_three_round_relaxation.md)
est atteinte par un tenseur entier exactement lorsque q≡1 modulo3.

En complément, les certificats classent exactement les cas n=9,11,13 :
120784 tenseurs, 3185 types, 3182 exclusions rationnelles. L’[audit de
textes primaires](literature/round12.md) attribue les outils connus et
n’établit ni priorité ni percée majeure. Aucune formalisation compilée.

## Mémoire minimale à tout horizon, jusqu’à une erreur TV de 3/4

Dans le contrat robuste avec un même encodeur et un même simulateur pour
toutes les préparations et politiques adaptatives, noter s le succès de
reproduire tout le transcript ; l’erreur est 1−s. Pour T>=2 et n>m, poser
`D=T(n−m)`. La [preuve générale](proofs/sparse_memory_threshold.md) donne

\[
D<n:\quad s=\frac{1}{4\cos^2(\pi/(L+2))},
\qquad L=\left\lceil\frac{n}{n-D}\right\rceil.
\]

Le seuil est exact : s est supérieur, égal ou inférieur à 1/4 selon que
D est inférieur, égal ou supérieur à n. La construction utilise des
chemins dont les collisions sont réparties entre les tours. Toutes les
mémoires persistantes sont comptées parmi les m états ; le temps est externe.

Cela détermine le nombre minimal d’états pour **toute tolérance TV entre
0 et 3/4**, et tout T>=2. Pour epsilon<3/4, définir
`K=max{a>=1 : 1/[4cos²(pi/(a+2))]>=1−epsilon}`. Alors

`m_min=ceil(((T−1)n+ceil(n/K))/T)`.

Au bord epsilon=3/4, `m_min=ceil((T−1)n/T)`. Par exemple, pour 100
préparations et 10 tours, l’erreur au plus 2/3 exige exactement **93 états** ;
l’erreur au plus 1/2 en exige **95**. Les tolérances rationnelles admettent
des noyaux rationnels réalisateurs. Le résultat spectral du chemin est
connu (Zhang–Li–Guo) et explicitement attribué ; le coloriage et le transfert
au modèle contrôlé sont prouvés. L’[audit](literature/round11.md) présente
ce résultat comme une application, sans annoncer une percée spectrale.

Au-delà de ce régime, répéter une partition d’un calendrier optimal à deux
tours ne suffit pas : deux [contre-exemples certifiés](proofs/three_round_counterexample_notes.md)
à trois tours et deux états le prouvent pour cinq et sept préparations.
Les calendriers gagnants sont classés ; leurs valeurs exactes sont
désormais données par la formule scalaire de la douzième boucle. Le cas
deux états et trois tours est désormais résolu ci-dessus ;
la structure pour tous les paramètres finis reste ouverte. La structure
éventuelle à mémoire et horizon fixés est établie ci-dessus.

## Une constante exacte dans chaque dimension à deux tours

Pour la source qui répète un symbole pendant deux tours, le problème de
mémoire se réduit au minimum M(n,m) de la norme d’une matrice entière
non négative m×m de somme n. Pour chaque m et n=mq+r, avec 0<r<m, la [preuve de stabilité](proofs/eventual_integer_balance.md)
établit que **tous les minimiseurs ont des marges équilibrées** dès
que `q>=Q(m)=64m(4m)^(2m)`. Le seuil est explicite et très grossier.

La borne relâchée lambda est connue. Poser `g=min(r,m−r)`,
`l=max(r,m−r)` et `d=1` si r<m−r, sinon d=0. Au-delà du seuil,

- si l divise g(q+d), l’écart M−lambda est nul ;
- dans chaque autre classe arithmétique, `M−lambda=Theta(q^(-3))`.

La perte relative de succès est donc exactement d’ordre q^(-4) dans
chaque classe obstructive, et son écart absolu d’ordre q^(-6).
La [preuve de la dixième boucle](proofs/sharp_integer_gap_asymptotics.md)
détermine désormais la constante. Fixer la classe `eta=g(q+d) mod l>0`
et poser `k=min(eta,l−eta)`. Alors

\[
q^3(M-\lambda)\longrightarrow
C_\eta=\frac{l^2k(l-k)^2}{m^3(l^2-gk)}.
\]

Ici lambda est la racine positive de `z²−(F−t)z−Dt`, avec
`D=q+d`, `F=2q+1−D`, `t=gD/l`. Les constantes du déficit relatif et de
l’écart absolu de succès sont toutes deux `2C_eta`, aux échelles q⁴ et q⁶.
La formule retrouve 4/81 à trois états et donne 9/128 à quatre états.

Une construction explicite à deux arrondis réalise cette constante et
approche l’écart entier à un facteur tendant vers **un**. Tous les minimiseurs
finissent aussi par équilibrer leurs sous-degrés croisés ; le seuil de cette
propriété supplémentaire est existentiel. Aucun équilibre ni aucune symétrie
des concurrents n’est supposé au départ. Trois relectures internes ont
contrôlé la preuve générale ; une dérivation séparée traite quatre états.
L’[audit des textes primaires](literature/round10.md) distingue ces résultats
des outils connus. La priorité et l’importance scientifique restent non
établies. Cette constante concerne T=2 ; la formule tous horizons ci-dessus
traite un autre régime de paramètres.

## Une approximation constructive en dimension générale

À deux tours, écrire n=mq+r et noter lambda la borne spectrale de la
relaxation à marges entières. Cette borne et ses cas d'égalité sont
[connus depuis un préprint de juillet2026](literature/round8.md).
Le [transfert explicite](proofs/dimension_general_extrema.md) caractérise
quand la divisibilité permet une réalisation entière exacte.

Lorsque cette divisibilité échoue, la
[nouvelle preuve quantitative du laboratoire](proofs/integer_gap_asymptotics.md)
construit une matrice entière symétrique telle que, pour q>2m,

`0 <= M(n,m)−lambda <= 1/[4q²(q−2m)]`.

En particulier, pour q>=4m, le succès robuste satisfait
`1−q^(-4) <= s/lambda^(-2) <=1`. Les familles cubiques à trois états
montrent que la puissance est optimale : le déficit relatif multiplié
par q⁴ tend vers8/81. La constante générale du majorant n'est pas
présentée comme optimale. La construction préserve exactement les marges
et la symétrie ; un argument classique de perturbation contrôle le résidu.

Ce résultat concerne le succès résiduel, avec une erreur TV égale à1−s.
Son originalité reste non établie par l'audit borné. La preuve est relue
et complétée par des certificats rationnels, sans formalisation compilée.

## Un même simulateur et un même encodeur pour toutes les préparations

La source peut être préparée en n'importe quel symbole i et doit le répéter
pendant T tours. Un canal fixé E(s|i) transmet cette préparation dans les
**m états de mémoire comptés**. Le simulateur ne reçoit ensuite que les actions
courantes et le temps ; ses noyaux sont communs à toutes les préparations.
Le canal initial est la seule information autorisée sur i, sans graine commune
extérieure. Cette initialisation diffère du modèle à préparation fixe ci-dessous.

La [forme normale robuste](proofs/preparation_robust_encoding.md) donne
T partitions successives, y compris celle de l'encodeur. Elle conduit à une
[classification complète](proofs/robust_two_round_spectrum.md) :

**La mémoire dynamique bat strictement toute mémoire latente fixe exactement
si T>=2, n>m et m ne divise pas n.** Dans tous les autres cas, leurs erreurs
minimax coïncident. Le même encodeur et les mêmes noyaux couvrent toutes les
lois initiales p via E#p, et toutes les politiques adaptatives de l'interface
modulaire.

Écrire n=mq+r. Avec
`S=(m-r)q log q+r(q+1)log(q+1)`, le succès robuste maximal s satisfait
`s<=exp(-TS/n)`. Lorsque n>m et r>0, cette borne est atteinte exactement si
**n divise T r(q+1)**. Une construction cyclique rationnelle atteint alors
l'optimum. À n,m fixés, [s est équivalent à exp(-TS/n)](proofs/robust_capacity_asymptotics.md).
L'erreur est 1-s ; elle tend vers un lorsque n>m, malgré l'avantage dynamique.

À deux tours, une matrice entière A décrit les intersections des partitions,
et le succès optimal est `1/min ||A||₂²`, pour A de taille m×m et de somme n.
L'[optimum est fermé lorsque n<2m](proofs/robust_two_round_spectrum.md), par
une forêt de chemins équilibrés. Il est aussi fermé pour
[deux états et tout n](proofs/robust_two_state_two_round.md).
La [classification à trois états](proofs/integer_matrix_extrema.md) résout
désormais tout n à deux tours : deux familles quadratiques, deux familles
cubiques, plus les cas divisibles et les petits cas. L'équilibre des marges
est démontré dans ces familles ; il n'est pas supposé pour les exclure.
Pour [trois symboles et deux états](proofs/robust_three_labels.md), tous les
horizons sont résolus par trois formules selon T modulo trois.

Pour n=7,m=3, la norme carrée optimale est la plus grande racine de
`z³−11z²+33z−16`, environ 5,71871. Elle bat strictement le minimum
`3+2sqrt(2)` obtenu en imposant des intersections de taille au plus un.
Les coefficients entiers supérieurs à un sont donc nécessaires ici.
La [vérification exhaustive](experiments/round7/RESULTS.md) couvre tous
les cas n=7,…,12, sans retirer de lignes ou colonnes vides.

Pour tout m>=3, la famille n=m²−1 a également un
[optimum exact et tous ses minimiseurs](proofs/near_square_integer_extrema.md).
Cette preuve adapte explicitement un argument connu de Cioabă–Gupta–Marques.
L'[audit ciblé](literature/round7.md) distingue ces antécédents des résultats
entiers étudiés ici ; la priorité de la classification 3×3 reste non établie.

| Préparations n | États m | Tours T | Erreur robuste optimale |
|---:|---:|---:|---:|
| 3 | 2 | 2 | (sqrt(5)-1)/2 |
| 4 | 3 | 2 | 1/2 |
| 8 | 5 | 2 | 2/3 |
| 3 | 2 | 3 | 3/4 |

Une graine commune indépendante de la préparation et accessible pendant tout
l'horizon change la valeur : le succès devient **min(1,m/n)** pour tout T.
Cette graine tient lieu de mémoire extérieure et n'appartient pas au budget
principal. À n3,m2,T3, les succès sont 1/8 avec mémoire fixe, 1/4 avec mémoire
dynamique et 2/3 avec cette ressource extérieure. Les trois lois sont comparées
sans présenter la troisième comme une compression physique à deux états.

L'[audit](literature/round6.md) a trouvé une couverture explicite du calcul
spectral par les pondérations alpha-normales de Lu–Man. La
[réduction aux hypergraphes](proofs/partition_hypergraph_bridge.md) attribue
cet outil, y compris sa version pondérée et son lien au coût diagonal ancien.
Le minimum spectral du chemin est également classique. Ces applications ne
sont pas annoncées comme des découvertes spectrales ; l'antériorité de la
réduction opérationnelle et des optimisations entières reste à examiner.

## Une préparation fixe à la fois : seuil pondéré du gain dynamique

Une source tire X selon p_1>=...>=p_n>0, puis le répète pendant T tours.
Le simulateur dispose de m états persistants, de l'heure externe et de noyaux
joints émission/transition arbitraires dépendant du temps. Pour chaque p,T,
il utilise un seul modèle pour toutes les politiques adaptatives de l'interface
modulaire ; il peut dépendre de p et de T.

À **tous les horizons**, un optimum remplit les poids dans leur ordre décroissant :
un préfixe plein, au plus un poids partiel, puis des zéros. Cette
[réduction par majorisation](proofs/majorization_prefix.md) s'appuie sur la
concavité du coût diagonal et reste valable sans uniformité.

Lorsque **n=m+1**, l'optimum global est une étoile pour tout T>=2 : seule une
paire reliant le poids partiel à un poids plein partage un état à chaque pas.
Pour chaque allocation entière des rencontres, une équation monotone suffit.
Pour trois labels et deux états, deux allocations voisines d'une solution
continue suffisent à trouver l'optimum entier.

Le [critère exact](proofs/nonuniform_one_missing_state.md), pour m>=2, est

\[
\exists T\ge2:\ E_{\rm dynamique}<E_{\rm statique}
\quad\Longleftrightarrow\quad p_{m-1}<p_m+p_{m+1}.
\]

Ainsi, pour trois labels, la mémoire dynamique peut aider exactement lorsque
le poids le plus lourd est **strictement inférieur à 1/2**. Au seuil d'égalité,
la mémoire fixe reste optimale à tous les horizons. Pour `(9/20,3/10,1/4)`,
les certificats montrent un premier gain à T=6 : T=3,4,5 sont encore statiques,
et T=2 l'est pour toute loi. Le résultat compare toutes les mémoires fixes
à m composantes, pas seulement un modèle choisi pour la comparaison.

Pour **tous n>m et p fixés**, les étoiles sont globalement optimales à horizon
suffisamment long. Leur allocation est généralement inégale. Définir c par
`sum_(i<=m) max(p_i,c)=1`, puis `B=sum_(i<=m) log(c/p_i)_+`. Alors

\[
1-\sum_{i=1}^m p_i-E(p,m,N+1)
\sim\frac{cB\,e^{-1-B/2}}{N}\left(\frac{B}{N}\right)^N.
\]

La fraction des rencontres avec le plein i tend vers `log(c/p_i)_+/B`.
Voir [structure éventuelle](proofs/nonuniform_long_horizon.md) et
[allocation et préfacteur](proofs/nonuniform_allocation.md). Il s'agit d'une
suite d'optima réoptimisés à chaque horizon, avec p,m fixés dans la limite.

Les [certificats pondérés](experiments/round5/RESULTS.md) distinguent 27 optima
statiques et 13 gains dynamiques parmi 40 instances. Un témoin de TV393/1600
bat aussi toute la classe des calendriers équilibrés pour `(1/2,1/4,1/4),T=3`.
L'[audit primaire](literature/round5.md) et la [revue](reports/round5_review.md)
distinguent les conséquences connues du rang un des résultats candidats.

## Cas uniforme à horizon long : tous les couples alphabet–mémoire fixés

Pour **tous n>m fixés**, un [nouveau théorème](proofs/long_horizon_star.md)
caractérise un simulateur globalement optimal dès que l'horizon est assez long :
il reproduit exactement m masses diagonales, ajoute une masse partielle et
répartit les ambiguïtés avec ce dernier symbole aussi également que possible.
Il suffit alors de résoudre une équation scalaire monotone. Le résultat
couvre tous les noyaux joints à m états dépendant du temps.

Si E est l'erreur optimale, N=T−1 et B=m log(n/m), le gain F=1−m/n−E vérifie

\[
F\sim\frac{\log(n/m)\,e^{-1-B/2}}{N}\left(\frac{B}{N}\right)^N.
\]

L'erreur tend donc vers **1−m/n** ; le petit avantage restant décroît plus vite
que toute exponentielle fixe. Cela quantifie la perte de précision lorsque
la même information doit être maintenue de plus en plus longtemps.

Un critère fini certifié sélectionne déjà cette classe aux paramètres
`(n,m,T)=(5,2,6),(8,2,11),(12,2,15),(8,3,12)`. Ces seuils sont suffisants
pour ces instances ; leur minimalité et leur validité à tous les horizons
suivants ne sont pas déduites des seuls certificats. L'existence d'un seuil
valable pour tous les horizons suivants est démontrée analytiquement.

## Capacité mémoire : caractérisation générale et seuils exacts

Pour reproduire K mots constants avec m états pendant T=N+1 tours, notons C
la masse initiale totale minimale permettant de donner une unité à chacune
de ces diagonales. Cette masse non normalisée est un outil de calcul ; les
simulateurs physiques restent des lois normalisées.

Écrivons K=mq+r, avec 0<=r<m. La [borne de capacité](proofs/entropy_capacity.md) est

\[
C\ge A=K\exp\!\left(\frac{N}{K}[(m-r)q\log q+r(q+1)\log(q+1)]\right).
\]

Pour K>m et r>0, **l'égalité a lieu exactement lorsque K divise Nr(q+1)**.
Un calendrier de partitions équilibrées réalise alors A avec des probabilités
rationnelles. Sur une source uniforme de taille n=A, l'erreur TV optimale
de tous les simulateurs à m états vaut exactement **1−K/n**. Ces optima
se transfèrent à toutes les politiques adaptatives de l'interface modulaire
définie ci-dessous, avec un même simulateur.

| Symboles cibles n | États m | Tours T | Erreur optimale |
|---:|---:|---:|---:|
| 8 | 3 | 3 | 1/2 |
| 12 | 2 | 4 | 3/4 |
| 24 | 4 | 4 | 3/4 |
| 540 | 2 | 6 | 107/108 |

Les quatre lois complètes sont recalculées par un
[vérificateur indépendant](certificates/cyclic_capacity.py). L'optimalité
universelle repose sur la preuve analytique, pas sur ces seules instances.
Ces exemples sont des seuils d'impossibilité de compression précise ; une
erreur proche de un n'est pas une bonne approximation.

Pour n,m,T quelconques, une [caractérisation exacte](proofs/diagonal_capacity.md)
réduit l'optimum uniforme à un ensemble fini d'histogrammes de partitions,
un programme convexe par histogramme et une recherche scalaire. Le choix
global des partitions reste combinatoire. Le dual entropique fournit des
certificats rationnels complets pour les exclusions strictes : leur contrôle
utilise uniquement des puissances entières et couvre chaque histogramme.
À n=5,m=2,T=3, le certificat et un témoin donnent

\[
\frac{544681}{1000000}<E_{5,2,3}\le\frac{525509}{964800}.
\]

L'écart est inférieur à un millionième. Une [preuve séparée](proofs/round4_frontier.md)
donne l'optimum exact `(21 sqrt(21)-69)/50` et s'étend à n=m+3,T=3.
La programmation géométrique et sa dualité sont des outils connus ; l'
[audit](literature/round4.md) compare aussi les factorisations stochastiques
en produits de matrices et leurs bornes de troncature.

Même lorsque la condition de divisibilité échoue, une construction explicite
a un coût à moins d'un facteur **1,061476** de la borne universelle. À K,m
fixés, le vrai rapport coût/borne tend vers un, avec écart O(1/N). Le
[taux de croissance exact](proofs/capacity_asymptotics.md) donne une séparation
exponentielle des coûts de couverture entre mémoire dynamique et mémoire fixe.

## Familles résolues à tous les horizons : un ou deux états manquants

Une source tire un symbole uniforme parmi **m+1** possibilités et le répète
pendant T tours. Nous déterminons l'erreur TV minimale de **tous** les
simulateurs à m états, avec noyaux joints émission/transition dépendant du temps.
La mémoire, l'horloge externe et l'initialisation sont explicitement comptées.
Une réduction prouvée remplace tout simulateur par des partitions successives
des labels ; l'optimum répartit les ambiguïtés aussi également que possible
entre les m états. Il ne suppose pas une partition fixe.

Pour **T=mk+1**, k>=1, soit t l'unique racine admissible de

\[
(m+1)t^{k+1}-(m-1)t-1=0.
\]

L'erreur optimale est

\[
E_{m+1,m,T}=\frac1{m+1}-\frac{(1-t)^T}{1+(m-1)t}.
\]

Les autres horizons sont résolus par une équation scalaire monotone unique.
La [preuve générale](proofs/one_missing_state.md) donne les paramètres du
simulateur et la borne inférieure sur tous les noyaux. Une
[bijection causale](proofs/partition_refresh.md) transfère exactement ce
minimum au problème contrôlé `y_t=X+u_t mod (m+1)`, après révélation initiale
de X : **un seul Q convient à toutes les politiques adaptatives**.

Le premier cas qui sépare mémoire fixe et mémoire mise à jour est n=3,m=2,T=3 :

| Classe de simulateurs | Erreur optimale réelle |
|---|---:|
| Deux états conservés comme variable latente fixe | `2^(2/3)-2^(1/3)` ≈ 0,327480 |
| Deux états pouvant évoluer | `(13 sqrt(13)-41)/18` ≈ 0,326231 |

Le témoin entièrement rationnel **47/144** bat déjà tous les mélanges de deux
produits. Les optima et leur comparaison sont analytiques ; les certificats
recalculent séparément les lois et les erreurs des témoins. Voir la
[preuve à trois symboles](proofs/dynamic_three_symbol.md), le
[théorème des mélanges statiques](proofs/round2_candidates.md) et les
[résultats reproductibles](experiments/round2/RESULTS.md).

Le résultat statique est plus large : pour n,m,T quelconques, l'optimum parmi
les mélanges de m produits admet des supports disjoints et une formule explicite
pour la cible uniforme. L'optimum **dynamique** n'est pas résolu pour tous n,m.

Une [extension relue](proofs/round3_notes.md) résout aussi **n=m+2**, tous horizons,
avec un label ignoré à l'optimum. À n=4,m=2,T=3, elle donne
`(17 sqrt(17)-55)/32`. Le témoin rationnel **17/36** est vérifié par deux calculs
distincts. La frontière n=m+3 est également résolue à T=3 par une
classification de toutes les paires de partitions ; l'argument à un seul bloc
ambigu ne suffisait pas à la résoudre.

**Statut scientifique :** énoncés démontrés et relus en interne ; contribution
candidate dans le périmètre audité, priorité non établie. Les travaux antérieurs
couvrent déjà le cas à un état et plusieurs mécanismes de partition. L'
[audit précis](literature/round2.md) expose les différences de métrique,
d'initialisation, d'horizon et de classe de simulateurs.

## Premier jalon conservé comme contrôle

La source émet un bit équitable X, puis répond à chaque action binaire u par
« u=X ». Elle mémorise X dans **deux états**. Pour un seul simulateur Q à
**un état**, commun à toutes les politiques adaptatives, l'infimum d'erreur TV
sur le transcript de T tours vaut, pour T>=2,

\[
\varepsilon_T=\frac12-\left(1-2^{-1/T}\right)^T.
\]

L'horloge est externe ; Q n'a ni accès à ses anciennes sorties ni graine
persistante gratuite. Sur les réels, le minimum est atteint. Sur les rationnels,
c'est un infimum non atteint, approché par les modèles certifiés. Deux états
permettent une simulation exacte. Si Q doit conserver exactement la première
marginale uniforme, son erreur minimale reste 1/2.

À T=2, les paramètres rationnels `p=2/3, x=3/4, y=1/4` donnent **5/12 < 1/2** :
conserver les marginales était une restriction injustifiée dans la conjecture
initiale. L'optimum `sqrt(2)-1` est déjà couvert par
[Aaronson et al. (2013), Eq.(19)](https://arxiv.org/pdf/1307.3953v2) et
[Ganardi (2022), Th.3.3](https://group.paterek.info/assets/phd_ganardi.pdf),
après réduction à l'approximation d'une loi diagonale par un produit.
Pour tout T, la région diagonale pertinente est déjà caractérisée par
[Kubjas–Rosen, Th.4.1](https://arxiv.org/pdf/1407.3254v2), reprise par
[Kahle et al., Th.4.1](https://arxiv.org/pdf/1605.01678v2).
La formule est une optimisation élémentaire sur cette région ; elle est
conservée comme contrôle, sans revendication de découverte.

| Horizon T | Infimum, valeur indicative | Statut numérique |
|---|---:|---|
| 2 | 0,41421356… | encadrement rationnel exact |
| 3 | 0,49122000… | encadrement rationnel exact |
| 4 | 0,49935920… | encadrement rationnel exact |
| 5 | 0,49996365… | encadrement rationnel exact |
| 6 | 0,49999831… | encadrement rationnel exact |

La preuve générale traite **tous** les noyaux à un état. Les cinq calculs
finis vérifient les approximants et leurs encadrements ; ils ne prouvent pas,
à eux seuls, l'optimisation universelle. Voir [la preuve](proofs/memory_minimax.md).

## Contrôles et composition

- Le contrôle a→a, b→c, c→b avec C(a)=C(b)=0, C(c)=1 reproduit le minimax
  **1/2 au prochain pas**, lorsque le prédicteur ignore le label de préparation.
- Identité, renommage, lumping exact, perte de corrélations, états inaccessibles,
  histoires nulles, randomisation, initialisation et post-sélection sont testés.
- **14 cas certifiés**, dont une famille où un feedback de deux états fait
  passer l'erreur ouverte de `2^(1-T)` à 1. Une garantie ouverte n'est donc
  pas préservée par un adaptateur causal arbitraire.
- **256 paires** de tables terminales binaires dans un espace précisément
  défini sont énumérées : **32 gains adaptatifs**, ratio maximal 2. Aucune
  minimalité sur tous les processus stochastiques n'est affirmée.

Le calcul exact est une DP sur masses sous-normalisées. Le vérificateur
réénumère l'arbre d'expériences et les chemins cachés sans importer cette DP.
La [sémantique](proofs/semantics.md) justifie les politiques déterministes,
le couplage local/global et le petit calcul de transformations. Les
[bornes de feedback](proofs/adaptivity.md) comptent séparément la mémoire
du contrôleur, de l'adaptateur et de l'enregistreur final.

## Lire et poursuivre

- [Question et quantificateurs](RESEARCH_QUESTION.md)
- [Sources](literature/sources.md), [matrice](literature/comparison.md),
  [sélection des trois candidats](literature/candidates.md),
  [audit OpenAI au commit fixé](literature/openai_audit.md)
- [Registre des affirmations](reports/claims.json),
  [revue mathématique et des certificats](reports/review.md),
  [revue bibliographique](reports/literature_review.md)
- [Rapport du jalon](reports/milestone.md), [état reprenable](STATE.md)
- [Revue de la deuxième boucle](reports/round2_review.md),
  [audit ciblé](literature/round2.md), [preuve générale](proofs/one_missing_state.md)
- [Revue du troisième jalon](reports/round4_review.md),
  [audit de capacité et revue asymptotique](literature/round4.md),
  [archives de la quatrième boucle](experiments/round4/RESULTS.md)

Le dépôt local est isolé du Git parent et n'a aucun distant. Aucune licence
de diffusion n'a été ajoutée : décision réservée au propriétaire. Le patch
du premier commit est généré dans `reports/first-milestone.patch` (hors suivi Git).


Validation78 finale PASS : sept nouvelles interfaces réellement exécutées depuis
le lanceur global en66.030s ; quatre étapesIC et cinq
groupes de contre-revue,18mutations rejetées. Les4206fichiers historiques hors
sixsuivis et258affirmations antérieures sont conservés ; registre261,
inventaire4326empreintes vérifiées avant ET après rejeu. Le premier échec
d’empreinte et le premier rejeu partiel par interface d’import sont archivés,
puis les sept contrôles sont réexécutés sous le gel final. Aucune feuille
mathématique gelée n’est modifiée pour ces corrections.

Deux appels publicsClaude78 terminés, timeout3600s chacun. Après le premier
gel78, l’accord humain précis pour le seul prompt74 est reçu ; consultation
séparée79 lancée via WSL,Opus5.5High,timeout3600s,sans autre fichier ni outil.
Elle est encore en cours et n’est pas une dépendance des preuves78.
Borne universelle32 et degré maximal certifié6 inchangés ; objectif majeur
actif, non atteint. Voir reports/round78_validation.json.
