# Question formelle — mémoire finie et préparations quelconques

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

## Couplage D6 vérifié dans Lean à profil fixé — 12 octobre 2026

La faisabilité étiquetée et l’optimalité complète du candidat D6 sont désormais compilées : toutes les marges de couche, stationnarité, minimum atteint dans EReal, concurrents quelconques du profil canonique y compris non invariants et singuliers, et degré six de la valeur. Le [projet](formal/degree_six/README.md) explicite toutes les hypothèses. Rejeu intégral : 17 modules, 130 déclarations auditées, aucun sorry ni axiome ajouté. La comparaison PB entre profils et le raccord causal/asymptotique via CP et IG restent à formaliser. Le contrat causal et les questions générales restent inchangés. Aucune priorité historique ni publication ajoutées; tout est local.

## Certificat D6 algébrique vérifié dans Lean — 12 octobre 2026

Une première formalisation compilée est désormais disponible dans formal/degree_six/. Elle prouve les degrés six de θ, de l’énergie matricielle E et de son multiple C, ainsi que l’existence et l’unicité de la racine réelle isolée, avec quantificateurs et hypothèses explicites. Le rejeu local complet passe; 63 déclarations sont auditées sans nouvel axiome ni `sorry`. Ce résultat formel ne raccorde pas encore C à la limite causale q³(Mq−λq): faisabilité/optimalité, IG/CP/PB et estimations analytiques restent à formaliser. Le contrat causal et les questions générales ne changent pas; aucune priorité historique ni publication ajoutées.


## PDF local disponible — 12 octobre 2026

Le manuscrit0.2 est maintenant disponible en PDF: manuscripts/degree_six/main.pdf,20pages, généré sous WSL2. Les corrections de présentation ne changent aucune formule ni conclusion. Le périmètre D6, la priorité historique non établie et le prochain travail de relecture indépendante/audit bibliographique restent inchangés. Tout reste local.

## Manuscrit D6 version 0.2 — chaîne analytique intégrée

Le périmètre reste m=16,T=3,r=10,q≡7mod45. Les estimations de stabilité et de courbure sont maintenant démontrées dans manuscripts/degree_six/main.tex, y compris le majorant entier préalable, l’absence de condition de connexion pour les concurrents proches et le traitement séparé des limites singulières. La caractérisation variationnelle est reliée aux minima entiers sans renvoi nécessaire aux notes locales. Aucun nouveau résultat, aucune borne universelle de degré, aucune priorité historique ajoutés.

Prochaine étape proposée: relecture scientifique indépendante du manuscrit complet et approfondissement de l’audit d’antériorité, dont les lacunes restent explicites. La compilation PDF reste indisponible. Les questions générales et pistes164/165 sont conservées. Tout reste local.

## Périmètre du premier manuscrit — 12 octobre 2026

La rédaction prioritaire porte sur m=16,T=3,r=10,q≡7mod45: constante de q³(Mq−λq) de degré exactement six, certificat global et conséquences sur les constructions entières. Voir [le manuscrit local](manuscripts/degree_six/README.md) et [son audit primaire ciblé](manuscripts/degree_six/prior_art_audit.md). La priorité historique reste non établie; aucun degré six universel ni impossibilité générale d’algorithme ou de mémoire n’est revendiqué.

Prochaine étape: compléter et relire les estimations analytiques condensées, puis approfondir les sources historiques non vérifiées. Les questions générales et les pistes164/165 conservées ci-dessous dépassent ce premier article et ne sont pas des prérequis de D6. Aucun dépôt public pour l’instant.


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

Il s'agit d'une avancée substantielle du laboratoire. L'irrationalité en
optimisation conique est connue ; la nouveauté spécifique IG reste candidate,
la priorité historique et la portée majeure externe non établies.
Les mentions antérieures de rationalité ouverte ci-dessous sont historiques.


## Résultat47 — fermeture de la branche médiane bas/s+

ML47/FCL-206 exclut le simplexe1 bas/s+ grâce à NZ>0 et
Cν+49(p+q)³(1−α−ρS)²H>0. À une vraie stationnarité,Cν=0 etH≤0
par la masse ligne11 ; contradiction. NZ et l'adjugée justifient D>0,NX>0
avant toute division.124170 coefficients indépendants,62 faces et20
mutations contrôlés. MR46 couvre le simplexe0 ; les masses nulles et
sous-supports contenus sont inclus, les collisions actives complètes séparées.
Le complément ferme deux cas signés nouveaux au total :34 restent ouverts,
17 après complément. Rationalité centrale générale et priorité non établies.

## Résultats46 — exclusions régionales précises

MS46/FCL-204 exclut17 simplexes bas/s− et11 haut/s+ par la région ST
ν≥k(1−λ) et les trois bords rationnels de la forme bilinéaire de masse.
MR46/FCL-205 exclut le simplexe0 bas/s+ par la projection Pν(X,Z), les
identités d'adjugée et une masse ligne11 nécessairement négative. Les87385
coefficients sont reconstruits indépendamment. Masses nulles et sous-supports
contenus admis ; régions complémentées par TP39, collisions actives séparées.
Ces29 simplexes parmi50 ne ferment aucune phase entière :36 cas signés
restent ouverts. Rationalité générale et priorité historique non établies.


## Résultat45 — obstruction planaire de masses

MP45/FCL-203 exclut la selle globale1000/P10 au support doux p10/A<B,
triangle haut, s=−1, et le complément1110/bas/s+ au prixp01. ST donne
ν>1/3 ; deux rangées donnent θ=Θ/(τβ), β>0. L'affinité enλ et3780
coefficients exacts imposent θ>2αS, contraire à la positivité d'une masse.
Masses nulles et sous-supports inclus ; collision active complète distincte.
Quatre cas signés nouveaux sont exclus ;36 restent ouverts. Rationalité
centrale générale et nouveauté historique toujours non établies.

## Résultat44 — inversibilité du système médian

MD44/FCL-202 établit D>0 sur les quatre domaines nécessaires p10/A<B,
λ∈[0,1] et les deux bords inclus. Les92400 coefficients exacts sont
reconstruits indépendamment ;56 simplexes,290 faces et493 chaînes sont
audités. Cette inversion permet une reconstruction unique à λ fixé, sans
prouver existence, absence ou unicité de racine critique. Aucun nouveau
cas exclu :40 cas signés restent ouverts. Voir proofs/middle_support_determinant.md.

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
Objectif majeur actif ; validation intégrale38 PASS,415 tests et429,472s.

## Résultat validé37 — rationalité de tous les régimes extérieurs

RF37 et RB37 résolvent universellement la dernière équation de stationnarité
rare/rare, frontières comprises. Les certificats indépendants couvrent72
blocs et118470 coefficients rationnels non négatifs, avec66 mutations rejetées.
RC37 donne une formule explicite d’énergie, un couplage et un potentiel
rationnels, et décrit tous les optima sans cooccurrence lorsque A4 est présent.
Le complément traite dense/dense ; EP et RC32 complètent les catégories absentes.
Ainsi, pour T3,k1,c,h>0 et μ1,μ2∈[0,1]∪[2,3], E_IG et C_IG sont rationnels,
et le polytope optimal du profil canonique fixé est rationnel. RC32 seul
n’implique aucune localisation sur V. Registre FCL-188 à190.

Une éventuelle irrationalité globale dans ce régime exige désormais au moins
une moyenne strictement centrale. La rationalité générale, la classification
des noyaux à q fini, la priorité historique et la portée majeure externe
restent ouvertes. Voir proofs/rare_feasibility.md, rare_optimal_construction.md
et rare_boundary_feasibility.md, et literature/round37.md.

ClaudeOpus5.5High : un appel, plafond1800s, succès1573,223s. Sa réduction
scalaire est contrôlée par12 identités polynomiales ; il n’avait pas démontré
le dernier signe. RF/RB sont validés séparément par Sol6.1Max. Le remplacement
du premier Sol après deux erreurs de flux est documenté ; aucun Claude relancé.
L’objectif majeur reste actif. Reproduction intégrale PASS :415 tests
en47,205s ; toutes les reproductions en276,974s. Lot37 :75 empreintes,
93 mutations rejetées, certificats régénérés aux octets identiques.
Registre190 entrées,187 antérieures préservées.


Date d'audit : 10 octobre 2026. Statut : résultats analytiques et reproductions
exactes ; nouveauté non établie. La sélection et les antécédents sont dans
`literature/candidates.md` et `literature/comparison.md`.

Deux contrats d'initialisation sont désormais traités. Le premier fixe p et
autorise à optimiser Q pour cette loi, avec un seul Q pour toutes les politiques.
Le second fixe un canal E(s|i) dans m états et un seul Q pour TOUTES les
préparations, via l'initialisation E#p. Le label i n'est disponible qu'au canal
initial ; aucun registre extérieur ne le conserve. Les étapes ci-dessous
conservent l'historique du premier contrat avant de définir le second.

## Interface et quantificateurs

Un processus fini est `(S,U,Y,rho,K_1,...,K_T)`. Au pas t, l'expérimentateur
choisit `u_t`, puis le noyau `K_t(y_t,s_t | s_(t-1),u_t)` produit conjointement
l'observation et le nouvel état. `H_t=((u_1,y_1),...,(u_t,y_t))` est le transcript.
Le temps t est public ; le modèle peut dépendre de T et de t. Les alphabets
sont finis et non vides. Les expériences exactes ont des paramètres rationnels.

Une politique choisit ses actions à partir de H seul, avec éventuellement
de l'aléa privé indépendant du système. Elle ne voit ni l'état caché ni
l'hypothèse P/Q. Au premier jalon, `B=all` : aucune limite de calcul ou de
mémoire de l'expérimentateur. Une politique commune est appliquée aux deux modèles.

`Delta_T(P,Q) = sup_pi TV(Law_P(H_T|pi), Law_Q(H_T|pi))`,
où `TV(p,q)=sum_h |p(h)-q(h)|/2`. Le même supremum est atteint par une politique
déterministe (preuve dans `proofs/semantics.md`). `Delta_ol` restreint les
actions à un mot fixé avant l'expérience. La randomisation indépendante du mot
ne change pas ce maximum. Ces distances comparent des modèles à interface égale ;
elles sont des pseudodistances sur leurs représentations internes.

La famille principale a UNE préparation : X uniforme dans {0,1}. Le pas 1
émet X et ignore u_1. Chaque pas t>=2 répond `y_t=1` si et seulement si `u_t=X`.
P conserve X dans deux états. Le bit est donc caché dans le système, mais révélé
à l'expérimentateur dès la première observation. Q ne peut pas relire ses
anciennes sorties ; son état interne doit les mémoriser s'il veut les réutiliser.

La cible est, pour chaque T>=2,

    e_T = inf_{UN Q_T à un état, initialisation fixe} sup_{TOUTES pi} Delta_pi(P_T,Q_T).

L'infimum porte sur tous les noyaux stochastiques à un état, dépendant du temps
et de l'action courante. Il ne s'agit pas de choisir un Q différent pour chaque
politique. L'initialisation ne contient aucun label de préparation ni graine
persistante gratuite. Les tirages de Q sont frais ; un aléa corrélé entre pas
nécessite une mémoire comptée. Les règles de Q sont publiques mais ne dépendent
pas de la politique choisie. Le problème n'est pas une optimisation convexe.

## Résultat retenu et pivot documenté

Le cas T=2 donne `e_2=sqrt(2)-1`. Cette valeur est **déjà connue** dans
l'approximation de corrélations par des distributions produits. Le labo explicite
la réduction du problème contrôlé à cet antécédent. La conjecture `e_2>=1/2`
sans contrainte sur la première marginale est réfutée par des paramètres
rationnels donnant `5/12`.

La question adjacente retenue dans la même famille est la lecture répétée,
pour tout T :

    e_T = 1/2 - (1 - 2^(-1/T))^T.

La preuve analytique traite tous les noyaux à un état, y compris ceux qui
dépendent arbitrairement des actions. Un test constant donne la borne inférieure,
et une bijection causale des transcripts donne la borne supérieure uniforme
pour toutes les politiques adaptatives. Le cas général est une conséquence
élémentaire d'une optimisation de distributions produits ; son originalité
n'est pas établie et aucun résultat inédit n'est annoncé.

Sur les réels, le minimum est atteint avec T bits indépendants de même biais
`Pr(bit=0)=2^(-1/T)` ; le premier est émis, puis chaque autre est comparé à l'action.
Sur les rationnels, c'est un infimum non atteint pour T>=2 ; des encadrements
rationnels et des modèles approchants sont certifiés. Si la première observation
de Q doit rester exactement uniforme, le meilleur écart est `1/2`.
Avec deux états, Q=P donne erreur zéro. Il n'existe pas d'autre taille entière
entre un et deux états : c'est le profil mémoire-erreur complet **pour cette
famille et ces conventions**, pas un résultat général de compression.

## Ressources et portée

- Mémoire système : nombre maximal d'états internes à un instant ; m états
  demandent au plus `ceil(log2(m))` bits. Ici P : 2 états/1 bit, Q : 1 état/0 bit.
- Horloge : indice de pas externe, gratuit dans le modèle non stationnaire.
  Une implémentation autonome doit ajouter son compteur ; on ne revendique
  pas le même nombre d'états pour elle.
- Paramètres : la précision des rationnels est distincte de la mémoire d'état.
  L'optimum réel utilise un nombre algébrique ; les certificats utilisent des
  rationnels dyadiques avec 24 itérations de dichotomie.
- Expérimentateur : transcript complet disponible. Les bornes auxiliaires avec
  contrôleur m-états limitent seulement la sélection des actions ; l'enregistreur
  et le test final restent illimités.
- Adaptateur : état séparé, compté multiplicativement avec les états du système ;
  pas d'accès caché à l'historique ni au label de préparation.

Le contrôle a/b/c est un autre problème, avec DEUX préparations adverses a et b
et la même information initiale visible C=0. Un prédicteur unique, initialisé
seulement par C, a erreur minimax 1/2 au prochain pas. Donner le label a/b au
prédicteur lève cette obstruction. Le noyau ne fournit aucun tel label implicitement.

Pas d'extension quantique au premier jalon. Pas de post-sélection implicite.
Les noyaux sur états inaccessibles restent normalisés, mais leur différence
n'affecte pas Delta pour une préparation fixée. Les histoires nulles sous les
deux modèles n'imposent aucune décision au témoin.

## Extension retenue après l'audit multipartite

Le cas à un état est désormais rattaché explicitement à la région de complétion
diagonale de Kubjas–Rosen, Th.4.1. La cible principale C3 est poursuivie avec
plusieurs états ; aucune nouvelle cible indépendante ni branche quantique
n'est ouverte.

Pour n>=2, la préparation unique est X uniforme dans Z/nZ. La source révèle X
au premier tour (u_1 ignorée), puis émet y_t=X+u_t mod n. Actions et observations
valent Z/nZ, l'action précède l'observation. Tous les autres quantificateurs et
conventions de mémoire restent ceux explicités ci-dessus. Nous déterminons

    inf_(UN Q à <=m états) sup_(TOUTES politiques adaptatives pi) TV(P^pi,Q^pi).

La preuve `partition_refresh.md` montre que cette valeur est exactement celle
de l'approximation de la loi diagonale D_n sur les mots constants par des
transducteurs sans actions à m états. Elle construit un simulateur Q contrôlé
unique : le noyau propose un label, puis applique le décalage de l'action
courante à sa sortie. Aucun état supplémentaire n'est requis.

Deux classes doivent rester distinctes : un mélange de m produits conserve une
seule variable latente inchangée, alors qu'un transducteur à m états peut la
mettre à jour. Les noyaux joints K_t(y,s'|s,u) sont plus généraux, à nombre
d'états fixé, que la convention HMM à émission indépendante de la transition.

Résultats de la deuxième boucle : forme normale optimale par partitions
successives pour toute diagonale ; optimum statique uniforme pour tous n,m,T ;
optimum dynamique pour n=m+1 puis n=m+2 et tous m,T. Les modèles dépendent de l'horizon.
La preuve générale est dans `proofs/one_missing_state.md` ; l'audit est dans
`literature/round2.md`. L'optimalité est analytique ; la vérification machine
ne certifie que les témoins, calculs finis et encadrements étiquetés comme tels.
L'extension n=m+2 figure dans `proofs/round3_notes.md`. Le cas n=m+3,T=3
est désormais résolu dans `proofs/round4_frontier.md` ; l'argument ancien
ne s'y étendait pas directement.

## Capacité et optimisation globale de la même cible

Pour une exigence diagonale positive d sur K labels, définir C_*(d) comme
la masse initiale non normalisée minimale permettant de dominer d avec m états,
tous les noyaux restant stochastiques. Alors C_*(d)<=1 équivaut à la faisabilité
d'une loi normalisée dominant d. Cette domination est la propriété requise
pour la TV ; on ne prétend pas conserver chaque égalité lors de la normalisation.

À partitions temporelles fixées, ce coût est un programme convexe avec dual
entropique exact. L'ordre des partitions disparaît au profit d'un histogramme
entier. Le minimum sur ces histogrammes reste une optimisation combinatoire.
La saturation de l'initialisation donne une caractérisation de l'optimum TV
pour tous n,m,T, puis des certificats rationnels d'exclusion stricte complets.
Voir `proofs/diagonal_capacity.md` ; les outils généraux de dualité ne sont
pas revendiqués comme nouveaux.

Pour K exigences identiques à un, la borne universelle de `entropy_capacity.md`
est atteinte selon une condition de divisibilité nécessaire et suffisante.
Les calendriers cycliques fournissent des familles uniformes dont l'optimum
global est rationnel, ainsi qu'un facteur universel inférieur à 1,062 hors
égalité (`capacity_asymptotics.md`). Ces résultats gardent la même cible C3,
les mêmes interventions modulaires et les mêmes conventions de mémoire.

Enfin `proofs/long_horizon_star.md` prouve que, pour tous n>m fixés, la classe
des étoiles équilibrées devient globalement optimale pour tout horizon assez
long. Son optimum est une équation scalaire unique et le gain résiduel sur
1-m/n possède un équivalent précis, d'ordre (m log(n/m)/N)^N/N. Le seuil
universel est existentiel ; quatre critères finis suffisants sont vérifiés
en rationnels, sans revendiquer leur minimalité. Il s'agit d'une preuve
analytique relue, pas d'un théorème compilé dans un assistant de preuve.

## Extension pondérée : même cible C3, préparation fixe quelconque

La source tire X selon p_1>=...>=p_n>0, émet X au premier tour puis X+u mod n.
L'égalité minimax avec l'approximation diagonale vaut pour chaque préparation
fixe, avec le même simulateur pour toutes les politiques. Les zéros éventuels
se retirent du support ; aucune uniformité en p approchant le bord n'est annoncée.

Pour tous les horizons, `majorization_prefix.md` prouve qu'un optimum peut
couvrir entièrement un préfixe des plus gros poids, puis une masse partielle.
Le coût diagonal est symétrique et concave ; le vecteur de remplissage par
préfixe majorise tous les autres vecteurs admissibles de même recouvrement.
La méthode ne prouve ni la convexité globale du problème ni l'unicité des optima.

Pour n=m+1, la structure étoile est optimale à tous les horizons T>=2.
`nonuniform_one_missing_state.md` donne une équation scalaire pour chaque
allocation entière. Pour n3,m2, seuls les deux voisins du maximum continu
restent à comparer. Un gain strict sur les mélanges statiques de m produits
existe à un horizon si et seulement si p_(m-1)<p_m+p_(m+1), pour m>=2.
L'égalité au seuil appartient au régime sans avantage dynamique à aucun horizon.

Pour tous n>m et p fixés, une étoile devient optimale à tout horizon assez
long (`nonuniform_long_horizon.md`). Poser sum_(i<=m)max(p_i,c)=1,
B=sum_(i<=m)log(c/p_i)_+ et N=T-1. Le gain résiduel sur 1-sum_(i<=m)p_i
est équivalent à cB exp(-1-B/2)(B/N)^N/N. Les fractions de rencontres tendent
vers log(c/p_i)_+/B (`nonuniform_allocation.md`). Les preuves traitent les
poids au seuil p_i=c ; l'assertion asymptotique seule ne force pas leur compte
entier à devenir nul. Les noyaux optimaux changent avec N.

Les 40 optima pondérés de la cinquième boucle sont encadrés en rationnels,
avec couverture de tous les comptes concurrents. Leur portée globale est
conditionnelle aux lemmes analytiques. La branche à une seule paire active
du préfacteur est une conséquence de la région diagonale de rang un connue,
puis d'un développement de Taylor. La classification globale dynamique
et la branche à plusieurs pleins actifs restent des contributions candidates,
sans priorité établie : voir `literature/round5.md` et `reports/round5_review.md`.

## Un seul encodeur et un seul modèle pour toutes les préparations

Le second contrat fixe une fois pour toutes le canal E(s|i), puis des noyaux
Q_t(y,s'|s,u), avec m états avant ET après chaque émission. Le label préparé i
est lu seulement par E ; le simulateur ne reçoit plus ni i ni une description
de p. Il reçoit les actions et l'heure externe. Conditionnellement à l'état
transmis, ses tirages sont indépendants des variables de l'encodeur qui ne
sont pas dans cet état. Le coût de paramétrage et l'horloge ne sont pas confondus
avec le nombre d'états persistants.

    inf_(UN E,UN Q,m états) sup_(TOUTES p,TOUTES politiques pi)
        TV(Law(P_p|pi),Law(Q initialisé par E#p|pi)).

La source préparée en i répond i+u mod n à chaque tour ; le même transfert
causal qu'auparavant ramène exactement le minimax à 1-max_(E,Q)min_iPr(i^T|E(i)).
Les préparations ponctuelles suffisent par convexité. L'encodeur peut être
rendu déterministe et les transitions redirigées par suffixes constants,
simultanément depuis tous les états initiaux : T partitions, code initial
compris, remplacent le transducteur complet. Voir `preparation_robust_encoding.md`.

Cette réduction donne une borne entropique, sa condition arithmétique exacte
d'égalité et son taux asymptotique avec préfacteur1. La comparaison des classes
est entièrement classifiée : dynamique strictement meilleur que statique iff
T>=2,n>m et m ne divise pas n. Les optimums sont fermés pour n3,m2,tousT,
pour n<2m,T2 et pour m2,T2,tousn. Les preuves et limites figurent dans
`robust_capacity_asymptotics.md`, `robust_three_labels.md`,
`robust_two_round_spectrum.md`, `robust_two_state_two_round.md`.

Une graine commune persistante extérieure, indépendante de la préparation,
change l'optimum de succès en min(1,m/n), pour tous T. Le choix adverse de
la préparation APRÈS cette graine donne un autre ordre de quantificateurs et
rétablit la valeur privée. Ces classes ne doivent pas être mélangées dans
une prétendue compression ; le contre-exemple est certifié séparément.

L'audit a identifié les pondérations alpha-normales de Lu–Man comme antécédent
couvrant du calcul spectral à calendrier fixé. Le minimum spectral classique
du chemin donne la formule n<2m. `partition_hypergraph_bridge.md` explicite
la traduction des probabilités d'émission en incidences d'un hypergraphe,
ainsi que C_P(d)=Lambda(H,d)^T pour le coût à préparation fixe. L'outil spectral
et le résultat sur les arbres sont connus ; leurs applications ne suffisent
pas à revendiquer une nouvelle théorie. La recherche suivante doit examiner
l'optimisation combinatoire contrainte et la portée opérationnelle restante.

La septième boucle résout analytiquement cette optimisation à T=2,m=3
pour tout n : `proofs/integer_matrix_extrema.md`. Les deux branches où
le quotient réel ne se réalise pas en entiers sont traitées par une forme
de Rayleigh strictement positive sur les perturbations restantes ; aucune
hypothèse globale d'équilibre des marges n'est introduite sans preuve.
Le cas n=7 montre que restreindre les intersections aux coefficients 0/1
change l'optimum. Six cas n=7,…,12 sont aussi certifiés exhaustivement.

À m variable, n=m²−1 est résolu avec caractérisation des cas d'égalité
par adaptation d'une preuve connue ; voir `near_square_integer_extrema.md`
et `literature/round7.md`. Les questions quantitatives ouvertes se déplacent
vers m>=4 hors familles traitées, et T>=3 avec plus de trois labels.
Résoudre une dimension ne permet pas de conclure une percée générale,
ni une nouveauté sans couverture bibliographique et évaluation plus larges.

La huitième boucle identifie un antécédent couvrant la relaxation générale :
Ben-Shimon–Eisner–Hoory2026. Son transfert biparti donne un critère exact
de divisibilité pour l'atteinte entière ; l'équilibre de la relaxation ne
doit pas être extrapolé aux minimiseurs entiers quand ce critère échoue.

Le complément quantitatif est une construction entière symétrique de norme
à distance au plus1/[4q²(q−2m)] de la relaxation, pour q>2m. Le succès
relatif perd au plus q^(-4) lorsque q>=4m. Cet ordre est optimal en général,
par les constantes exactes4/81 sur la norme et8/81 sur le déficit relatif
des deux familles cubiques à trois états. Voir `integer_gap_asymptotics.md`.
Les outils d'arrondi et de perturbation sont classiques ; l'originalité
de cette application et de ses constantes reste à établir.

La frontière ouverte devient l'écart entier exact en dimension générale,
ses constantes asymptotiques au-delà de trois états, et les horizons
supérieurs. Les trois petits cas m4,n9/n10/n11 ont désormais des certificats
finis couvrant toutes les matrices ; ils ne répondent pas à cette question
générale. Le contrat causal et les mémoires autorisées restent inchangés.


## Neuvième boucle : stabilité entière globale au-delà d’un seuil

Le maillon des marges non équilibrées est résolu pour q suffisamment grand,
avec un seuil effectif commun aux restes : Q(m)=64m(4m)^(2m). Tous les
minimiseurs de M(n,m) ont alors leurs marges équilibrées et le bloc interdit
nul. Preuve analytique relue dans proofs/eventual_integer_balance.md.
L’argument utilise une borne sur les offsets, la finitude quantitative du
lissage, puis un résidu entier ; il ne suppose pas une conjecture d’équilibre.

Pour m,r fixés, g=min(r,m−r), l=max(r,m−r), D=q+d avec d=1 si r<m−r et
0 sinon. La divisibilité l | gD donne la classe d’égalité exacte connue.
Dans chaque autre classe modulo l/gcd(g,l), M−lambda=Theta(q^(-3)), donc
le déficit relatif de succès est Theta(q^(-4)). Le seuil grossier, la
constante inférieure non optimale, l’horizon T=2 et la multiplicité autorisée
sont des limites explicites. La priorité de ce complément reste non établie.
La frontière n’est plus l’existence d’un ordre positif pour chaque classe,
mais sa constante exacte, le seuil nécessaire et la structure complète des
minimiseurs entiers dans les classes obstructives.


## Dixième boucle : constante générale désormais résolue

La frontière quantitative précédente est résolue dans
`proofs/sharp_integer_gap_asymptotics.md`. À m,r fixés et dans chaque classe
eta=gD mod l non nulle, k=min(eta,l−eta), la limite est

    q³(M(mq+r,m)−lambda) -> l²k(l−k)²/[m³(l²−gk)].

Les notations sont celles de la neuvième boucle. Une construction entière
symétrique à deux arrondis atteint la même constante. Le ratio des écarts
entiers tend donc vers un ; ce n’est pas une formule exacte à q fini.
Tous les minimiseurs ont éventuellement leurs sous-degrés croisés dans
{floor(gD/l),ceil(gD/l)}, sans seuil effectif annoncé pour ce renforcement.
La minoration couvre les matrices non symétriques et les limites réductibles.

Le succès robuste s=M^-2 a déficit relatif équivalent à 2C_eta/q⁴ et écart
absolu au relâché équivalent à 2C_eta/q⁶. Le même encodeur E et les mêmes
noyaux couvrent toutes les préparations et politiques adaptatives ; l’heure
est externe et les m états sont l’intégralité de la mémoire persistante.
Le contrat ne change pas et l’horizon reste T=2.

Preuve analytique relue, 16 témoins exacts, aucune formalisation compilée.
`literature/round10.md` compare les textes primaires sur contraction,
perturbation et énergie inverse ; McKee 2018 est maintenant accessible et lu.
Les outils sont connus. La nouveauté de la constante et de la réduction
opérationnelle reste non établie. La structure complète des minimiseurs et
les horizons T>=3 restent ouverts ; l’objectif majeur n’est pas déclaré atteint.


## Onzième boucle : mémoire exacte jusqu’à l’erreur 3/4, tous horizons

Le contrat robuste et son interface modulaire sont conservés. Pour T>=2,
n>m et D=T(n−m)<n, le succès exact vaut sigma_L=1/[4cos²(pi/(L+2))],
L=ceil(n/(n−D)). Le signe de s−1/4 est exactement celui de n−D.
Le nombre minimal d’états pour epsilon<3/4 est
ceil(((T−1)n+ceil(n/K))/T), avec K=max{a:sigma_a>=1−epsilon} ; au bord
epsilon=3/4, il est ceil((T−1)n/T). Tolérances rationnelles : réalisateurs
rationnels possibles. Voir proofs/sparse_memory_threshold.md.

La preuve globale passe par l’absence de cycles d’incidence puis applique
le minimum spectral connu au chemin lâche. Les capacités de chaque part
sont réalisées par un coloriage temporel explicite. L’audit round11 attribue
l’outil à Zhang–Li–Guo et Lu–Man. Ce transfert étend la portée du modèle,
mais ne constitue pas à lui seul une nouveauté spectrale ou une percée majeure.

À T3,m2,n5/n7, une classification exhaustive de 4224tenseurs et146types
prouve l’échec de la répétition P,Q,P d’un calendrier T2 optimal. Les lois
restent arbitraires et sont exclues par le dual exact ; le calendrier
optimal est classé sans formule fermée pour son succès. La liberté de
choisir une troisième partition différente reste une piste compatible.
L’équilibre de chaque partition n’est ni réfuté ni démontré en général.
La prochaine cible précise est le régime dense m2,T3,n impair, avec audit
et contre-exemples avant toute généralisation des deux gagnants certifiés.


## Douzième boucle : fermeture du cas robuste m=2,T=3

Pour tout n=2q+1>=3, le minimum entier de la norme multilineaire l3
2×2×2 est réalisé par les coins nuls, les cellules e_i de poids a_i
équilibrés de somme q−1, et les cellules complémentaires de poids a_i+1.
Le succès optimal est le cube inverse de cette norme, calculée exactement
par BT.4–8 dans `proofs/binary_three_round_construction.md`. Le cas pair
n=2q a succès q^(-3), et n<=2 est réalisable sans erreur.

Ce résultat concerne UN encodeur et UN transducteur pour TOUTES les
préparations p et TOUTES les politiques modulaires adaptatives. L’action
précède l’observation ; deux états persistants comptés, horloge externe,
pas de graine commune gratuite. Les bornes s’appliquent à tous les noyaux,
via la forme normale démontrée, et non seulement à une famille présupposée.

Les preuves `binary_three_round_balance.md` et
`binary_three_round_corners.md` excluent respectivement les autres marges
et les coins. Les petits q=2,3 ont une preuve par fractions explicites,
sans dépendance à un solveur ni à une énumération. L’atteinte du relaxé
à marges entières est exactement q≡1 mod3 (`binary_three_round_relaxation.md`).
Les optima réels admettent des approximants rationnels ; leur atteinte
rationnelle générale n’est pas supposée. L’audit primaire est dans
`literature/round12.md` : nouveauté et importance scientifique non établies.

Le lemme strict BI.1 (`binary_three_round_rigidity.md`) classe également
tous les minimiseurs : une seule orbite pour n impair ; pour n pair,
exactement les tenseurs dont les six marges valent q. Cette unicité porte
sur les calendriers, sans identifier toutes leurs réalisations par noyaux.

## Treizième boucle : relaxation exacte à tout horizon et toute mémoire

Le même contrat robuste est conservé. Pour T>=2,n=mq+r,q>=1,0<r<m,
poser l=m−r, k=floor[T r(q+1)/n], b=T r(q+1)−nk, a=n−b.
La norme tensorielle minimale sur les tenseurs REELS à MARGES ENTIÈRES
est désormais calculée exactement :

    lambda=max_(z>0) (a z^k+b z^(k+1))/(l+r z^T).

Le maximum est unique, avec z>1. Tous les minimiseurs sont caractérisés
par les marges q/q+1, les deux couches k,k+1 et la régularité de leurs
degrés séparés. L'équilibre est démontré sur tous les concurrents réels
à marges entières ; aucune symétrie ou connexité n'est imposée. La preuve
est `proofs/general_horizon_integer_margins.md`, relue indépendamment.

La relaxation est atteinte dans le domaine ENTIER si et seulement si
Tr|ka et Tl|(T−k)a. Une construction cyclique explicite fournit alors
un calendrier optimal et le succès lambda^(-T), avec noyaux réels et
approximants rationnels. À m2, ce critère est T|n k(k+1). L'ancienne borne
entropique coïncide exactement quand b=0 ; sinon GH est strictement meilleure.
Le cas T=2 et les outils d'ordre convexe et d'incidences sont connus et
attribués ; l'audit primaire T>=3 reste borné et ne certifie aucune priorité.

Les certificats de 19 modèles vérifient 241 noyaux et 232 produits exacts,
avec des écarts de succès <2^−80. Leur interface décale la sortie à tous
les tours ; ignorer la première action, dans la convention historique,
conserve exactement la valeur. Le même encodeur sert pour toute préparation,
le même simulateur pour toute politique. Toutes les mémoires persistantes
sont comptées ; aucune ressource partagée extérieure n'est ajoutée.

Les quatre problèmes m2,n5/7,T4/5 sont aussi classés complètement, avec
1,2,2,2 orbites optimales ; 386 types et 379 exclusions exactes couvrent
13 183 296 tenseurs via quotient et exclusion analytique des marges.
Les égalités entre les gagnants sont prouvées symboliquement. Répéter un
optimum T2 ne donne pas un optimum T4 pour n5 et n7. Plusieurs orbites
peuvent minimiser même dans les classes obstructives de la relaxation.

La frontière se déplace donc vers l'écart entier quand GH n'est pas
atteignable. La première cible générale est m2,T4,n impair : la relaxation
n'y est jamais atteinte. Les couches adjacentes et l'équilibre des marges
des minimiseurs entiers restent à démontrer ou réfuter globalement.
Les quatre classifications finies ne suffisent pas à les imposer.
Il n'existe toujours aucune formalisation compilée ni percée majeure établie.

## Quatorzième boucle : optimum entier complet à deux états et quatre tours

La cible ouverte à la boucle treize est résolue pour m=2,T=4 et tout
n>=1. Le contrat reste robuste : UN encodeur lit la préparation i une
seule fois, puis UN transducteur sert TOUTES les préparations p et TOUTES
les politiques adaptatives. L'action précède l'observation, deux états
persistants sont comptés avant et après chaque émission, le temps est
externe et aucune graine ou mémoire extérieure ne persiste. L'interface
répond i+u modulo n ; ignorer la première action conserve exactement la
valeur. La réduction à quatre partitions couvre tous les noyaux admis.

Pour n=2q+1, q>=1, TOUS les calendriers optimaux ont, après orientation
des marges (q,q+1) et permutation des quatre modes, les cellules suivantes :

    A_{01}=1, A_{23}=0,
    A_{02}=A_{13}=u, A_{03}=A_{12}=v,
    A_{023}=A_{123}=1,
    u,v>=0 entiers, u+v=q−1 ; toutes les autres cellules sont nulles.

Les indices désignent les modes dont le bit vaut1. Tous les partages u,v
ont la même norme multilinéaire l4. Ils donnent exactement
floor((q−1)/2)+1 orbites, correspondant aux paires non ordonnées {u,v}.
Cette classification concerne les calendriers, sans identifier tous les
encodeurs et noyaux qui peuvent réaliser la même valeur optimale.

Pour q>=2, poser h=q−1 et N(y)=h+2y−hy⁴. Si rho est l'unique racine
de N dans (1,+infini), il existe une unique solution y dans (1,rho) de

    N(y)^4(h+y)=y^8(h+2y+y^5).

Avec x=N(y)/y⁴>0, le succès robuste exact est

    s=1/[(x+h)(h+y)(h+2y)(x+h+y)],

et l'erreur TV minimax du transcript complet vaut 1−s. Pour n=3,
s=(9−sqrt(17))/32. Pour n=2q pair, q>=1, s=q^(-4) et tous les
calendriers minimaux ont leurs huit marges égales à q. Pour n<=2,
la reproduction est exacte. Des poids x pour le label01, 1 pour les
2h labels croisés et y pour les deux triples, normalisés dans chaque
bloc, réalisent l'optimum réel. Des poids rationnels positifs l'approchent,
sans affirmation générale d'atteinte rationnelle.

La preuve globale est `proofs/binary_four_round_global.md`, relue dans
`proofs/binary_four_round_global_review.md`. FB impose les marges q/q+1
sur tous les concurrents ; FL exclut les couches extérieures pour q>=4
par concavité quantitative. Trois témoins rationnels explicites excluent
les petits q=1,2,3. La construction traite ensuite les deux formes de
triples, exclut strictement les triples égaux et le paramètre A_{23}>0,
puis calcule la valeur et toutes les orbites. Aucune de ces étapes
universelles ne dépend d'une énumération finie.

En complément, `experiments/round14_search/certificate.json` et son
vérificateur exact `experiments/round14_search/certify.py` classent
n=9 et n=11 : 799 types équilibrés, 794 exclusions, respectivement
deux et trois orbites optimales. La couverture de 9 033 664 tenseurs
utilise le quotient et une borne analytique sur les autres marges ;
ces tenseurs ne sont pas tous énumérés individuellement. Les 68 essais
d'arrondi échoués restent archivés. Les égalités entre gagnants sont
analytiques, et non déduites des valeurs flottantes.

Les 19 modèles de `experiments/round14_models/certificate.json` comportent
152 noyaux et 675 produits de mots constants exacts, avec écarts de
succès inférieurs à 2^−96. Le vérificateur séparé
`certificates/binary_four_round_models.py` contrôle les racines admissibles,
poids, probabilités, transitions et bornes de Rayleigh. La garantie sur
toutes les préparations et politiques utilise la preuve analytique ;
les lois complètes et tous les arbres de politiques ne sont pas énumérés.
Les trois petits témoins sont aussi reproduits dans
`experiments/round14_small/derivation.json`, avec les essais conservés.
Les 230 tests globaux passent, dont 30 nouveaux ; toutes les reproductions
exactes passent aussi, en 122,806 s au total. Le journal est conservé dans
`reports/round14_validation.log`.

L'audit primaire `literature/round14.md` attribue la stabilité AM–GM
à Aldaz et distingue les transformations spectrales conditionnelles
connues de ce minimum entier. Il n'établit ni priorité ni importance
scientifique majeure. Aucune formalisation compilée n'est annoncée.
Le résultat ferme m2,T4 ; il ne résout pas les autres horizons ni toutes
les classes obstructives de la relaxation GH.

## Quinzième boucle : structure entière éventuelle à mémoire et horizon fixés

La cible générale progresse désormais au-delà des seuls cas d'atteinte
de GH. Pour CHAQUE m>=2,T>=2 et 0<r<m fixés, il existe un seuil Q tel
que, pour chaque entier q>=Q et n=mq+r, TOUS les tenseurs entiers
minimisant la norme multilinéaire lT ont leurs marges q/q+1 dans chaque
mode. Après orientation des r états hauts, leur support se trouve dans
les deux couches k,k+1, avec

    l=m−r, k=floor(Tr/m), b=Tr(q+1)−k(mq+r), a=n−b.

Leurs masses de couches valent a,b. Le seuil est éventuel, sans valeur
minimale calculée ni uniformité en m ou T. Le résultat n'affirme pas
que les mêmes conclusions valent pour tous les petits q. Si m divise Tr,
la masse supérieure b=r(T−k) reste constante ; ce cas est inclus.

La construction EC fournit explicitement, indépendamment des minimiseurs,
un tenseur entier à ces marges et ce support, à distance bornée du témoin
réel symétrique GH, et d'excès de norme au plus C/q^3. Ses constantes
dépendent seulement de m,T,r et sont données dans
`proofs/eventual_layer_construction.md`. Les planchers de couches
complètes sont complétés par des fenêtres cycliques dont le compteur
continue entre les couches. La courbure d'ordre q et le gradient
résiduel d'ordre 1/q donnent l'excès annoncé. Le cas T=2,r=m/2, où
la couche dominante est déconnectée, atteint GH exactement.

La preuve `proofs/eventual_integer_structure.md` impose ensuite la
structure à TOUS les minimiseurs : les écarts entiers des marges sont
bornés, les lissages possibles forment un ensemble fini, Jensen exclut
les colonnes mélangeant les deux niveaux, la sécante exclut les cellules
extérieures, puis une perturbation intérieure exclut les mauvais degrés
individuels. Aucun équilibre, support central ou connexité n'est supposé
au départ. Les preuves et constantes ont des relectures distinctes dans
`proofs/eventual_layer_independent_notes.md` et
`proofs/eventual_layer_counterexamples.md` ; aucune formalisation
compilée n'est annoncée.

En outre, chaque degré de couche d'un minimiseur diffère d'au plus une
constante de son degré GH. Les profils CENTRES appartiennent donc à un
ensemble fini indépendant de q, par le corollaire EL.1. Cela ne borne
pas le nombre de tenseurs réalisant un profil et ne classe pas les
minimiseurs internes aux deux couches. En posant p=r/m,
beta=Tp−floor(Tp), g=Tp(1−p), V=T^2p(1−p)−beta(1−beta)>0, on obtient

    M_q=min_entier nu(A)=q+r/m+g^2/(2Vq)+O(q^(-2)),
    0<=M_q−lambda_q<=C/q^3,

où lambda_q est le minimum relâché GH. La constante exacte de l'écart
entier dans les classes obstructives n'est pas déterminée par ces bornes.

Le contrat opérationnel reste UN encodeur et UN transducteur communs
à TOUTES les préparations et politiques adaptatives : action avant
observation, interface i+u modulo n, m états persistants comptés avant
et après émission, temps externe, aucune mémoire ou graine persistante
extérieure. Pour le succès robuste optimal s_q=M_q^(-T), ES.4 donne

    0<=lambda_q^(-T)−s_q=O(q^(-(T+4))),
    0<=1−s_q/lambda_q^(-T)=O(q^(-4)).

Ces garanties concernent les probabilités optimisées ; elles ne sont
pas promises à des poids rationnels arbitraires dans les mêmes blocs.
Des approximants rationnels s'approchent du succès réel pour chaque q.
L'erreur TV minimax du transcript complet demeure 1−s_q.

Le constructeur `experiments/round15_construction/build.py` archive
26 modèles comprimés, 954 cellules, 52 482 labels représentés et
718 lignes résiduelles. Les fichiers se trouvent dans
`experiments/round15_construction/archive/` ; la reproduction du
constructeur est consignée dans `experiments/round15_construction/reproduction.json`.
Le vérificateur séparé `certificates/eventual_layer_models.py` contrôle
les 26 modèles et 278 noyaux ; les 26 tests ciblés passent. La reproduction
indépendante `experiments/round15/reproduce.py` conserve les octets des
certificats et protège treize sources et archives par SHA256.
La validation globale passe aussi : 256 tests en 49,629 s, puis toutes
les reproductions exactes ; total 120,927 s, journal
`reports/round15_validation.log`.
Ces instances finies ne remplacent pas les preuves asymptotiques ;
leurs poids fixés ne sont pas assimilés à la norme optimisée d'EC.

L'audit primaire `literature/round15.md` attribue la relaxation matricielle
à Ben-Shimon–Eisner–Hoory, la proximité bornée sous faisabilité entière
à Cook–Gerards–Schrijver–Tardos et le défaut AM–GM à Aldaz. Aucun passage
lu ne couvre directement la structure entière éventuelle pour T>=3 ;
cette recherche bornée ne prouve ni nouveauté ni importance majeure.
Restent ouverts la structure pour tous les q, l'optimum exact dans
les classes obstructives générales et la classification à l'intérieur
des couches. Un horizon croissant avec q sort des quantificateurs :
EL fournit un exemple qui invalide l'extension uniforme du plancher
et du coût de cellule extérieure.

## Seizième boucle : coefficient entier par classe arithmétique

Le théorème IG de `proofs/integer_gap_limit.md` détermine désormais
une caractérisation variationnelle du coefficient laissé ouvert par
les bornes de la boucle quinze. Fixer m,T>=2 et 0<r<m, puis faire
croître q avec n=mq+r. Il existe une période explicite suffisante P0
telle que, pour CHAQUE classe s modulo P0,

    lim_(q→infini, q≡s mod P0) q^3(M_q−lambda_q)=C_s.

Cette limite par classe n'affirme pas l'existence d'une limite unique
sur tous les entiers q. La période rend entier le tenseur B0 uniforme
sur les couches dominantes, normalisé avec marges1 ; elle n'est pas
annoncée minimale. La démonstration est analytique et s'appuie sur
EC, ES et EL, sans utiliser les certificats finis comme prémisses.

Après orientation des états bas/hauts, soit D_s une liste finie de
profils de degrés de couche centrés delta, bornés explicitement et
possédant une graine entière réalisable dans la classe s. Soit P le
polytope des tenseurs limites B>=0 dont les degrés de CHAQUE couche
sont les coefficients de q des degrés GH. Ses marges totales valent1.
En posant U={x: somme des coordonnées nulle dans chaque mode},

    x^t L_B x=sum_e B_e sum_(v<w dans e)(x_v−x_w)^2,
    c=lim q(z_q−1)>0,
    Phi(B,delta)=sup_(x dans U){−c delta·x/T−m x^t L_B x/(2T^2)},
    C_s=min_(delta dans D_s) min_(B dans P) Phi(B,delta).

Le minimum en B est atteint pour cette valeur étendue. Phi vaut
`c^2 delta^t(L_B|U)^dagger delta/(2m)` lorsque delta annule le
noyau tangent, et +infini sinon. Les limites B peuvent être
déconnectées. La preuve utilise un liminf universel, l'égalité locale
sur les supports connectés, puis une régularisation dense pour le
limsup. Une graine et les incréments entiers réalisent le même
profil sur TOUTE la classe, sans hypothèse de saturation d'un
semi-groupe ni arrondi implicite des marges.

Dans une classe où les divisibilités GH sont satisfaites, C_s=0 et
le relaxé est atteint exactement. Dans chaque autre classe,
0<C_s<infini et M_q−lambda_q est équivalent à C_s/q^3. Le cas
T=2,r=m/2 est exactement GH pour tout q ; il ne requiert pas la
connexité du support dominant. La liste de profils est finie ;
ni son énumération rapide ni celle des tenseurs ne sont promises.

Trois valeurs explicites sont établies dans
`proofs/integer_gap_variational_counterexamples.md` :

| Paramètres | Limite de q^3(M_q−lambda_q) |
| --- | --- |
| m=2,T=3,r=1 | 9/320 si q≡0 ou2 modulo3 ; 0 si q≡1 |
| m=2,T=4,r=1 | 1/128 sur tous les q |
| m=3,T=3,r=1 | 1/81 sur tous les q |

Les deux premières utilisent les classifications binaires antérieures.
La troisième emploie les21 possibilités de la couche supérieure de
masse2, un minorant universel, une graine explicite et IG. Son
réalisateur quadratique est déconnecté ; la régularisation donne
l'infimum asymptotique sans supposer une égalité locale sur cette face.
Cette constante ne détermine pas M_q exactement à q fini.

Un renforcement ferme maintenant TOUS les paramètres commensurables
`m|Tr`. Le théorème CG de `proofs/commensurate_integer_gap.md`,
relu dans `proofs/commensurate_integer_gap_review.md`, pose

    k=Tr/m, rho=k(T−k−1)/T, D=floor(rho), f=rho−D,
    C=f(1−f)/(2T^2).

Alors, à m,T,r fixés,

    lim_(q→infini) q^3(M_q−lambda_q)=C

sur TOUS les entiers q. La constante dépend seulement de T et k,
donc pas de m lorsque r/m=k/T reste fixé. Si f=0, GH est atteint
exactement dans le régime stabilisé q>=D+1. Si f>0, C est strictement
positif. Aucune égalité supplémentaire pour les petits q avant
stabilisation n'est affirmée.

La preuve construit un profil minimal delta de valeurs f et f−1,
puis un tenseur dominant entier B à marges1 dont chaque cellule a
simultanément k indices hauts et Tf indices négatifs. Des décalages
cycliques et une correction de parité donnent les intersections
nécessaires aux degrés de chaque couche. Des fenêtres de colonnes
réalisent une graine exacte à q0=D+1. L'identité L_B delta=T delta
atteint la borne quadratique ; une régularisation connexe et
l'incrément B entier fournissent ensuite la récupération pour tous q.
La suite sans régularisation n'est pas supposée atteindre C.

Avec le même contrat robuste — un encodeur et un transducteur pour
toutes préparations et politiques adaptatives, action avant observation,
m états persistants, temps externe et aucune graine persistante
extérieure — le succès optimisé s_q=M_q^(-T) satisfait

    q^4(1−s_q/lambda_q^(-T))→f(1−f)/(2T),
    q^(T+4)(lambda_q^(-T)−s_q)→f(1−f)/(2T).

Ces conclusions utilisent les probabilités optimisées ; elles ne
garantissent ni l'atteinte rationnelle générale ni la même précision
pour des poids arbitraires. La formule donne le coefficient principal,
sans classifier les optima finis ni calculer M_q exactement à q fixé.

Trois contre-exemples délimitent la méthode. Un profil borné dans les
bonnes couches peut avoir Phi=+infini ; une limite déconnectée peut
avoir Phi=27/640 alors que la vraie constante de la famille vaut
27/320 ; un vecteur du bon réseau et de sommes tangentes nulles peut
n'avoir aucune réalisation entière. La faisabilité par graine, la
condition d'image et le traitement des faces ne sont donc pas facultatifs.
Les détails figurent aussi dans
`proofs/integer_gap_variational_construction.md`. La revue distincte
`proofs/integer_gap_limit_review.md` consigne les versions et les
vérifications des constantes, quantificateurs et récupérations.

Le contrat opérationnel reste inchangé : UN encodeur et UN transducteur
pour TOUTES les préparations et politiques adaptatives, action avant
observation, m états persistants avant et après émission, temps externe,
sans graine persistante extérieure. Pour le succès optimisé
s_q=M_q^(-T), chaque classe obstructive vérifie

    q^4(1−s_q/lambda_q^(-T))→T C_s,
    q^(T+4)(lambda_q^(-T)−s_q)→T C_s.

Les approximants rationnels n'impliquent pas l'atteinte rationnelle
générale des probabilités optimales. Leurs poids arbitraires ne sont
pas assimilés au succès optimisé.

L'archive `experiments/round16_counterexamples/certificate.json`
contient trois contrôles quadratiques principaux, deux contrôles
finis de frontière, un contrôle divergent et les21 configurations
ternaires. `certificates/integer_gap_limits.py` est le vérificateur
rationnel distinct ; ses 25 tests ciblés passent. Ces identités finies
ne constituent pas une preuve autonome
de l'optimalité asymptotique ou de l'optimalité spectrale à q fini.

L'archive commensurable
`experiments/round16_commensurate/archive/certificate.json` ajoute
20 cas couvrant quatre branches : 3 cas exacts f=0, 8 cas M impair,
3 cas M pair avec tau pair et 6 cas M pair avec tau impair.
Ici M=m/gcd(m,r) et tau=Mf.
Elle comporte 103 cellules dominantes, 170 cellules de graines
représentant 170 labels, et 556 sommets. Le vérificateur distinct
`certificates/commensurate_gap.py` a validé ces objets exactement ;
les 28 tests de `tests/test_commensurate_gap.py` passent. Le manifeste
`experiments/round16_commensurate/archive/manifest.json` et
`experiments/round16_commensurate/RESULTS.md` conservent paramètres
et empreintes. Ces certificats combinatoires ne contiennent pas de
noyaux optimisés et ne remplacent pas la preuve universelle CG ou
sa régularisation des limites déconnectées.

La boucle ajoute donc 53 tests ciblés validés (25+28). La validation
globale a réussi : 309 tests en 49,493 secondes, puis toutes les
reproductions exactes, pour un total de 119,033 secondes consigné
dans `reports/round16_validation.log`. La reproduction de la boucle
est conservée dans `experiments/round16/reproduction.json`, avec
certificats régénérés aux octets identiques et manifestes identiques
hors durées. `experiments/round16/RESULTS.md` et
`reports/round16_review.md` réunissent les résultats et les relectures.
Ces vérifications exactes portent sur les objets finis archivés ;
les conclusions universelles IG et CG reposent sur leurs preuves
analytiques relues, sans formalisation compilée.

L'audit `literature/round16.md` attribue la faisabilité périodique aux
ensembles semi-linéaires de Ginsburg–Spanier et le programme continu
à la c-optimalité contrainte de Sagnol, y compris les matrices
singulières sous condition d'image. L'énergie inverse et son
optimisation conique sont des outils connus. L'identification à la
limite entière a une preuve interne relue ; le corpus primaire borné
ne tranche ni sa nouveauté ni son importance majeure. Aucune
formalisation compilée n'est annoncée. Restent ouverts les valeurs
entières exactes générales à q fini, leur classification interne et
le calcul explicite de C_s pour les paramètres non commensurables généraux.


## Dix-septième boucle : tous les coefficients binaires deviennent explicites

Pour m=2,T=2k+1>=3 fixé,n=2q+1, BO calcule le minimum variationnel IG
sur chaque classe q modulo T. Avec c=T/(T²−1), theta={k(q−k)/T},
v=Ttheta(1−theta) et tau={ktheta}, sa valeur est

    C=c²v/[2(T−4tau(1−tau)/v)] si theta>0 ; C=0 sinon.

La classe exacte est q≡k modulo T, dès q>=k+1. La limite est prise
sur toute la classe, pas sur une sous-suite supplémentaire. Les profils
non minimaux ont norme au moins2 de plus dans les coordonnées hautes ;
un minorant uniforme les exclut strictement. Les profils minimaux ont
s=Ttheta degrés hauts arrondis au plafond et les autres au plancher.
Ces arrondis s'imposent à tous les minimiseurs pour q assez grand.

La construction répartit les k-sous-ensembles selon leur nombre J
d'indices dans les s modes marqués. Le choix des deux entiers voisins
de ktheta minimise Var(J), et la symétrie interne assure l'équation
propre L_B delta=(T−4tau(1−tau)/v)delta. Une graine entière par classe,
un incrément de période T et la régularisation d'IG donnent le limsup.
Le liminf vaut sans hypothèse de symétrie ou de connexité des concurrents.

La variance minimale n'est pas suffisante à elle seule : un échange
T5 de quatre paires conserve les marges et la loi de J mais détruit
l'équation propre. Son énergie exacte3844575/658224704 est strictement
supérieure à25/4288. L'équation inverse est certifiée rationnellement.

Avec CG, le coefficient est explicite à deux états pour chaque T fixé :
C=0 si T≡2 modulo4, C=1/(8T²) si T≡0 modulo4, et la formule BO si T
est impair. Pour n pair, GH est exactement atteint. Pour le succès
optimisé, les coefficients de déficit relatif à l'échelle q⁴ et absolu
à l'échelle q^(T+4) sont TC. Le contrat E,Q communs à toutes préparations
et politiques adaptatives, action avant observation, deux états
persistants, temps externe et absence de graine extérieure est inchangé.
Ni l'optimum fini général ni une uniformité en horizon croissant ne suivent.

Preuve : `proofs/binary_odd_gap.md`. Relecture par le même agent,
`reports/round17_review.md`. L'audit `literature/round17.md` reconnaît
les sous-problèmes continus et les lois minimales connus ; aucune
priorité ou importance majeure n'est établie, aucune compilation formelle.
Les 24 témoins de `experiments/round17/archive/certificate.json` et le
contre-exemple `experiments/round17/archive/counterexample.json` ont un
vérificateur distinct `certificates/binary_odd_gap.py`. Les 21 tests ciblés
passent ; la reproduction `experiments/round17/reproduction.json` donne
des octets identiques. La validation globale passe : 330 tests en51,752s,
puis toutes les reproductions, total122,098s ; journal
`reports/round17_validation.log`.


## Jalon de la boucle 20 — covariance forcée à mémoire arbitrairement grande

FC et FX répondent à la recherche d'une obstruction structurelle : T=3,
m=2r+1 avec r pair, classe q≡1+3r/2 modulo3r(r+1)/gcd(r+2,6). Un sommet
marqué interdit l'égalité scalaire alors que la face de variance minimale
est réalisable. Pour r>=4, FX calcule la constante optimale par un témoin
rationnel et un dual global ; r=2 relève de VO. Graines et récupération IG
sont explicites. La formule et la portée exactes sont dans
proofs/forced_covariance_exact.md ; le registre FCL-092 à095 sépare preuve,
certificat universel d'identités et de signes, et contrôles finis.

Nouvelle cible : déterminer quand le minimum de l'énergie inverse reste
sur la face de variance minimale et quand il doit la quitter. La famille
FX démontre le premier comportement malgré l'échec de l'équation propre ;
ne pas en déduire un principe universel. La nouveauté et la portée majeure
restent ouvertes après l'audit primaire round20.


## Jalon de la boucle 21 — profils entiers explicites

CP supprime le quantificateur existentiel de graine dans IG : les degrés
entiers dans leurs bornes, les sommes centrées par mode et le total haut
caractérisent la faisabilité. Le seuil explicite assure toutes les grandes
valeurs de q compatibles. La période suffisante devient P_deg des degrés ;
les restrictions persistantes u=0 ou1 sont essentielles, notamment h=0.
Preuve constructive dans proofs/variance_escape.md, outil attribué à Gale1957.

VP démontre une sortie stricte de face pour des profils contraints non
minimaux et la classe complètement dans une famille à trois états/deux tours.
Il ne change pas la constante globale (profil nul réalisable). La question
au profil minimal reste ouverte après les recherches bornées de cette boucle.
Exploiter désormais CP pour explorer ou exclure structurellement cette sortie,
sans confondre la face arithmétique AC avec la vraie face minimale du polytope.


## Boucle22 — conséquence uniforme à horizon fixé

Sous le même contrat IG, BR restreint les profils optimaux aux degrés
équilibrés dans chaque bloc mode/type. FA en déduit un programme de taille
bornée par T seul pour chaque profil. Toutes les constantes asymptotiques
sont algébriques de degré borné indépendamment de m,r,s. La recherche entière
résiduelle a taille polynomiale en m numérique à T fixé ; un algorithme exact
théorique suit par élimination réelle classique. Aucun moteur QE exécuté.

Questions désormais séparées : rationalité générale ou exemple irrationnel ;
complexité pratique de la compression ; principe éventuel de face minimale ;
audit de nouveauté dans les optimisations multisymétriques. MF ferme un seul
profil par circuits linéairement factorisés et donne une rationalité sous
hypothèses explicites. Les preuves BR,FA,MF sont relues, les contrôles exacts
finis ne sont pas une formalisation compilée. Nouveauté et percée restent
non établies. Références et limites dans literature/round22.md.


## Vingt-troisième boucle : rationalité à deux tours et supports minimaux

La preuve TR traite tous les profils CP éventuellement réalisables à T=2.
Un bloc de charges est forcé nul ; le problème restant devient un transport
bistochastique puis un programme quadratique strictement convexe sur deux
suites triées. L’énergie optimale et un témoin sont rationnels ; la valeur
est quadratique rationnelle par morceaux. Ce résultat décrit les profils
fixés, au-delà des seules constantes globales à deux tours déjà calculées.

AO précise l’obstacle pour T>=3 : chaque support optimal doit manquer
d’échanges parallélogrammes pour permettre une valeur irrationnelle. Le
critère s’applique à la face minimale du véritable optimum. Un certificat
m8,T3,r3 force effectivement un optimum au bord de la face de variance ;
une base factorisée de la grande face ne suffit donc pas à elle seule.
Aucun exemple irrationnel ni théorème général de rationalité n’est établi.

Les outils de réarrangement, QP paramétrique et réduction multisymétrique
sont audités dans literature/round23.md. La nouveauté de l’application
spécifique à IG et son importance restent ouvertes. Contrat causal,
quantificateurs et toutes les mémoires sont inchangés.

Le complément SQ travaille modulo les directions de moments invisibles ;
la factorisation récursive exclut aussi les trois supports candidats du lot.
MS calcule tous les profils à même triplet bas centré pour m4T3r1q2mod3,
et OP décrit exactement le trapèze des optima comprimés du cas m8T3r3.
Les profils asymétriques et les sous-faces non certifiées restent ouverts.


## Boucle24 — la rationalité des profils généraux est réfutée

IP construit m4,T3,r1,q2mod3, charges basses(−10,0,10),(−11,0,11),
(−14,0,14), hautes nulles, réalisables pour q≥44. Le minimum d’énergie
sur toutes les54cellules centrales a degré4 sur Q. Son unique couplage
optimal a18cellules positives et ne peut être entièrement rationnel.
La preuve algébrique et les54inégalités sont vérifiées indépendamment ;
un témoin rationnel approche l’énergie à moins de2^−100 avec dual global.

TR à deux tours et IP à trois tours séparent donc la rationalité de tous
les profils. Cette réponse ne tranche pas la rationalité des constantes
IG : le profil IP est non minimal, avec constante globale0 dans sa classe.
Cible suivante : profils équilibrés BR, puis comparaison exacte de leurs
énergies sur toutes les répartitions modales admissibles. Six essais
équilibrés rationnels ne fondent aucun théorème général. Priorité historique,
importance majeure et formalisation compilée ne sont pas établies.


La même construction est désormais certifiée avec amplitudes4,5,6 et
seuilCPq20 : E≈52.4033740715007, degré4, primal unique. Les deuxexemples
restent des profils non minimaux. RT–K, proposé par Claude puis précisé,
démontre la rationalité lorsque dim(U^G)≤2, ou dim3avecunmodfixé, sous
positivité d'une référenceB0 surU. Cela délimite une classe structurelle
à éviter pour chercher une irrationalité globale. Les outils minimax et
coniques sont attribués ; aucune priorité historique n'est établie.


## Boucle25 — réduction du domaine global

UR borne tous les profils optimaux pour T≥3 par N≤TE0≤(T−1)N0/(T−2).
Le spectre exact du couplage uniforme B0 donne E0=min_delta E(B0,delta).
Avec BR, O_T(m^(T−1)) profils suffisent à FA. Aucun moteur QE exécuté.
BP résout deux minima globaux supplémentaires (m11T3r4q29/39mod42 et
m12T3r5q2mod35) et exclut tous les18anciens candidats comme sources
d'irrationalité globale ; douze énergies fixées restent ouvertes.
SE donne une famille infinie non commensurable d'égalité à la borne de norme
par produit de sous-ensembles uniformes. L'égalité exige, si h>0,
fL=fH=f et Tf entier ; la suffisance générale de ces seules conditions reste
ouverte. Ne pas en déduire qu'une irrationalité globale exigerait fL≠fH.
L'audit rapproche SE de la mixabilité de Bernoulli connue. Nouveauté et
importance majeure restent non établies. Cible : structure globale sous
contraintes conjointes de couches, au-delà de profils fixés non compétitifs.


## Boucle26 — égalité globale complètement caractérisée sous h>0

EF résout la réciproque laissée ouverte en boucle25 : C_s=Lambda équivaut
à fL=fH=f et Tf entier. La valeur est c_IG²f(1−f)/2. Le cas rf non entier
utilise deux groupes de modes ; PG caractérise exactement leurs tables à
huit comptes par deux coupes de parité, et EF prouve que les coupes passent
pour tous les paramètres IG concernés. Un témoin rationnel existe, avec
récupération CP/IG. Les preuves analytiques sont relues ; les certificats
finis et découvertes arithmétiques restent séparés.

La suffisance n’était pas prouvée par SE seul ; la présente boucle la
fournit. Deux Farkas montrent que tous les profils minimaux ne sont pas
optimaux. Les classes où fL≠fH ou Tf n’est pas entier sont strictement
au-dessus de la borne de norme ; leur rationalité globale n’est pas décidée.
La borne AC peut être plus forte : aucune classification générale de son
égalité n’est annoncée. Aucun optimum général à q fini ni nouveauté
historique établie ; audit primaire literature/round26.md. Contrat causal,
quantificateurs et mémoires inchangés. Cible suivante : structure et
rationalité des classes strictes au sein du rayon universel UR.


## Boucle27 — classes strictes et profils échangeables

AF : pour les degrés IG, fL=fH implique automatiquement Tf entier ; avec
EF/CG, l'égalité globale à Lambda est exactement fL=fH. GN : T≥3,N0>0
implique TN0>2D, donc g(N)=N²/(TN−D) croît sur N≥N0. Un témoin sous
g(N0+2) exclut tous les profils non minimaux et impose éventuellement les
degrés voisins à tous les optima entiers, avec seuil seulement existentiel.
GM-ext : k0 ou T−1 donne exactement énergie globale g(N0), tous minimiseurs
à N0. La classe m14T3r5q31mod135 a énergie globale71407/18176.

EP : tout profil rationnel identique dans les modes, à deux charges par type
de moyenne nulle, admet énergie, potentiel et couplage optimaux rationnels,
pour tout horizon hors exception B0 traitée séparément. Réduction en O(T²)
quadratiques planes et O(T^8)opérations rationnelles pour la valeur. Ceci
porte sur un profil fixé, sans prouver son optimalité globale sur les profils.
TP : à T3, projection aux moyennes de blocs donne F≥W/(2+alpha) et exclut
les profils constants par bloc de norme>N0. Un contre-exemple orbitope
réfute une réduction par seules permutations et convexité. Suffisance globale
N0, profils asymétriques et rationalité globale restent ouverts. Pas de
formalisation compilée ni de nouveauté établie ; registre FCL131–137.


## Boucle28 — un seul profil global, dimension uniforme

PB établit pour tous les paramètres IG qu'un profil optimal peut être choisi
à normeN0, avec j_t dans {floor(rfH),ceil(rfH)} et somme TrfH ; les comptes bas
sont K−j_t, K=lfL+rfH. L'optimalité vaut contre TOUS les profils CP, sans
hypothèse rfH entier. MB étend l'énergie aux populations rationnelles et donne
la convexité ; équilibrage modal, dilation, BR puis quotient entier réalisent
la comparaison. Ce n'est pas un mélange direct de vecteurs binaires.

RP donne la rationalité globale dès rfH entier grâce à EP. UD comprime PB
en deux groupes de modes et quatre catégories : au plus24variables réelles,
O(T^5)contraintes quadratiques. BPR14.16 donne un degré algébrique borné par
une constante absolue et un algorithme exact théorique polynomial en T numérique
et les bits des autres paramètres. Aucun moteur QE exécuté. AM donne une
pénalité de déséquilibre sur les seuls profils minimaux ; deux classes m15/m33
ont une unique orbite de profil global optimal. Couplages non classifiés.

La suffisance de N0, auparavant ouverte, est ainsi résolue analytiquement.
La cible est désormais la rationalité du profil canonique quand rfH n'est
pas entier, ses faces optimales, l'exploitation effective de UD et la priorité
historique de PB. Les textes proches sur symétrie et optimalité des plans
exacts restent à auditer intégralement. Preuves relues et certificats exacts
ne constituent pas une formalisation compilée. Nouveauté et portée majeure
externes restent non établies ; contrat causal et mémoires inchangés.


## Boucle29 — témoin global de support constant

CS complète PB/UD : une direction propre commune zL=−r,zH=m−r retire une
variable du potentiel, laissant au plus5dimensions. Chaque couche possède
au plus6marges indépendantes : formulation globale à17variables réelles.
À potentiel optimal fixé, marges et stationnarité sont linéaires dans les
poids. Sur les orbites LP tendues, la complémentarité retire une équation :
il existe un optimum sur16orbites au plus, indépendamment de m et T.

Les points d’échantillonnage BPR et une base linéaire fournissent un témoin
dans un corps algébrique de degré absolument borné. Des témoins rationnels
sur le même support approchent arbitrairement l’optimum ; le noyau PSD est
constant tant que les poids restent positifs. Cela ne prouve pas la rationalité
exacte. Aucun moteur QE ni formalisation compilée. Le nombre d’orbites ne
borne ni les cellules étiquetées ni la mémoire physique. Contrat IG inchangé.

NX donne une classe rationnelle T3k1 avec huit catégories positives : si
rhoA+alphaS+min(1,2alphaA)≤1 et alphaA+rhoS+min(1,2rhoA)≤1,
la valeur et un couplage optimaux sont rationnels. Exemple m13r6q26mod63.
Les contrastes communs entre groupes sont en revanche réfutés par l'optimum
exact m14r5q93mod135, E55473/20123 ; différence57/40246 dans chaque type.
Une arête de transport exposée porte une quadrique irréductible de rang4,
sans prouver que l'optimum global se situe dessus. La cible restante est la
rationalité hors NX, au-delà des supports conditionnellement factorisables,
et l'audit complet de l'antériorité PB/CS.


## Boucle30 — la dépendance en T numérique est supprimée pour la valeur

BX établit un algorithme théorique polynomial dans la longueur binaire
complète des paramètres pour E_IG et C_IG, en représentation algébrique
exacte. L'oracle de séparation est une quadratique convexe en huit comptes
entiers ; KP puis GLS donnent une approximation binaire garantie. La hauteur
des polynômes de valeur, contrairement à la taille de la formule QE, est
indépendante du nombre de contraintes. BPR et KLL ferment la reconstruction.
Aucun algorithme générique de cette chaîne n'est exécuté dans les contrôles.
La rationalité est décidable instance par instance, pas résolue universellement.

La question de localisation sur V reste ouverte. Claude donne un critère
conditionnel de bases tendues et une condition suffisante d'échange améliorant,
sous inversibilité et signe des contrastes ; ni l'absence d'échange à deux
cellules ni la convexité scalaire ne suffisent à prouver la localisation.
L'antériorité précise de PB/BX reste à déterminer. Aucun changement du contrat
causal, des préparations, des quantificateurs ou des mémoires physiques.

CM réduit en outre les variations des faces centrales monotones à une
quadrique de rang≤4. Si un optimum global est central, la monotonie MC
s'applique et sa valeur est de degré≤6. Pour le problème restreint seul,
la monotonie doit être supposée. Une arête centrale irréductible appartient
réellement à la face de transport active d'un optimum global rationnel :
il faut donc traiter les restrictions rationnelles, pas ignorer ces arêtes.


## Boucle31 en cours — correction de la cible de localisation

VF.3 établit que V peut être vide même au profil canonique PB : famille
l impair≥3, l≠1mod3, r=l+1, classes CRT explicites. La localisation
canonique universelle est donc fausse. VF.1 classe la faisabilité T3k1 ;
VF.2 la garantit quand les quatre catégories du groupe A répété sont
présentes. Reste à déterminer la localisation énergétique dans ce régime,
et la rationalité globale avec ou sans faisabilité de V. Les propositions
conditionnelles L31/Y de Claude ne sont pas encore validées. Ni nouveauté
historique, ni portée majeure, ni formalisation compilée établies.

VF.4 : même les deux moyennes centrales ne suffisent pas ; m8r5q19mod45
a V vide dans les deux couches. L'hypothèse de catégories présentes est
essentielle. Les catégories nulles ne sont pas couvertes par NX.

SA résout une famille avec V vide : lorsque T−1 modes identiques sont
constants par type, les marges déterminent l'unique couplage invariant B0.
Pour fL1/(Tl),fH1−1/(Tr) en vraie classe IG, PB donne donc une formule
globale explicite à tout T≥3 admissible. Famille CRT infinie T3,r=l+2.
Preuve relue intégralement ; nouveauté et rationalité universelle ouvertes.


## Boucle32 — rationalité et horizons impairs

Basee7e0e24, jalon31 achevé et commité. RC.1 renforce RT par la densité
dans la région active : potentiel rationnel et polytope rationnel de TOUS
les couplages optimaux. RC.2 couvre T−1 modes répétés à≤3catégories et
un singleton, sans supposer V réalisable. Application PB T3k1 : une
irrationalité éventuelle exige quatre catégories A et V réalisable.
Sous≤4catégories S, CS fournit un optimum rationnel sur≤13orbites.
Claude Opus5.5High a validé A/B en397,529s sur1800, un seul appel ;
normalisation E/C explicitée dans son évaluation. Registre169–170.

OH exclut les fractions extrêmes SA aux horizons pairs et construit
une infinité de mémoires à CHAQUE horizon impair≥3. Preuve CRT relue
par Sol6.1Max ; dix contrôles rationnels jusqu'àT101. Registre171.
RC : trois contrôles et34directions nulles, huit altérations rejetées ;
OH : six altérations rejetées. Preuves universelles séparées des tests.
ID relu intégralement : s=4+3n,m8s,r5s,q19mod45, E=41s/64 et
C=83025/16777216. Dual strict hors V, potentiel unique ; amélioration
stricte sur le clone SA à même norme. Direction affine positive explicite,
20mutations rejetées. Registre172. Validation intégrale PASS :415tests en48,083s, toutes
les reproductions exactes, total225,81s. Lot32 :51empreintes,34mutations
rejetées, certificats régénérés aux octets identiques. Nouveauté historique et portée majeure
restent non établies. Objectif actif ; aucune formalisation compilée.


## Boucle33 — intervalles de covariance et ordre global réfuté en construction

Basee50e42e propre. CI.1–5 relus intégralement par Sol : critère exact
nécessaire d'atteinte AC pour tous les profils minimaux, suffisant globalement
si rfH est entier. Couplage rationnel explicite≤8orbites. Par dilation,
le test est invariant ; les multiples de denom(rfH)|T sont classifiés.
Vingt contrôles rationnels par énumération indépendante des sommets,
treize altérations rejetées. Registre173–174. Nouveau certificat Sol en
préparation : m28T3r10q93mod135, x−u=z−w=627/901876>0 ; réfutation
prédite analytiquement puis vérifiée par constructeur primal/dual exact.
Le checker indépendant et la preuve finale sont en cours. Le régime est
rare, μ1=86/135,μ2=97/135 ; ceci ne tranche pas l'ordre central conditionnel.
Claude examine localisation et rationalité conditionnelle, un appel1800s.
OV (rationalité des faces extérieures sous localisation) en revue. Pas de
nouveauté historique ni portée majeure établie ; objectif actif.


### Jalon33 : COX et OV validés, réduction complète en revue

COX gelé et relu : vrai optimum global m28T3r10q93mod135 avec
x−u=z−w=627/901876>0. E2486187/450938 ; dual unique,28inégalités,
13orbites positives,15120cellules,84sommets connexes,20altérations rejetées.
Le régime rare ne tranche pas l'ordre central. OV relu : sous localisation
globale sur deux faces extérieures, rationalité sans ordre faible ;
40identités coefficientielles et deux facteurs incorrects rejetés. FCL175–176.
CI.6 également relu : critère et témoin comprimé de taille binaire polynomiale.

Claude33 achevé une seule fois en827,288s sur1800, modèleOpus5.5High confirmé.
Son comptage103circuits est erroné :115par couche, dont12tétraèdres de parité
omis. Erreur conservée et corrigée. La preuve FD étudie la face COMPLÈTE
et propose un degré global≤6 sans localisation ; elle est encore en revue
et n'est pas une affirmation validée. Vérificateur indépendant confié
au même Sol6.1Max. Nouveauté et portée majeure toujours non établies.


### FD33 : degré global au plus six sans localisation, preuve relue

Sol6.1Max a relu intégralement FD et validé son argument analytique :
les115circuits complets par couche conduisent, après restrictions
rationnelles contenant p*, à une seule variation de rang≤4. Dans le régime
T3k1h>0rfH non entier, E et C_IG ont degré≤6, sans supposer V optimal
ni ordre faible. Le point-selle justifie directement la réduction projetée,
y compris les bords singuliers. Critère suffisant FD.1 de rationalité et
polytope rationnel des optima ; la rationalité universelle reste ouverte.
Registre177–178. Le checker exact complète la classification finie ; il
est distinct de la preuve universelle. Aucun résultat de nouveauté historique,
de formalisation compilée ou de portée majeure externe. Objectif actif.


Validation intégrale33 PASS :415tests en48,673secondes, toutes les
reproductions exactes, code0 et232,626secondes murales. Journal
reports/round33_validation.log. Lot33 :63empreintes,51mutations rejetées,
certificats aux octets identiques. Les172affirmations historiques sont
préservées ; registre désormais178entrées. Objectif majeur actif ;
rationalité universelle, nouveauté historique et portée majeure ouvertes.


## Boucle34 en cours — témoins algébriques et marges des supports durs

Base45cce7c propre vérifiée. Le tour33 est classé progrès : FD/CI/COX/OV
relus,415tests et reproduction complète, commit et patch reconstruisant
1216fichiers. Objectif majeur actif. Claude34 lancé une seule fois,
Opus5.5High, délai1800s, session35397 ; tâche et deux documents autorisés.
Sol6.1Max étudie les marges/expositions des supports durs, sans scan.

Root propose AW : corps commun des témoins de degré≤6, avec traitement
des extrémités singulières par densité rationnelle dans un sous-niveau
quadratique convexe. Proposition en revue, pas encore affirmation validée.
Quatre faisceaux abstraits contrôlés exactement,10mutations rejetées ;
ils ne sont pas des instances IG. Un échec de typage interne Fraction
du checker est conservé avant correction.
Root propose IT : pour m3r,T3,h0k1, témoin canonique compact par une
matrice des modes haut/nonmarqué à marges r, sur au plus neuf types.
Les valeurs E2r/3 et C1/81 étaient déjà prouvées par CG en boucle16 :
aucune nouvelle valeur ni famille résolue ne suit de IT. Sept témoins
rationnels contrôlés avec CP et10mutations. Avec GM/RP/FD/AW, couverture de tous les paramètres T3
proposée ; relecture requise avant inscription au registre.


### Jalon34 — témoins et marges relus

AW relu intégralement par Sol6.1Max : corps commun K de degré≤6 pour
valeur, potentiel et couplage optimaux ; polytope de tous les couplages
optimaux du profil canonique fixé défini sur K. Au minimum intérieur
non constant, [K:Q(E)]≤2 ; les bords singuliers sont traités par densité
dans un sous-niveau convexe. Avec GM/CG/RP, couverture de tous les
paramètres T3. IT est uniquement un témoin canonique compact alternatif
de la valeur CG16 connue. Registre179–180 ; pas de rationalité universelle.

HM relu par root : critères exacts de marges et exposition des deux
tétraèdres durs, avec catégories S absentes traitées. Leur échec simultané
dans les deux couches suffit à la rationalité globale. Une face exposable
n’est pas un point-selle énergétique. Registre181 ; checker indépendant
PASS :16facettes,9motifs,18expositions,252coûts,8contrôles de bord,
20mutations rejetées. Lot Sol gelé à21empreintes.

Claude34 terminé en976,261808672secondes sur1800, un seul appel, modèle
Opus5.5High confirmé. Aucune exclusion universelle ni instance IG
irrationnelle obtenue. Propositions géométriques en audit séparé.
Son exemple abstrait NG est exact après correction de θ≈0,075 en
θ=18−8√5∈(0,111;0,112), contrôlé dans Q(√5), cinq mutations rejetées.
Ce faisceau n’est pas une instance IG. Nouveauté historique et portée
majeure restent non établies ; aucune formalisation compilée.


Contre-revue Claude34 achevée : J et géométrie de la quadrique validés,
mais unicité du potentiel et changements de rang exigent des réserves ;
aucun théorème HD/TR supplémentaire inscrit. Réponse brute conservée avec
assessment.md et sol_review.md. Lot34 gelé :51empreintes,45mutations
rejetées, régénération aux octets identiques. Validation intégrale en cours.


Validation intégrale34 PASS :415tests en48,496secondes et toutes les
reproductions exactes, code0,233,027255935secondes murales. Journaux
reports/round34_validation.log et .json. Lot34 :51empreintes,45mutations
rejetées, certificats régénérés aux octets identiques. Les178affirmations
antérieures sont préservées ; registre désormais181entrées. Objectif
majeur toujours actif : rationalité universelle, priorité historique et
portée majeure externe restent ouvertes.


## Boucle35 en cours — stationnarité des faces dures

Base1097859 propre vérifiée ; jalon34 achevé. Un Sol6.1Max étudie la
branche centrale, un ClaudeOpus5.5High la branche horsV (session62182,
un appel, délai1800secondes). Root propose ST : bornes du singleton
et exclusion énergétique des doubles paires P00/P11 dans une face
strictement dure. Sur P10, absence de liaisons mixtes dans la couche
douce. Preuve en revue, pas encore inscrite au registre. Objectif actif.


### ST35 relu et contrôlé

FCL182 : bornes du singleton par stationnarité et étendue, exclusion
énergétique des doubles paires P00/P11 sur une face strictement dure.
Seule P10 w=x demeure ; aucun circuit mixte doux n'y survit. Si u=z
au potentiel optimal, degré commun≤4, sinon borne≤6. Ne pas confondre
absence de section binaire imposée par la face et impossibilité d'une
valeur quadratique fortuite. Relecture Sol favorable ;16mutations
rejetées et contrôles universels de coefficients. Recherche centrale
et revue Claude toujours en cours, aucune irrationalité IG établie.


### Avancement35 — ST et CH relus

ST.4 ajoute l’orientation K≠Lh des fibres mixtes et les deux seules
différences u=z ou x=u+z. CH donne un critère complet de stationnarité
sur une branche centrale explicitement restreinte, puis l’exclut dans
la famille l3n,r5n,f1/9,g14/15 par positivité Bernstein universelle.
FCL183 enregistré comme preuve relue ; certificat indépendant en gel.
Aucune nouvelle énergie de classe IG, aucune irrationalité globale.

Claude35 a terminé son appel unique en1059,315396013s sur1800. Les
équations EE/EY sont dérivées indépendamment ;288identités de résidus
passent48contrôles rationnels, sans supposer les potentiels optimaux.
SY/EO/P2 sont en contre-revue séparée. La réponse brute n’est pas
automatiquement inscrite comme théorème. Objectif majeur toujours actif.

Conséquences ST.4 relues par Sol : u=z OU x=u+z réduit le rang à3 et
le degré commun à4. Les deux égalités ensemble donnent u=z=x/2 ;
le facteur linéaire dur est rationnel, donc des témoins globaux rationnels
existent. Aucune réalisation de ces égalités n’est supposée.24contrôles
de rang supplémentaires et16mutations root au total passent.

Claude35 relu : SY/EO/P2 validés avec hypothèses explicites ; complément
SY corrigé selon le motif. Cas m8r3q20 rationnel par exclusion des faces
dures, sans nouvelle énergie calculée. HO n’est pas un critère complet
(intervalle de τ incomplet et singularités non traitées). Détails dans
experiments/round35_claude/assessment.md et sol_review.md.

FCL184 inscrit après revue : rationalité globale de m8T3r3q20mod45 par
exclusion énergétique des supports durs ; pas d’énergie explicite nouvelle.


Validation intégrale35 PASS :415tests en48,389s et toutes les
reproductions exactes, code0,232,898786825s murales. Journaux
reports/round35_validation.log et .json. Lot35 :46empreintes,39mutations
rejetées, régénération aux octets identiques.181affirmations antérieures
préservées ; registre184entrées. ClaudeOpus5.5High : un appel1059,315s
sur1800, avec un Sol6.1Max. Aucune irrationalité IG ni portée majeure
externe établie ; objectif majeur toujours actif.


## Boucle36 en cours — fermeture du système extérieur

Base de85af7 propre. Sol6.1Max ferme HO avec singularités et duals ;
ClaudeOpus5.5High cherche une obstruction structurelle, appel unique
délai1800s. Root cible m13r5q39mod60 et son miroir : échantillons
exactement positifs pour la quadrique, à convertir en preuve d’exclusion
sur tout l’intervalle. Aucun résultat global nouveau encore inscrit.


### Résultats36 relus — HO, RP36 et OT36

FCL185 : critère complet sur la branche stricte1000/P2, connexité intérieure,
convexité et traitement correct des extrémités singulières. FCL186 : la
projection rare/rare sur y=0 est rationnelle, unique, et ses quatre contrastes
sont≥1/4 ;2400 coefficients Bernstein vérifiés indépendamment, minimum10.
FCL187 : exclusion des deux orientations HO strictes pour m13r5q39mod60,
sans énergie globale nouvelle. RP36 et OT36 relus intégralement par Sol6.1Max.

Recherche exacte bornée :11892 classes jusqu’à m50 satisfont la dernière
équation de faisabilité, mais son universalité reste ouverte. Une proposition
de simplification U1=4α pour s=+1 a été rejetée au contrôle root : la différence
exacte est2(3f+g−1)−2s/(3r), non2(μ1−1)−2s/(3r). La cible m13 contredit
cette simplification. Les min/max de RP36 restent indispensables.

ClaudeOpus5.5High : un appel, délai1800s, succès591,361s, corrections
archivées. Répartition respectée : un Claude et un Sol6.1Max. Nouveauté
historique, rationalité universelle et portée majeure externe non établies ;
objectif majeur toujours actif.


Validation intégrale36 PASS :415 tests et toutes les reproductions,
code0, 234.009042276s murales. Lot36 :65 empreintes,
50 mutations rejetées, certificats régénérés aux octets identiques.
Registre187 entrées,184 antérieures préservées. Tour36 classé progrès ;
objectif majeur actif, équation globale restante ouverte.


## Boucle37 en cours — fermeture rare/rare

Base ff65378 propre ; tour36 classé progrès. Couverture du domaine entier
par deux triangles décalés et trois régions de tailles relue par Sol.
La tentative root donne84840 coefficients non négatifs sur48 polynômes ;
reconstruction indépendante en cours. Cela vise la dernière équation Ry=0,
pas une nouvelle recherche bornée. ClaudeOpus5.5High dispose de1800s,
un seul appel autorisé ; objectif majeur toujours actif.


Avancement37 : la reconstruction indépendante confirme16 identités
polynomiales,48 changements de base et84840 coefficients non négatifs.
L'équation Ry=0 est donc faisable sur le domaine à huit catégories ; la
preuve de raccord au point-selle et le gel final sont en cours. Une extension
à la catégorie singleton absente donne24blocs/33630coefficients root,
encore en revue indépendante. Aucun régime central ni priorité historique
n'est déclaré résolu.


## Boucle38 — réfutation de l’ordre au centre strict

CC38/FCL-191 : m19,T3,r9,q≡91mod135 donne μ1=136/135,μ2=218/135,
x−u=206409060/81848099501>0 et z=w>x. Le potentiel optimal est unique.
Deux certificats rationnels complets, dont le témoin frontière m15r7q21,
sont contrôlés indépendamment :56 inégalités, deux arbres connexes,
32 mutations rejetées. La condition CM sur le type dominant reste ouverte
en général et n’est pas réfutée. Aucune irrationalité globale obtenue.

Le filtre exploratoire initial s/3 flottant a produit un faux signal avec
catégorie absente ; erreur et correction Fraction archivées. Une relaxation
agrégée perdant les marges modales a été rejetée. Les recherches bornées et
trois membres d’une famille sont des diagnostics, pas une preuve universelle.
Sol6.1Max cherche une obstruction polynomiale pour la branche CH générale ;
aucune exclusion universelle encore inscrite. ClaudeOpus5.5High : un appel
réussi en553,291s sur1800s, sans relance ; complément et borne conditionnelle
audités, sans conclusion universelle. Priorité historique et percée majeure
non établies ; objectif majeur actif.


Validation intégrale38 PASS :415 tests en47,387s ; toutes les reproductions
exactes, code0,429,471815014s murales, plafond590s. Lot38 :98 empreintes,
58 mutations rejetées et certificats régénérés aux octets identiques.
Registre192 entrées,190 antérieures préservées. ClaudeOpus5.5High : un appel
553,291s, plafond1800s ; un Sol6.1Max. Aucune formalisation compilée,
aucun optimum IG irrationnel ni priorité historique établis. Tour38 classé
progrès ; objectif majeur actif.


## Boucle39 en cours — toutes les phases à deux paires dures

Base40addfc propre, tour38 classé progrès vérifié. Sol6.1Max généralise
CU38 à u≠z et à tous les supports doux ; ClaudeOpus5.5High traite une paire
dure ou une obstruction centrale plus globale, appel unique1800s en cours.
Root a énuméré exactement les70 bases affines du cube doux : quatre
facettes pour tout0<z/x<1, sans subdivision interne omise. Ce catalogue
n’est pas encore une exclusion énergétique. Les bornes ST donnent
ν≥m(1−λ)/(3l) lorsque x=w,λ=z/x,ν=u/x ; une combinaison polynomiale
généralisant CU38 est proposée, sans signe universel encore prouvé.
Aucune irrationalité ni nouveauté historique établies ; objectif actif.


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

## Jalon40 — borne du support extrême relue

EG40/FCL-195 : λ<1/4 est nécessaire sur le support hautπ2λ du motif1000/P10.
ST exclut doncν≤λ, collision comprise. D=0 est traité par adjugée.
Les2640 coefficients exacts sont vérifiés par conversion combinatoire
indépendante ; les deux domaines et la preuve sont relus. L’ordreλ<ν
reste ouvert. Audit root des quatre domainesp10/A>B égalementPASS,
36simplexes ; le certificat énergétique Sol est encore en construction.

ClaudeOpus5.5High a terminé son appel unique en1032,679s sur1800s.
Sa réponse est archivée avec corrections : ω=0 surπ0 ; singularité4×4
non équivalente à D=0 ; convexité seule ne garantit pas une racine.
Les44 identités de la forme réduiteR2 corrigée passent génériquement.
R4 est désormais vérifié également :100 identités génériques au total.
Le raccord singulier4×4 reste ouvert. Aucun nouvel appelClaude.
Registre195 entrées ; objectif majeur actif, rationalité centrale ouverte.

## Résultats40 relus — EG40 et CL40

FCL-195 et196 sont inscrits après contre-revue. EG40 borneλ<1/4
sur le support extrême ; CL40 fermep10/A>B par partitionλ. Les cas
singuliers sont inclus et les collisions exigent un support contenu.
2640coefficients EG40 et1555740coefficients CL40 sont vérifiés ;
47520de ces derniers ont aussi une conversion combinatoire indépendante.
Couverture root :6domaines,38simplexes. Les quatre contrôleurs centraux
rejettent48mutations ; root en rejette8. Le suivi des240cas signés donne
100affine+40TP39+8EG40+20CL40,72restants(36aprèscomplément).

Claude40 : un appelOpus5.5High de1032,679s sur1800 ;100identités
corrigéesR2/R4 validées, aucune exclusionπ0/p00 obtenue. Un Sol6.1Max,
aucun Astra. Validation ciblée du nouveau lot et des415tests en cours ;
les39lots anciens restent gelés et leur dernière validation intégrale
est celle du jalon39. Aucune rationalité centrale ni priorité historique
établie ; objectif majeur actif. Prochaine cible : les36cas1000 restants,
en exploitant les masses reconstruites et la reformulation corrigéeClaude.

## Validation40 ciblée PASS

415tests en48.829s ; replayroot, baselinecentrale et quatre
domaines via les nouveaux appels réels du lanceur global : code0,
280.686s agrégées, chaque enfant≤600s.59mutations
rejetées dans le lot.94empreintesroot et53centrales (inventaires avec
recouvrement). Les1700fichiers historiques hors suivi/lanceur restent
inchangés ;194affirmations antérieures préservées, registre196entrées.
Les39ancienslots n’ont pas été relancés ; validation intégrale39 conservée.
Résultats dans reports/round40_validation.json et.log.
Tour40 classé progrès vérifié ;72cas signés restent ouverts. Objectif
majeur actif ; aucune rationalité centrale générale ni nouveauté historique
établie. Répartition : unSol6.1Max, unClaudeOpus5.5High, délai1800s.


## Jalon41 — CL41 relu

FCL-197 : p01/A>B et ses sous-supports sont exclus sous u≤z, avec
complément1110/p10 et cas singuliers. L’identité d’adjugée sans division
confronte D(U−λX)≤0 à NU−λNX>0. Les184800coefficients et112simplexes
sont vérifiés indépendamment ;8cas signés supplémentaires sont exclus,
64restent ouverts. Aucune rationalité centrale générale ni nouveauté
historique établie ; objectif majeur actif.

Claude41 a terminé son appel unique en604.150s sur1800s. Les80identités
génériques A/C passent ; les autres propositions sont en revue. Le test
Bernstein direct de Pcrit>0 surπ0 échoue ; cet échec de représentation
ne réfute pas la conjecture. Les essais et leurs paramètres sont conservés.


## Validation41 ciblée PASS

415tests en50.823s ; audit root96.769s et suite/intégration63.799s,
un enfant à la fois, chaque commande≤600s. Le contrôleur central rejette
71mutations, l’audit géométrique4 :75au total.184800coefficients et
112simplexes vérifiés. Les1799fichiers historiques hors suivi/lanceur
restent inchangés ;196affirmations antérieures conservées, registre197.
Les anciens lots n’ont pas été relancés ; validation intégrale39 conservée.

ClaudeOpus5.5High : un appel604.150s sur1800s ; un Sol6.1Max.
80identités nouvelles corrigées vérifiées, aucune fermetureπ0/p00.
Tour41 classé progrès vérifié ;64cas signés ouverts, objectif majeur actif.
Aucune irrationalité IG, priorité historique ou formalisation compilée.


## Jalon42 — déterminant et racine critique des supports bas

FCL198–200 : D>0 sur[0,1), inversion licite surπ0/p00 ; au plus une
racine critique, simple, présente exactement lorsqueC(1)<0 et située
dans(1/2,1). Les42simplexes et69300coefficients du déterminant sont
vérifiés ;1759590coefficients pour chacune des conversions critique
pleine et demi-intervalle, avec audit explicite du bordλ1/2.
96mutations de certificats rejetées ; contrats d’ordre, collision et
complément inclus. Aucun nouveau support entièrement exclu :64restants.

Deux vraies classes IG donnentC<0 àλ=999999/1000000, maisν>1 ;
la conjecture forte est réfutée sans optimum irrationnel. ClaudeOpus5.5High :
un appel793.49033227s, délai1800s ; un Sol6.1Max. L’erreur de
sérialisation tuple/liste est corrigée et l’échec conservé. Les suggestions
Claude non vérifiées ne sont pas utilisées comme théorèmes.

Rationalité générale, priorité historique et formalisation compilée
non établies ; objectif majeur actif. Validation ciblée et conservation
des lots≤41 consignées dans reports/round42_validation.json.


## Validation42 ciblée PASS

415tests en50.235s ; contrôleur indépendant LP42 en215.976s ;
audit root via le nouvel appel réel du lanceur en45.453s. Chaque calcul
est borné sous600s.103mutations rejetées :96certificats,3manifestes,
4géométriques.74empreintes root,30fichiers propres et18dépendances
au manifeste LP42 (inventaires avec recouvrement).

1859fichiers historiques hors suivi/lanceur inchangés ;197affirmations
antérieures conservées, registre200entrées. Les lots≤41 ne sont pas
relancés ; dernière validation intégrale historique39. Le replay LP42
--all est raccordé statiquement au lanceur ; son contrôleur indépendant
validé et son manifeste sont vérifiés sans reconversion redondante.
Journal et détails dans reports/round42_validation.json et.log.

ClaudeOpus5.5High : un appel793.490s sur1800s ; un Sol6.1Max.
Tour42 classé progrès vérifié,64cas signés toujours ouverts. Objectif
majeur actif ; aucune irrationalité IG, priorité historique ni
formalisation compilée établies.


## Jalon43 — exclusion complète des supports bas sous contrat

FCL201/LB43 : l’unique racine critique possible surπ0/p00 imposeG>0,
doncU>X ; elle viole la dominance exigée. H=L+G>0sur[1/2,1) et
C(1)<0⇒G(1)>0 permettent la contradiction par continuité et l’identité
CS²=D²dsL au lieuG=0. ds>0 est analytique ; aucune division parS.

Les64260coefficients nouveaux sont vérifiés indépendamment ;36mutations
scientifiques rejetées.24cas signés supplémentaires exclus,40restants,
20aprèscomplément. Les autres supports et la rationalité générale
restent ouverts. Aucune nouveauté historique ni formalisation compilée.
ClaudeOpus5.5High : un appel770.671s sur1800s ; un Sol6.1Max.
Objectif majeur actif ; validation ciblée dans reports/round43_validation.json.


## Validation43 ciblée PASS

415tests en50.030s ; H contrôlé indépendamment en196.802s ; contrôle
terminal initial8.964s puis nouvel appel réel du lanceur validé. Chaque
calcul reste sous600s.64260coefficients nouveaux,39mutations distinctes
rejetées :14H,22terminales,3manifestes.35empreintes root ;13fichiers
propres et22dépendances dans le manifeste terminal, avec recouvrements.

1938fichiers historiques hors suivi/lanceur inchangés ;200affirmations
antérieures préservées, registre201. Les lots≤42 ne sont pas relancés ;
la dernière validation historique intégrale reste39. Le nouveau mode
root complet est raccordé statiquement ; sa baseline est exécutée et
le contrôle H déjà effectué n’est pas répété. Le nouvel appel terminal
--all est réellement exécuté depuis le lanceur. Voir rapports43.

ClaudeOpus5.5High : un appel770.671s sur1800s ; un Sol6.1Max.
Tour43 classé progrès vérifié :24cas signés nouveaux exclus,40restants.
Prochaine cible : p10/A<B, avecν>λ, sans transférer gratuitement
l’unicité LP42 à ces supports. Rationalité générale, priorité historique
et portée majeure externe restent ouvertes ; objectif majeur actif.


## Jalon48 — deux obstructions critiques sans division

MH48/FCL207 ferme p10/A<B haut/s+ : sept cartes critiques complètentMS46.
P1148/FCL208 fermep11 haut dans les deux ordres et signes, dix cartes.
La stationnarité imposeCν=0 par adjugée même siD=0 ; le signe strict
Cν>0 fournit la contradiction. Les721455coefficients sont reconstruits
indépendamment. Vingt nouveaux cas signés sont exclus :14restent ouverts,
7aprèscomplément. Rationalité générale et collisions actives complètes
restent séparées ; aucune nouveauté historique revendiquée.

La contre-revue p11 et l'appelClaude48 uniqueOpus5.5High (plafond1800s)
sont encore en cours au moment de ce checkpoint. Les nouvelles validations
et le gel final seront consignés ci-dessous ; objectif majeur actif.


## Validation48 ciblée PASS — état final

Les cinq nouveaux contrôles sont réellement rejoués depuis le raccord du
lanceur global en64,193s :721455coefficients,744faces paramétriques,
49identités Claude et un profil IG critique inadmissible.39mutations
rejetées ; inventaire123entrées. Les206anciennes affirmations et2190fichiers
historiques hors les six fichiers de suivi/lanceur sont conservés ; registre208.
La suite415 inchangée du jalon45 n'a pas été relancée. Tous les calculs
et revues du tour48 sont terminés.

MH48 etP1148 ferment20cas signés nouveaux :14restent ouverts,7aprèscomplément.
Les preuves sont relues, les singularités incluses sans division et les
collisions complètes séparées. Le profilp11 conserve sa racine inadmissible
et les essais de signes mixtes restent archivés. Tour48 classé progrès
vérifié substantiel ; aucune rationalité centrale générale ni priorité
historique établie. Objectif majeur actif ; suite dansreports/round48_next_steps.md.

ClaudeOpus5.5High : un appel terminé en1610,194s,49identités manuelles
validées, aucune exclusion universelle obtenue par cette voie. UnSol6.1Max
pourMH48 et la contre-revuep11 ; aucunAstra. Nouvelle consigne utilisateur
persistante : **aucune limite de durée pour les prochains appelsClaude**,
sans interrompre ni relancer le processus lors des retours d'observation.
Les expériencesPython gardent leurs plafonds individuels sous600s.


## Jalon49 — fermeture du catalogue hors collision

ML49/FCL209, P01L49/FCL210 etP01H49/FCL211 utilisent les contraintes
quadratiquesQmass=−τNX²mass≤0 avecCν=0, sans division parD ouNX.
Les2178540coefficients sont reconstruits indépendamment sur47cartes,
1457faces paramétriques contrôlées ; les géométriesp01 sont auditées.
EX49/FCL212, proposé parClaude49 puis contre-relu, imposeX≥2/3 sous
λ≤1/4, contrairement àEG40 etST ;22identités exactes et huitmutations.

La couverture exacte ferme14cas signés nouveaux :ML49:4,P01L49:2,
P01H49:4,EX49:4. Le catalogue240 horscollision ne contient plus de cas
ouvert. Cela ne constitue pas encore une rationalité centrale générale :
collisions complètes, réduction globale des motifs et frontières doivent
être raccordées. Aucune priorité historique ni formalisation compilée.
Objectif majeur actif ; suite dansreports/round49_next_steps.md.

UnSol6.1Max réutilisé etunClaudeOpus5.5High ; aucunAstra. L'uniqueappel
Claude autorisé49 a terminé normalement en408,152s, sans limite de durée.
Les plafondsPython restent inférieurs à600s. Les échecs de degré, de
normalisation et de marges ont été rejetés avant certification et conservés.
Validation ciblée du raccord global en préparation ; aucun lot≤48 modifié.


## Validation49 finale PASS

Les sept nouveaux contrôles sont réellement exécutés depuis le raccord du
lanceur global :329,144s,2178540coefficients,1457faces,124identités et
81mutations rejetées. Les208affirmations antérieures et2255fichiers
historiques hors sixsuivi/lanceur restent préservés ;registre212. La suite
historique415tests dujalon45 n'est pas relancée, ses sources sont inchangées.
Les deuxcontre-revuesSol et les deuxrevuesroot sont favorables. Tous les
calculs49 sont terminés, chacun sous600s ;Claude49 a terminé sans timeout.

Le catalogue240horscollision est fermé :14nouveauxcas exclus,0restant.
Cette clôture régionale ne prouve pas encore la rationalité générale,
ni une priorité historique. L'objectif majeur reste actif ; le prochain
raccord porte sur la collision complète et les autres branches globales.

## Jalon50 — branche à deux paires dures fermée sous contrat

LC50/FCL213 exclut la collision basse complète, masse libre et matrices
singulières incluses. Le certificat J/(p+q)>0 contredit la stationnarité
et ST sans division :164835coefficients exacts,37cartes,1147faces.
TP50/FCL214 raccorde les104cas signés de collision aux240cas hors collision
déjà fermés. La contre-revue Sol6.1Max est favorable.

Un appel ClaudeOpus5.5High autorisé, terminé en1066,409s sans limite de
durée ;24identités sélectionnées vérifiées. Un facteurλ manquant dans
une reconstruction de masse est détecté et conservé dans l’audit. Aucune
exclusion universelle n’est importée de cette réponse.

La branche à une paire dure, les populations absentes et le raccord global
restent ouverts. Aucune irrationalité IG, priorité historique ou formalisation
compilée établie. Objectif majeur actif ; voir reports/round50_next_steps.md.

## Validation50 finale PASS

Les cinq nouveaux contrôles sont réellement rejoués depuis le lanceur
global en8,260s (validation totale8,432s) :164835coefficients,1147faces
paramétriques,104cas de collision,107identités comptées sans double emploi
et32mutations rejetées. Inventaire2144entrées,2373fichiers historiques
hors six fichiers de suivi/lanceur préservés ;212anciennes affirmations
conservées, registre214. La suite415tests dujalon45 n’est pas relancée ;
ses sources et tous les anciens certificats restent inchangés.

Tous les processus50 sont terminés. La clôture TP50 concerne uniquement
la branche à deux paires dures sous contrat. Objectif majeur actif ;
la branche à une paire dure reste la prochaine cible.

## Checkpoint51 — une paire dure, réduction structurelle vérifiée

Base07b583d. FCL215/SP51 prouve l'insertion des colonnes de ligne tendues
et l'unicité de la fibre douce lorsqu'une liaison mixte existe. Deux
liaisons distinctes imposent u=z, pas x=u+z par ce mécanisme. Les512
coefficients structurels,24rangs et24directions sont contrôlés ;10mutations
rejetées. Contre-revue root favorable.

FCL216/SC51 construit une sur-couverture exacte :260ordres faibles,
7800instances,222supports doux ;167rangs6 et55rangs5, trois mutations
rejetées. Contre-revueSol favorable. Les marges et la stationnarité ne sont
pas automatiquement réalisables sur tous ces supports.

Recherche flottante bornée terminée en12,243s :774profils entiers,15155faces
faisables dans la famille douce à six cellules,5625racines critiques,
30dominancesdures,aucun dual doux admissible. Ce n'est pas une preuve
générale et les profils ne sont pas déclarés classesIG. Un diagnostic
(5,8,3,1,+1) est ensuite rejeté EXACTEMENT : racine isolée parSturm,
marges et dominance contrôlées,coût réduit doux cube100 strictement négatif.

L'appelClaude51 unique, autorisé explicitement après rejet du contrôle
automatique, est en cours sans limite de durée. Session16750, processus
WSL229063, lanceur229061. Ne pas relancer sur simple expiration d'une
observation. Résultat brut dans experiments/round51_claude/result.json ;
la présence de run.json signalera la terminaison du lanceur. Aucun résultat
Claude51 importé à ce checkpoint. Registre216affirmations ;objectif majeur
actif, exclusion énergétique des sixmotifs encore ouverte.

## Claude51 terminé et audit sélectionné PASS

L’appel unique autorisé a terminé normalement en788,467s sans délai maximal.
28identités polynomiales universelles contrôlées,18entrées de bloc fixe
régressées exactement sur troisprofils. L’affirmation d’une seconde paire
tendue nécessairement inutilisable est rejetée parSP51 ; la rigiditéJK
douce ne supprime pas toutes les masses libres. Aucune exclusion universelle
ni irrationalité importée. Sources, réponse et audit conservés avec empreintes.

Le raccord des supports doux à7/8colonnes est en cours de contrôle Sol.
Les expériences et revues terminées restent distinctes de la rationalité
générale, encore ouverte. Objectif majeur actif.

## Validation51 finale PASS

Les sixnouveauxcontrôles sont réellement exécutés depuis le lanceur global
en2,812s (validation totale2,979s). Inventaire2192entrées ;2433fichiers
historiques hors sixfichiers de suivi/lanceur inchangés ;214anciennes
affirmations préservées, registre217. Les415tests inchangés dujalon45 ne
sont pas relancés. Vingt-deuxmutations rejetées au total, dont une du
manifestroot. Les manifestesSP51(22empreintes) etCK51(13) passent.

CK51/FCL217 complèteSP51/SC51 :64sur-supports à7/8colonnes,78circuits
minimaux,14restrictions rationnelles,696polarisations nulles. Les deux
restrictions des supports à8colonnes annulent toutes leurs variations
douces projetées. Deuxsur-supports sont exclus du contrat une-paire par
SP51,62restent combinatoirement ; aucune faisabilité énergétique annoncée.

Le diagnostic rejeté est réalisé par la classeIG/CP(13,3,8,6), vérifiée
séparément : populationsA=(2,3,7,1),S=(3,2,6,2),fL=8/15,fH=1/6. Sa
racine critique isolée n'est pas un optimum : coût réduit doux négatif.

Tous les calculs et revues51 sont terminés. Claude51 a terminé son appel
unique en788,467s sanslimite de durée,28identités sélectionnées contrôlées.
Les contre-revues sont favorables ; les erreurs de réponse et de provenance
sont conservées. Tour51 classé progrès structurel vérifié, pas percée
majeure. Rationalité générale et nouveauté historique non établies ;
objectif majeur actif. Suite énergétique dansreports/round51_next_steps.md.

## Validation52 ciblée PASS — D6 gelé

Les quatre nouveaux contrôles sont réellement exécutés depuis le lanceur
global en15,615s (15,782s validation comprise), chacun sous600s. Sept mutations
rejetées : six scientifiques D6 et une arithmétique. Inventaire2214entrées ;
2488fichiers historiques hors sixfichiers de suivi/lanceur préservés ;
217affirmations antérieures conservées, registre219. Les415tests historiques
inchangés n'ont pas été relancés ; leur validation45 reste identifiée.

La preuve D6 est contre-relue, y compris le passage de la période2700 à45
et le corollaire excluant tout couplage limite optimal rationnel. Reproduction :
`python3 -B -m experiments.round52.reproduce`. Les résultats scientifiques
D6 etAR52 sont gelés ; l'appelClaude52 séparé reste en cours sans limite
de durée à ce checkpoint et ne constitue pas une dépendance du théorème.
Aucune formalisation compilée ou priorité historique annoncée.

## Validation52 finale — tous les appels terminés

D6/FCL-218 etAR52/FCL-219 sont gelés et contre-relus. Les cinq contrôles
nouveaux, incluant l'audit limité Claude, passent réellement depuis le
lanceur global en15,363s (15,529s au total). Inventaire2227entrées ;
2488fichiers historiques et217affirmations antérieures préservés ;registre219.
Sept mutations rejetées. Les anciens415tests inchangés ne sont pas relancés.

Claude52 a terminé normalement son unique appel autorisé en1581,727s,
sans limite de durée.116instances d'identités sélectionnées sont contrôlées,
aucune exclusion universelle importée. Tous les calculs et revues52 sont
terminés ; aucun appel à relancer. La découverte D6 reste indépendante de
Claude52 et de la recherche purecube suspendue.

Bilan : rationalité universelle IG réfutée, borne6 atteinte, aucun couplage
limite global optimal entièrement rationnel dans la classe16/3/10/q7mod45.
Nouveauté spécifique candidate ; priorité historique et portée majeure externe
non établies. Objectif actif ; suite dansreports/round52_next_steps.md.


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
