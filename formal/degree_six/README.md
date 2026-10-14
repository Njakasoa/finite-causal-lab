# Certificat D6 dans Lean : algèbre et couplage

## Publication GitHub — 14 octobre 2026

Le dépôt est **public** depuis le 14 octobre 2026 : [github.com/Njakasoa/finite-causal-lab](https://github.com/Njakasoa/finite-causal-lab), branche `main`. La publication a été autorisée explicitement par l'auteur. Le push a porté sur les sources, certificats, manuscrits, revues et la vidéo, au commit `ba2abfd` ; les artefacts régénérables (`.olean`, ZIP de revue, copies jetables) sont exclus par `.gitignore`.
- **Ce que vaut cette mise en ligne :** une diffusion publique datée, pas une soumission à une revue. Aucune licence n'est attribuée (tous droits réservés par défaut).
- **Ce qu'elle ne change pas :** la nouveauté et la priorité restent non établies.
- **Mentions antérieures :** « local », « sans commit ni push » ou « aucune publication » décrivent l'état à leur date.
- **Suite :** tout nouveau push, changement de visibilité, licence, soumission ou contact reste soumis à autorisation.

## Revue scientifique locale 0.1 — article et supplément PDF en anglais, 14 octobre 2026

[Article anonyme en anglais](../../manuscripts/lab_review/main_v0_1.tex) et [PDF](../../manuscripts/lab_review/main_v0_1.pdf) ; [supplément en anglais](../../manuscripts/lab_review/supplement_v0_1.tex) et [PDF](../../manuscripts/lab_review/supplement_v0_1.pdf) : deux versions locales certifiées par le [reçu PDF](../../experiments/lab_scientific_review_20261014/verification.json). L'article comporte quatre figures vectorielles, avec leurs schémas et valeurs exactes identifiés. Le [catalogue anglais](../../experiments/lab_scientific_review_20261014/catalogue_english.json) indexe les 262 affirmations historiques en 10 familles, avec hypothèses, portée et niveaux de preuve distincts ; elles ne sont pas toutes des théorèmes validés. La frontière Lean réutilisée est G044 (489 modules, 3144 déclarations auditées, 219 identifiants cités), sans nouveau résultat formalisé.

Quatre exemples finis ont un [contrôle rationnel exact](../../experiments/lab_scientific_review_20261014/examples/certificate.json) : machine à 3 labels, seuil à 12 labels, marges GH pour 9 contre 11 labels, et perturbation jointe des noyaux. Les conclusions générales invoquent séparément les preuves analytiques et les théorèmes Lean indiqués. L'[audit primaire ciblé](../../experiments/lab_scientific_review_20261014/literature/primary_audit_sol.json) et son [complément](../../experiments/lab_scientific_review_20261014/literature/primary_audit_root.json) portent le total à 21 textes distincts lus par passages (15 hérités, 6 ajoutés) ; les dossiers partiels ou inaccessibles restent signalés, sans priorité établie. La première consultation Claude Opus 5.5 High, autorisée pour 45 minutes, a duré 14 min 14 s, un appel, outils désactivés, plafond 128000 tokens, 86866 tokens de sortie dont 59223 de réflexion ; sa [revue éditoriale](../../experiments/lab_scientific_review_20261014/reviews/claude_scientific_review.json) ne vaut ni preuve ni validation scientifique. Une seconde [consultation indépendante des deux sources anglaises](../../experiments/lab_scientific_review_20261014/claude_independent_consultation_manifest.json) a reçu un consentement exact distinct et une [adjudication locale](../../experiments/lab_scientific_review_20261014/reviews/claude_english_independent_root.json) ; elle ne vaut pas davantage validation scientifique. Le contrat explicite action/observation, préparations, quantificateurs et mémoires demeure celui des sources ; aucune publication externe ni mise à jour du goal.


## Manuscrit 0.19-local — robustesse et raccord D6, 14 octobre 2026

[Source 0.19](../../manuscripts/degree_six/main_v0_19.tex) et [PDF WSL](../../manuscripts/degree_six/main_v0_19.pdf), 45 pages, synchronisent G042–G044 : budgets k≤m, approximation rationnelle exactement normalisée, tables contingentes et graines privées mesurables, puis constante D6 sur les seules classes compatibles. Le [certificat du manuscrit](../../experiments/manuscript_general_robustness_d6_sync_20261014/verification.json) lie le rendu et les revues visuelles root/Luna à leurs empreintes. La frontière scientifique reste G044 : 489 modules, 3144 déclarations auditées, 262 affirmations et 46 jalons formels.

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


## G034 — profils centrés GH généraux

Validation locale :373 modules,2414 déclarations auditées,66 nouvelles,9recompilations fraîches ;364 objets/638 entrées G033 conservés,666 entrées gelées, 41 générateurs. Certificat `experiments/lean_global_20261012/validation_034/verification.json`, SHA `729081af844c3f8e7b5862b1a5f56a2db8afb810573244e08e0bbc5b43d47e8d`. Les huit preuves nouvelles sont importées par `DegreeSix.GeneralLayerProfilesAudit`.

Portée : borne uniforme des degrés des deux couches de tous les minimiseurs, famille finie de profils centrés, V>0 et première limite de racine construite, majorants des déficits tensoriels, récupération IG conditionnelle à graine/incréments explicites. L’expansion λ/M, le pont causal et la limite IG générale restent ouverts. FCL-073/075 seulement partiels ; goal actif. Pas de nouvel axiome, trou, avertissement, commit ou publication.


## Structure entière générale — G033, 13 octobre 2026

Le [certificat G033](../../experiments/lean_global_20261012/validation_033/verification.json) porte sur 364 modules et 2348 déclarations auditées, dont 167 nouvelles. FCL-072 est compilé pour tous les minimiseurs naturels à format fixé : marges q/q+1, support central stabilisé, masses exactes et écart O(q⁻³). Le majorant est dérivé, sans prémisse finale hupper ou hgraph. FCL-071 conserve séparément l'obligation de ses constantes historiques EC.1 et de certains détails de construction dans l'exception matricielle. Le cas T=2,m=2r a un minimum entier exactement relaxé. Voir les [portées détaillées](../../experiments/lean_general_eventual_20261013/scope.json).

Les 345 modules et 576 entrées G032 sont préservés ; 19 modules sont fraîchement recompilés, avec 9 dépendances épinglées et seulement propext, Classical.choice, Quot.sound. Aucune publication ni nouveauté historique établie. Objectif général inachevé.

## Lean : critère entier GH.5 et écart strict — 13 octobre 2026

**Le critère entier GH.5 et l'écart strict sont maintenant compilés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, le vrai minimum sur tous les tenseurs naturels de masse n=mq+r égale le minimum relaxé λ si et seulement si T*r divise k*a et T*(m−r) divise (T−k)*a. Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Quand une condition échoue, le vrai minimum entier est strictement supérieur à λ. Les cas b=0, k=0 et k=T−1 sont inclus ; aucune balance, symétrie, connexité ou restriction de support n'est imposée au domaine entier initial.

La nécessité applique la classification G031 au cast réel d'un tenseur naturel qui atteint λ, puis utilise l'intégralité des degrés de la couche k. La suffisance transforme les deux divisibilités en données de degrés entiers et réalise de vraies couches naturelles CP avec leurs masses, supports et marges exacts. Le tenseur somme satisfait le profil GH et atteint donc λ. Le domaine naturel complet est fini et non vide ; son vrai minimum est atteint. Cette finitude et la non-atteinte de λ donnent l'écart strict, sans grille ni solveur flottant. La norme reste le vrai supremum sur T vecteurs indépendants non négatifs de norme lT unitaire, bords inclus.

Les conditions de la couche supérieure sont déduites des deux premières. Pour m=2,r=1, Lean prouve aussi l'équivalence avec T divisant n*k*(k+1), sur les vrais paramètres finis et tout q≥1.

**FCL-062 reste partiellement formalisé** : le critère tensoriel GH.5, la réalisation naturelle et l'écart strict sont compilés ; le transducteur général et le succès robuste λ^(−T) restent ouverts. FCL-061 demeure clos dans sa portée G030/G031. PB/FCL-140 conserve la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. FCL-071/072, les limites IG et le raccord causal généraux, les rayons entiers complets, la hauteur, Presburger, le corps minimal du témoin et la correspondance historique exhaustive restent dans l'objectif.

Le [certificat](../../experiments/lean_global_20261012/validation_032/verification.json) couvre **345 modules et 2181 déclarations publiques auditées**, dont 19 nouvelles. Les 340 objets et 554 entrées G031 sont conservés ; 5 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 39 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.7 sont préservés ; tous les essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 44.393s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.8-local**, PDF WSL de 27 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 34 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : classification de tous les minimiseurs GH généraux — 13 octobre 2026

**Tous les minimiseurs de la relaxation GH générale sont maintenant caractérisés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, un tenseur réel non négatif de masse n=mq+r à marges naturelles minimise la vraie norme multilinéaire si et seulement s'il possède le profil GH à deux couches. Les groupes hauts, de cardinal r, sont indépendants dans chaque mode. Toutes les marges individuelles valent q/q+1 ; le support est dans les couches k et k+1, de masses a et b ; leurs quatre degrés sont constants et égaux à (T−k)a/(T(m−r)), (T−k−1)b/(T(m−r)), ka/(Tr) et (k+1)b/(Tr). Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Les cas b=0, k=0 et k=T−1 sont inclus.

La nécessité part d'un minimiseur arbitraire du vrai domaine. La sélection des groupes hauts et l'égalité de la sécante entière imposent leurs sommes exactes et le support ; un test strictement positif atteint alors la vraie norme. La stationnarité des mT coordonnées indépendantes, démontrée par variation normalisée, les bornes q<λ<q+1 et l'intégralité des marges imposent l'équilibre individuel. Le double comptage ferme les quatre formules de degrés. La réciproque donne une vraie minimalité globale. Aucun équilibre, support, symétrie, connexité ou stationnarité n'est supposé au départ ; des cellules nulles sont admises. Aucune stationnarité d'un maximiseur arbitraire situé au bord n'est revendiquée.

**FCL-061 est formalisé dans son domaine tensoriel précis**, avec valeur et unique maximum scalaire G030 puis classification complète G031. Le domaine des cellules entières est distinct : FCL-062/GH.5, FCL-071/072, les limites IG et le raccord causal généraux restent ouverts. PB/FCL-140 demeure clos dans la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. NP53.1 et les contre-exemples G029 sont préservés ; rayons entiers complets, hauteur, Presburger, corps minimal du témoin et correspondance historique exhaustive restent dans l'objectif.

Le [certificat](../../experiments/lean_global_20261012/validation_031/verification.json) couvre **340 modules et 2162 déclarations publiques auditées**, dont 57 nouvelles. Les 331 objets et 526 entrées G030 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 38 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.6 sont préservés ; les 33 essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 43.307s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.7-local**, PDF WSL de 26 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 33 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : valeur exacte du minimum GH général à tout q positif — 13 octobre 2026

**La valeur du vrai minimum relaxé GH est maintenant compilée pour tous m,T≥2, q≥1 et 0<r<m.** Le domaine contient tous les tenseurs réels non négatifs de masse n=mq+r dont les marges à un indice sont naturelles. Le minimum de la vraie norme multilinéaire sur T profils indépendants non négatifs de norme lT unitaire, bords inclus, est égal au supremum sur z>0 du quotient (a z^k+b z^(k+1))/((m−r)+r z^T). Les paramètres sont exacts : H=r(q+1), k=⌊TH/n⌋, b=TH modulo n, a=n−b. Le cas b=0 et les indices k=0,T−1 sont inclus. La racine z>1 est construite à partir de F(1)=T(m−r)r>0 ; son existence n’est pas une prémisse du théorème final. L’unicité du maximiseur scalaire est aussi compilée, après dérivation réelle de la condition stationnaire.

Un vrai candidat est produit par réalisation CP naturelle puis division par une échelle positive. Ses marges sont exactement q/q+1 et sa norme égale le quotient. La borne inférieure compare tous les concurrents réels à marges entières, sans supposer équilibre, support, symétrie ou connexité : elle choisit r marges de somme≥r(q+1) séparément dans chaque mode puis applique la sécante entière. La compacité du domaine, la continuité de la vraie norme, l’atteinte du vrai infimum, les permutations indépendantes, les mélanges contractants et une descente finie vers un minimiseur équilibré sont aussi compilés.

**FCL-061 reste partiellement formalisé** : la valeur exacte et l’atteinte sont établies ; la nécessité de toutes les conditions de couche pour TOUS les minimiseurs reste ouverte. Existence d’un minimiseur équilibré ne signifie pas équilibre de chaque minimiseur. GH.5 entier, FCL-071/072, limites IG et raccord causal généraux, exigences pondérées et anciennes normalisations restent dans l’objectif. PB général conserve sa portée G028 ; NP53.1 et les contre-exemples du jalon G029 sont préservés. Incréments fixes, hauteur et Presburger complets restent ouverts.

Le [certificat](../../experiments/lean_global_20261012/validation_030/verification.json) couvre **331 modules et 2105 déclarations publiques auditées**, dont 85 nouveaux théorèmes. Les 322 objets et 496 entrées G029 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 37 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.5 sont préservés ; les sources, journaux et paramètres de chaque essai, y compris les échecs, sont archivés. Les sous-agents utilisent Sol, effort Max, jamais Ultra.

Le manuscrit **0.6-local**, PDF WSL de 25 pages, actualise la carte de couverture sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre reste à 262 affirmations et atteint 32 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : corps des optima, noyau spectral général et contre-exemples — 13 octobre 2026

**Les corps des couplages optimaux D6 sont désormais raccordés dans Lean à leur énergie de degré six.** Pour tout profil éventuellement CP sur une classe résiduelle non vide et tout couplage physiquement faisable dont la vraie énergie est E*, Lean extrait une graine CP assez grande, dérive la rationalité et le centrage des charges, puis une solution stationnaire même si le Laplacien est singulier. Le corps des 4096 cellules spatiales contient ℚ(E*), au moins une cellule est irrationnelle et, si toutes sont algébriques, son degré est divisible par 6. L’égalité énergétique optimale est explicite ; ni appartenance au corps, ni inversibilité ou symétrie ne sont supposées. Le dernier wrapper utilise l’algébricité des cellules spatiales, exactement comme le manuscrit. Le degré minimal du corps du témoin particulier reste ouvert.

Le vrai supremum tensoriel à m états et T modes indépendants, ses faces et le changement probabilités/amplitudes sont compilés. Un candidat réel GH est construit à partir de tenseurs naturels CP et sa norme est identifiée sous stationnarité positive explicite. Existence de cette racine, réduction du minimum général, FCL-071/072 et raccord opérationnel général restent ouverts. PB général reste clos dans la portée précise de G028 : même canonique éventuellement CP, minimum sur toute classe admissible non vide, sans classification à petit q.

Deux contre-exemples historiques sont compilés : FCL-083, variance globalement minimale 4/25 mais équation propre perdue et vraie énergie EReal strictement supérieure au test de Rayleigh ; FCL-135, témoin équilibré éventuellement CP sur q≡29mod42 dont l’orbitope complet exclut tout profil CP de norme N0. Pour 083, la comparaison avant/après échange demeure distincte du noyau compilé. Des lemmes de rigidité déduisent une orientation fixe depuis un vrai rayon affine proche ; une séparation uniforme de E* en den(x)^−6 est prouvée. Le liminf strict des incréments fixes, la borne de hauteur des vraies énergies, la constante explicite et Presburger restent ouverts : FCL-220 n’est que partiellement formalisé, FCL-221 reste ouvert.

Le [certificat](../../experiments/lean_global_20261012/validation_029/verification.json) couvre **322modules et2020déclarations publiques auditées, dont156nouveaux théorèmes**. Les 310 objets et 466 entrées de G028 sont conservés ; les12nouveaux modules sont fraîchement recompilés en83.043s, avec 36 générateurs et 9 dépendances épinglées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les versions 0.2/0.3/0.4 sont préservés ; 109 tentatives de développement, échecs inclus, ont sources, journaux et métadonnées exacts. Le générateur dynamique historique est vérifié sur son instantané G028. Quatre contre-revues, sous-agents Sol Max sans Ultra.

Le manuscrit **0.5-local** et son PDF WSL de 25 pages synchronisent cette frontière. Le registre garde 262 affirmations scientifiques et atteint 31 jalons formels. Aucune nouvelle source primaire extérieure n’a été auditée ; antériorité non établie. Objectif intégral encore inachevé ; tout local, sans commit ni publication.

## Lean : minimum PB général et réalisabilité CP — 13 octobre 2026

**Le minimum PB général sur chaque classe CP admissible non vide est maintenant formalisé et compilé.** Pour m,T≥2 et 0<r<m, tout profil éventuellement CP est réalisé à un indice assez grand, q≥2mT. Le retour construit une population rationnelle équilibrée, efface ses dénominateurs, équilibre les blocs du même clone et revient exactement aux m labels. Le quotient est identifié au même profil canonique dans toute la classe ; sa réalisabilité CP éventuelle, son minimum global et la somme quadratique historique N0 sont déduits. Les périodes sont positives, les résidus valides et les produits pente×période entiers ; une vraie graine CP assez grande témoigne de la non-vacuité de la classe. Aucun classement des optima à petit q n'est affirmé.

Le support IG, ses marges et leur invariance par permutation sont explicites. Les charges centrées et la normalisation sont démontrées pour les profils concernés ; le raccord au dual physique utilise horizon=T. Un vrai couplage faisable et minimisant est construit. Les comparaisons concernent les vrais infima/suprema EReal, y compris +∞ ; aucune unicité ni finitude générale du minimum n'est ajoutée. La dilation est uniquement une comparaison mathématique, sans mémoire opérationnelle supplémentaire. FCL-140 reçoit cette correspondance compilée ; les résultats spectraux/opérationnels généraux hors D6, les conséquences NP53 complètes et le rattrapage historique restent ouverts.

Le [certificat](../../experiments/lean_global_20261012/validation_028/verification.json) couvre **310 modules et 1864 déclarations auditées, dont 176 nouveaux théorèmes**. Les 289 modules de026 et ses 433 entrées sont conservés ; 21 nouveaux modules sont fraîchement recompilés, avec 35 générateurs, 9 dépendances épinglées et 466 entrées gelées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome. Les 4976 fichiers historiques protégés et les manuscrits0.2/0.3 sont conservés. Rejeu local hors ligne : 73.506s. Sous-agents Sol, effort Max.

Le manuscrit **0.4-local**, PDF WSL de 24 pages, synchronise la nouvelle carte des preuves. Les tentatives CP initiales sans snapshot source sont signalées explicitement ; leurs journaux sont conservés, sans empreinte source reconstituée. Les versions finales sont archivées et fraîchement rejouées. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : fondations PB générales et premières conséquences arithmétiques — 13 octobre 2026

**Les fondations PB sont compilées pour des types finis arbitraires de modes, labels, catégories et couches.** Les vrais suprema/infima EReal, la convexité, l’homogénéité, les mélanges effectifs, la descente entière terminante, les invariants, la dilation, la réplication, la réalisation des populations et le quotient des blocs sont démontrés. L’égalité des énergies de populations et étiquetées inclut +∞ et les catégories absentes. Le raccord aux potentiels centrés exige explicitement des modes/labels non vides, des charges centrées, des marges totales unitaires et horizon≥cardMode. Le minimum est atteint sous modes non vides et faisabilité non vide ; sa finitude n’est pas supposée. Comptes canoniques, somme quadratique et pentes IG sont dérivés avec leurs cas dégénérés.

**PB général complet reste ouvert.** Il faut encore assembler le retour au profil canonique et sa réalisation CP éventuelle pour tous m,T,r. Les 19 premières conséquences arithmétiques compilées établissent l’irrationalité de la valeur de degré six, le degré des corps qu’elle engendre et la séparation du vrai écart normalisé à tout rationnel fixé. Les divisibilités des corps contenant la valeur supposent explicitement son appartenance et la dimension finie ; l’appartenance depuis les cellules d’un couplage optimal, la borne uniforme de hauteur et les conséquences Presburger restent ouvertes.

Le [certificat](../../experiments/lean_global_20261012/validation_026/verification.json) couvre **289 modules et 1688 déclarations auditées, dont 271 nouveaux théorèmes**. Les 261 modules de025 sont conservés avec sources, journaux et objets certifiés ; les 28 nouveaux modules sont fraîchement recompilés. Aucun avertissement, sorry, admit ou nouvel axiome. Neuf dépendances épinglées, 34 générateurs et 433 entrées gelées ; 399 entrées antérieures et 4976 fichiers historiques protégés sont conservés. Le registre garde 262 affirmations scientifiques et atteint 29 jalons formels. Trois contributeurs internes ont construit/relu des fichiers distincts.

Le manuscrit **0.3-local** et son PDF WSL de 23 pages présentent la carte formelle jusqu’à026 et les obligations encore analytiques. La version0.2 est conservée. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : Taylor sur les segments admissibles et raccord énergétique réel — 13 octobre 2026

**Taylor est compilé pour le vrai fonctionnel probabiliste sur les segments réellement admissibles.** La régularité de tout ordre sur l’ouvert positif, les trois dérivées scalaires et le reste de Lagrange avec facteur 1/6 sont démontrés. Pour A≥0, a>0 et deux extrémités dans [a,1], le vrai reste d’ordre deux satisfait |R|≤5·masse(A)·‖d‖³/(3a³). Les trois normalisations et les bornes coordonnées sont conservées sur tout le segment.

Les essais p*+q⁻²h, h fixe centré par mode, appartiennent finalement aux simplexes avec coordonnées dans [1/64,1] ; leur distance exacte est q⁻²‖h‖. Sous couches non négatives centrales, marges totales exactes q+highIndicator, erreurs de première couche bornées par R≥0 et minorant κq sur chaque cellule centrale, κ>0 fixé, les vrais maximiseurs entrent finalement dans le même intérieur et leur distance à p* est majorée par √K/q². Le seuil est déduit de la localisation globale ; aucune intériorité du maximiseur n’est supposée.

Sous masse 16q+10, intérieur commun et déplacement O(q⁻²), **q³R→0** le long de tout paramètre naturel divergent. Les vrais maximiseurs et les essais ont chacun leur corollaire. Pour les essais, sous couches éventuellement non négatives et centrales, marges exactes, convergence des erreurs vers δ et des cellules normalisées vers C, le gain du vrai fonctionnel multiplié par q³ tend vers **−15·dot(δ,h)/128−8·quadratic(C,h)/9**. Pour h=−135u/2048, u centré par mode, cette limite est **γ·objective(C,δ,u)**, γ=2025/524288. Les limites singulières ou non connexes sont admises ; le minorant strict des cellules centrales appartient uniquement au résultat de localisation des maximiseurs.

La [validation gelée](../../experiments/lean_global_20261012/validation_025/verification.json) couvre **261 modules et 1417 déclarations auditées, dont 46 nouveaux théorèmes**. Les 250modules du certificat 024 sont conservés avec leurs sources, journaux et empreintes d’artefacts ; les 11 nouveaux modules sont recompilés dans le rejeu de cette extension. Les artefacts compilés des 261 modules sont archivés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-trois générateurs, neuf dépendances épinglées,399 entrées gelées ;383 entrées antérieures et 4976 fichiers historiques conservés. Vingt-huit jalons formels ; 262 affirmations scientifiques inchangées.

**Les douze obligations D6 de calcul différentiel de la liste sont désormais compilées.** L’objectif intégral reste actif : les formats IG généraux, autres nombres de tours/états, exigences pondérées, conversion des anciennes normalisations, conséquences arithmétiques/de rigidité et contre-exemples historiques restent à formaliser dans leurs signatures complètes. Aucune dérivée aux coordonnées probabilistes nulles n’est affirmée ; la courbure globale au bord conserve sa preuve AM–GM. Nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : gradient résiduel et matrice hessienne en coordonnées — 13 octobre 2026

**Le gradient résiduel et la matrice de la vraie hessienne sont compilés dans les 48 coordonnées probabilistes.** La base, son expansion et le raccord du vrai gradient aux marges pondérées sont démontrés pour tout tenseur réel et toute amplitude strictement positive. Sous support central, marges totales q+highIndicator, t≥1 et stationnarité scalaire explicites, le gradient est la somme de scalarQuotient(q,t)/3 et du résidu (1−t)t^(1−3σ)δ/3 ; l’exposant est entier et peut valoir −2. Au point scalaire construit pour q≥6, cette constante vaut λ_q/3. La constante s’annule sur toute direction centrée séparément dans chaque mode.

Les dérivées d’une cellule jusqu’à l’ordre trois s’annulent dès qu’une coordonnée différentiée en est absente. Les formules premières et secondes sont explicites ; deux coordonnées distinctes d’un même mode donnent un coefficient hessien nul sur tout l’ouvert positif. Au point uniforme, la diagonale vaut −32/9 fois la marge totale, les coefficients entre modes valent 16/9 fois la marge des deux sommets, et la diagonale d’un couplage faisable vaut −32/9. Les identités acceptent des poids réels signés.

Les coefficients hessiens normalisés convergent au point de référence construit le long de tout paramètre naturel divergent sous convergence cellulaire normalisée, limites singulières comprises. Sous support central et marges éventuellement exacts et convergence des erreurs de première couche vers δ, le vrai gradient résiduel multiplié par q converge vers **−15δ/128**. Ces hypothèses sont distinctes de celles des seules limites hessiennes.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_024/verification.json) valide **250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-deux générateurs, neuf dépendances épinglées et 383 entrées gelées ; les 372 entrées du jalon023 et 4976 fichiers historiques sont conservés. Vingt-sept jalons formels ; toujours 262 affirmations scientifiques.

**Taylor sur les segments réellement admissibles reste ouvert**, ainsi que les conséquences arithmétiques/de rigidité et le rattrapage historique intégral hors D6. Les dérivées sont prises dans l’ouvert positif ; la courbure globale au bord conserve sa preuve AM–GM. Objectif intégral actif, nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : vraies dérivées, hessienne et limite du Laplacien — 13 octobre 2026

**Les vraies dérivées de Fréchet d’ordres un, deux et trois du fonctionnel probabiliste sont compilées sur l’ouvert positif.** Le raccord p=x³ identifie exactement son maximum sur trois simplexes fermés à la vraie norme tensorielle, coordonnées nulles incluses. Les tableaux dérivés sont identifiés aux itérées réelles de fderiv par égalités locales, pas seulement définis par leurs coefficients attendus.

Le monôme d’exposants 1/3 possède la formule hessienne négative en trois différences et les coefficients troisièmes 10/27, −2/27 et 1/27. Pour A≥0, a>0 et a≤p_ri≤1, les normes opératorielles sont majorées par **2·masse(A)/a²** et **10·masse(A)/a³** ; pour la masse 16q+10, les bornes sont explicites en q. Aucun support connexe ni cellule strictement positive n’est requis. Les identités de dérivation elles-mêmes admettent des tenseurs réels signés.

La hessienne normalisée converge en norme opératorielle sous convergence cellulaire de A/q et convergence du point probabiliste vers1/16. Au point uniforme, sa forme bilinéaire vaut **−16/9·bilinear(B,z,w)=−16/9·dot(laplace B z,w)**. Le point scalaire de référence effectivement construit converge vers l’uniforme et reste dans [1/32,1] pour q≥6. Le raccord vaut le long de tout paramètre naturel divergent et de toute limite de couches, singulière comprise, sans positivité des cellules limites.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_023/verification.json) valide **244 modules et 1335 déclarations auditées, dont 83 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente et un générateurs, neuf dépendances épinglées, 372 entrées gelées ; les 356 entrées022 et 4976 fichiers historiques sont conservés. Vingt-six jalons formels ; toujours 262 affirmations scientifiques.

**Restent le gradient résiduel en coordonnées, les coefficients matriciels détaillés et le reste de Taylor sur les segments réellement admissibles**, puis les conséquences arithmétiques/de rigidité et le rattrapage historique intégral, notamment les formats généraux hors D6. La courbure au bord reste prouvée par AM–GM ; aucune dérivabilité aux coordonnées nulles n’est affirmée. Objectif intégral actif ; nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : minimax causal D6 atteint et limites opérationnelles — 13 octobre 2026

**Le minimax causal original est identifié et atteint pour tout q naturel, y compris 0 : ε_q=1−M_q⁻³.** Une machine commune est construite à partir d’un vrai minimiseur entier et d’un calendrier spectral optimal. L’encodeur lit le label une fois ; les trois noyaux reçoivent seulement temps externe, état courant et action. Ils tirent une proposition z, émettent z+a modulo 16q+10, puis mettent à jour l’état à partir de z. Toute mémoire persistante reste dans Fin16.

L’identité du transcript complet est compilée sous chaque table déterministe adaptative : l’injectivité de la réponse impose trois propositions égales au label pour le transcript idéal, dont la probabilité est exactement le produit des poids d’incidence. La réduction des testeurs déjà compilée donne la majoration du vrai supremum comportemental. Elle rejoint la minoration du jalon021 ; un choix de machine optimale, indépendant des préparations et testeurs, atteint l’infimum.

Le supremum sur toutes les préparations mélangées et son minimax sont égaux aux versions ponctuelles originales. Une même machine optimale garantit la borne pour toutes les politiques comportementales, tous les espaces de graine privés indépendants finis ou probabilisés à fibres de tables mesurables, et tous les mélanges de préparations. Aucune graine partagée avec le simulateur n’est introduite.

Le succès s_q est défini par 1−ε_q, puis prouvé égal à M_q⁻³. Il est strictement positif et q³s_q→1 sur tous les q. Les déficits relatif q⁴(1−s_q/λ_q⁻³) et absolu q⁷(λ_q⁻³−s_q) tendent vers 3γ·pencilEnergy(θ) sur toute la classe q≡7 mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun et toutes les suites divergentes finalement dans la classe sont couverts. λ_q⁻³ reste une référence tensorielle ; aucun modèle causal relaxé distinct n’est affirmé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_022/verification.json) valide **233 modules et 1252 déclarations auditées, dont 38 nouveaux théorèmes**, en deux lots bornés (382.808 s et 545.030 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 341 entrées du jalon021 et les 4976 fichiers historiques protégés sont conservés. Vingt-cinq jalons formels ; toujours 262 affirmations scientifiques.

**L’objectif intégral reste actif.** Le raccord causal D6 est clos ; restent dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et formalisation exhaustive des affirmations historiques, notamment formats IG généraux, autres nombres de tours/états, exigences pondérées et anciennes conjectures réfutées. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite de degré six restent compilés. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : optimalité spectrale des calendriers et minoration causale — 13 octobre 2026

**La valeur spectrale des calendriers est compilée, supports singuliers inclus.** Pour tout ensemble fini non vide de labels et trois fonctions de blocs dans Fin16, A compte exactement leurs intersections avec multiplicité. Une même famille de vraies lois normalisées, supportées sur chaque bloc occupé, garantit à chaque label un produit de poids au moins ν(A)⁻³. Toute autre famille normalisée a au moins un label dont le produit est au plus ν(A)⁻³. La norme est le vrai maximum sur trois profils indépendants non négatifs de somme des cubes1, coordonnées nulles comprises.

La borne nécessaire utilise une identité AM–GM cubique et la normalisation des lignes, sans hypothèse de support. Pour l’atteinte, une variation additive et sa normalisation cubique donnent une condition nécessaire valable au bord. La positivité et les équations de stationnarité de chaque vrai maximiseur d’un tenseur strictement positif sont démontrées. Les poids d’incidence proposés sont complétés en lois sans diminuer les poids utiles. La régularisation positive rationnelle, la compacité des lignes et la continuité de la vraie norme traitent ensuite cellules nulles, supports disjoints, blocs vides et arêtes parallèles. Aucun label ni état supplémentaire n’est introduit.

Tout tenseur entier D6 est ainsi réalisé spectralement, pour tout q naturel, y compris0. Depuis les vrais transcripts aux actions nulles, Lean prouve également **1−M_q⁻³≤d6WorstCaseError(q,M)** pour toute machine, puis **1−M_q⁻³≤ε_q** pour le minimax original. Ce sont des minorations opérationnelles ; l’égalité n’est pas encore conclue.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_021/verification.json) valide **225 modules et1214déclarations auditées, dont57nouveaux théorèmes**, en deux lots bornés (384.542 s et 521.319 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les322entrées du jalon020 et les4976fichiers historiques protégés sont conservés. Vingt-quatre jalons formels ; toujours262affirmations scientifiques.

**Restent le transport contrôlé des actions et l’inégalité opérationnelle opposée**, nécessaires à ε_q=1−M_q⁻³ et à l’interprétation causale des limites inverses cubiques. Dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques restent également ouverts. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : forme normale causale et réalisation des calendriers — 13 octobre 2026

**La forme normale causale aux actions constantes est compilée.** Lean relie d’abord la probabilité du transcript original à la somme exacte des chemins d’états cachés. Pour toute machine sur des alphabets finis et un type d’état fini non vide, un encodeur déterministe et des redirections après émission donnent une même machine calendaire qui améliore simultanément les succès de tous les labels. Le succès calendaire est le produit exact de trois poids d’incidence.

L’élagage déplace les émissions hors bloc vers un représentant du bloc occupé, sans division. Il conserve la normalisation, augmente tous les poids utiles et couvre les blocs de masse initiale nulle. Les blocs vides gardent une ligne arbitraire normalisée. Aucune mémoire ni lecture du label n’est ajoutée aux transitions.

Pour tout q naturel, y compris 0, toute machine D6 admet un calendrier supporté dont les erreurs aux actions nulles sont label par label inférieures ou égales aux siennes. Tous les succès calendaires sont au moins 1−son erreur maximale originale. Le calendrier donne un vrai tenseur naturel de masse16q+10 ; réciproquement tout tenseur de ce domaine est réalisé par une bijection entre labels et cellules avec leurs multiplicités.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_020/verification.json) valide **213 modules et 1157 déclarations auditées, dont 32 nouveaux théorèmes**, en deux lots bornés (375.425 s et 485.603 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 307 entrées du jalon019 et les 4976 fichiers historiques protégés sont conservés. Vingt-trois jalons formels ; toujours 262 affirmations scientifiques.

**La formule spectrale et le transport contrôlé restent ouverts.** La domination prouvée ici concerne les actions constantes, en particulier nulles ; elle n’affirme pas encore une domination pour toutes les politiques. Restent atteinte spectrale sur supports singuliers, transport causal des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : graines indépendantes et testeur déterministe maximal — 13 octobre 2026

**La réduction exacte des testeurs est compilée.** Pour toute politique comportementale à trois tours, Lean construit une loi sur les tables déterministes, dépendant seulement de cette politique. Pour toute machine et tout label, le transcript complet est exactement le mélange de ses transcripts déterministes selon cette même loi. Les tables incluent tous les historiques, même ceux de probabilité nulle.

Une exécution explicite conserve la graine privée finie dans la mémoire du testeur, avec indépendance vis-à-vis de l’initialisation et des tirages de la machine. Tout espace probabilisé de graine, même infini, est également couvert pour un programme vers les tables dont toutes les fibres sont mesurables : la loi projetée et l’identité intégrale des probabilités de transcript sont démontrées. La machine reçoit toujours seulement temps, état et action.

Pour tout q naturel, y compris 0, et toute machine D6 à seize états, **sup comportemental = maximum déterministe = sup des programmes à graine indépendante**, pour tout espace probabilisé fixé. Un label et une table déterministe atteignent la valeur ; une graine constante les réalise. Il s’agit d’une égalité des erreurs maximales, sans construction revendiquée d’une politique comportementale équivalente à chaque mélange fixé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_019/verification.json) valide **204 modules et 1125 déclarations auditées, dont 34 nouveaux théorèmes**, en deux lots bornés (375.578 s et 459.418 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 292 entrées du jalon018 et les 4976 fichiers historiques protégés sont conservés. Vingt-deux jalons formels ; toujours 262 affirmations scientifiques.

**La réduction spectrale opérationnelle reste ouverte.** Restent forme normale causale, optimalité spectrale avec composantes et zéros, transport des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. Courbure au bord, majorant universel q⁻³, PB global D6 et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : limites inverses cubiques et contrat causal — 13 octobre 2026

**Les conséquences tensorielles inverses cubiques et les fondations du contrat causal sont compilées.** Les vrais minima M_q et λ_q sont strictement positifs pour tout q naturel, y compris0, et M_q/q→1 sur tous les q. Avec C=γ·pencilEnergy(θ), γ=2025/524288, Lean prouve **q⁴(1−M_q⁻³/λ_q⁻³)→3C** et **q⁷(λ_q⁻³−M_q⁻³)→3C** sur toute la classe q≡7mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun contrôle les deux expressions ; toute suite naturelle divergente finalement dans la classe est couverte. Les factorisations et non-annulations sont démontrées.

Le modèle causal définit de vraies lois finies normalisées du transcript complet : trois tours, action avant observation, encodeur lisant le label une seule fois, noyaux recevant seulement temps externe, état et action, seize états comptant toute mémoire persistante, tirages privés frais et politiques comportementales adaptatives indépendantes. Le minimax est défini par infimum sur une machine commune puis supremum sur labels et politiques. Ses bornes0≤ε≤1, l’identité TV=1−probabilité du transcript idéal sous politique déterministe et la borne pour tout mélange de préparations sont prouvées.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_018/verification.json) valide **195 modules et1091déclarations auditées, dont35nouveaux théorèmes**, en deux lots bornés (387.392 s et 436.563 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les278entrées du jalon017 et les4976fichiers historiques protégés sont conservés. Vingt et un jalons formels ; toujours262affirmations scientifiques.

**Le raccord opérationnel reste ouvert.** Les deux limites précédentes sont des expressions tensorielles ; aucune égalité du succès causal avec M_q⁻³ n’est supposée ou conclue. Restent réduction des testeurs à graine indépendante persistante aux politiques comportementales, forme normale causale, formule spectrale et transport des actions, dérivées/hessienne explicites et autres conséquences arithmétiques/de rigidité, ainsi que le rattrapage exhaustif des affirmations historiques. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

## Lean : vraie limite des minima et degré six — 13 octobre 2026

**La vraie limite des minima tensoriels sur toute la classe q≡7mod45 est compilée.** Pour θ dans l’intervalle isolant et thetaPoly(θ)=0, Lean prouve **q³(M_q−λ_q)→(2025/524288)·pencilEnergy(θ)**, et le polynôme minimal de cette limite sur ℚ a exactement le degré six. Pour tout ε>0, un seuil commun couvre tous les q naturels de cette classe ; toute suite naturelle divergente finalement dans la classe a la même limite. L’énoncé final ne suppose ni choix de minimiseurs, ni profil, ni couplage, ni positivité des cellules, ni cluster ou limite de Taylor.

La majoration utilise des paramètres rationnels dans l’intervalle isolant et une régularisation rationnelle positive dont la borne énergétique approche celle du candidat. Un entier D=45m>0 efface tous les dénominateurs. La graine canonique d’indice k%m, augmentée de (k/m) incréments naturels, donne un vrai tenseur entier au paramètre97+45k avec masse16q+10, support central, marges totales q/q+1 et profil exactement charge. Un numérateur dépendant d’un résidu fini divisé par q tend vers zéro : les cellules convergent sur toute la suite. La majoration positive et la minoration globale PB ferment ensuite la limite effective.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_017/verification.json) valide **188 modules et 1056 déclarations auditées, dont 42 nouveaux théorèmes**, en deux lots bornés (393.406 s et 419.243 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les265entrées du jalon016 et les4976fichiers historiques protégés sont conservés. Vingt jalons formels ; toujours262affirmations scientifiques.

**L’objectif intégral reste actif.** PB global et la limite des vrais minima D6 sont clos ; restent la correspondance explicite des dérivées/hessienne dans les coordonnées cubiques, le raccord opérationnel causal, les conséquences arithmétiques et de rigidité, et le rattrapage exhaustif des affirmations historiques. La preuve de limite suit une voie polynomiale exacte, sans revendiquer la formalisation de dérivées non encore énoncées. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : limite effective des normes à couplage central positif — 13 octobre 2026

**La majoration et l’égalité de limite pour les vrais tenseurs à limite centrale positive sont compilées.** Pour toute suite naturelle q_n→∞ et toute suite de couches réelles ou entières finalement non négatives, centrales et de marges totales q_n+highIndicator, si leurs cellules divisées par q_n convergent vers C et leurs erreurs de première couche vers δ, et si chaque cellule centrale fusionnée de C est strictement positive, alors **q_n³(ν(A_n)−λ_qn)→γ·energy(C,δ)**, avec γ=2025/524288. La faisabilité de C, la minoration commune des cellules, la borne des profils, la compacité des amplitudes des vrais maximiseurs, leur centrage limite et la finitude de l’énergie sont démontrées. L’identité exacte des amplitudes et des trois contraintes de cubes contrôle le reste cubique ; aucune limite de Taylor, intériorité initiale, inversion ou symétrie des maximiseurs n’est supposée. Une extraction appliquée à chaque sous-suite qui violerait la borne ferme la majoration de toute la suite. La borne inférieure reste valable sur les faces singulières ; l’égalité de limite de ce jalon requiert explicitement la positivité centrale de C.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_016/verification.json) valide **180 modules et 1014 déclarations auditées, dont 31 nouveaux théorèmes**, en deux lots bornés (393.871 s et 394.245 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 250 entrées du jalon 015 et les 4976 fichiers historiques protégés sont conservés. Dix-neuf jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** La minoration asymptotique globale des vrais minima est compilée, mais leur majoration vers la constante précise requiert encore l’approximation positive rationnelle du candidat et une récupération entière au profil exact. L’identité explicite de dérivées/hessienne dans les coordonnées cubiques reste distincte de la voie polynomiale exacte utilisée ici. Limite complète des minima, raccord causal, conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : extraction des minimiseurs et minoration asymptotique globale — 13 octobre 2026

**L’extraction depuis les vrais minimiseurs et la minoration asymptotique globale sont compilées.** Pour toute suite naturelle q_n→∞, des minimiseurs effectifs sont choisis et alignés sur les labels canoniques. Une sous-suite conserve exactement un profil δ de la famille finie ; les deux couches divisées par q_n et le vrai écart q_n³(M_qn−λ_qn) convergent simultanément. La faisabilité du couplage limite C est déduite des cellules et des marges, cellules limites nulles incluses. Toutes les conditions CP du profil entier sont démontrées, puis reliées à un plan réalisant δ. Les vrais tests donnent energy(C,δ)≤L/γ, et PB impose γE_*≤L pour q_n≡7mod45 finalement, avec γ=2025/524288 et E_*=pencilEnergy(θ), θ la racine isolée du certificat. En appliquant cette extraction à toute sous-suite qui violerait la borne, Lean prouve : **pour tout ε>0, il existe Q tel que pour tout q≥Q avec q≡7mod45, q³(M_q−λ_q)>γE_*−ε**. Ce dernier énoncé ne suppose ni profil, ni centralité, ni couplage faisable, ni convergence de minimiseurs.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_015/verification.json) valide **171 modules et 983 déclarations auditées, dont 24 nouveaux théorèmes**, en deux lots bornés (399.049 s et 373.206 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 236 entrées du jalon 014 et les 4976 fichiers historiques protégés sont conservés. Dix-huit jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Restent la majoration asymptotique à limite centrale positive, le contrôle supérieur des amplitudes des maximiseurs et la correspondance hessienne, la récupération entière au profil exact et la limite complète. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Courbure globale au bord et majorant C0/q³ restent validés. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : vrais tests asymptotiques et minoration des clusters — 12 octobre 2026

**Les vrais tests tensoriels et leur limite variationnelle sont compilés.** Une expansion exacte en amplitudes donne les termes linéaire, quadratique et le reste cubique. Le centrage pondéré et trois normalisations indépendantes construisent des tests finalement admissibles. La correction de chaque normalisateur provient de N³U=1, sans dérivée supposée. Pour toute suite centrale équilibrée dont les cellules fusionnées divisées par q et les profils de première couche convergent vers un couplage explicitement faisable C et un profil δ, et tout potentiel centré p, les valeurs des tests multipliées par q³ convergent vers γ·objective(C,δ,p), γ=2025/524288. Les tests sont effectivement dominés par la vraie norme. Tout cluster fini L de q³(ν(A_q)−λ_q) impose energy(C,δ)≤L/γ dans EReal, y compris lorsque C est singulier ou comporte des cellules nulles. Le résultat vaut le long de toute suite naturelle divergente, sous-suites comprises.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_014/verification.json) valide **162 modules et 959 déclarations auditées, dont 48 nouveaux théorèmes**, en deux lots bornés (394.441 s et 345.199 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les221entrées du jalon013 et les4976fichiers historiques protégés sont conservés. Dix-sept jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** La faisabilité du couplage limite est encore une hypothèse explicite du théorème de cluster ; les suites ne sont pas encore extraites des vrais minimiseurs. Restent extraction compacte, faisabilité des couplages et profils limites, majoration asymptotique à limite positive, correspondance hessienne, récupération entière et limite complète sur q≡7mod45. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : équilibre individuel et famille finie des profils — 12 octobre 2026

**La stabilité structurelle uniforme des tenseurs proches est compilée.** Pour tout K≥0, au-delà d’un seuil commun, tous les tenseurs entiers de masse 16q+10 avec ν(A)−λ_q≤K/q³ ont exactement les degrés q et q+1 dans leurs groupes dérivés six/dix. Des permutations indépendantes construites les alignent sur les labels canoniques, en conservant masse, norme et marges. Le support canonique central et les deux couches effectives sont déduits, sans équilibre ou positivité des cellules supposés.

Le test polynomial à un mode donne un gain ≥sV/2. Ses résidus vérifient ρ_i²≤131072K/q² ; tout degré entier incorrect impose |ρ_i|≥1/8 pour q≥48. Après équilibre, l’identité stationnaire donne δ_i²≤33554432K pour chaque coordonnée du profil de première couche. Les tables 45δ sont entières pour tout q ; leurs bornes définissent une même famille finie indépendante de q. Tous les vrais minimiseurs entiers sont couverts. Aucune congruence n’est nécessaire pour cette étape de stabilité.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_013/verification.json) valide **153 modules et 911 déclarations auditées, dont 59 nouveaux théorèmes**, en deux lots bornés (388.658 s et 315.771 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 205 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Seize jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Restent Taylor, hessienne, contrôle des couplages limites singuliers, extraction compacte, faisabilité des profils limites et récupération pour la limite tensorielle complète. La stabilité ne fournit pas une minoration de toutes les cellules des tenseurs proches ; cette hypothèse reste explicite dans la localisation des maximiseurs. Raccord causal, conséquences et rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : séparation des niveaux et centralité dérivée — 12 octobre 2026

**La séparation des niveaux et la centralité globale dans les groupes dérivés sont compilées.** Pour tout K≥0, au-delà d’un seuil commun à tous les q et tenseurs entiers de masse 16q+10 avec ν(A)−λ_q≤K/q³, les opérateurs de lissage construits ne mélangent aucun niveau bas et haut. Les labels du tenseur initial sont répartis en six bas et dix hauts par mode, avec sommes exactes de degrés 6q et 10(q+1). Toute cellule des couches zéro ou trois est nulle. Le résultat couvre simultanément tous les vrais minimiseurs entiers.

La normalisation de trois profils indépendants, y compris un mode nul, est compilée. Pour q≥40, l’écart scalaire bas/haut vaut au moins 45/(1024q). La finitude des matrices fournit un seuil uniforme excluant les mélanges ; leurs actions transposées sur les marges sont prouvées. Une cellule extérieure de masse au moins un force une perte de norme ≥(45/1024)²/(4q²), incompatible avec K/q³ à grand q. Les groupes, leur comptage, leurs moments de degrés et la centralité sont des conclusions du constructeur, sans équilibre individuel ou support central supposés.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_012/verification.json) valide **142 modules et 852 déclarations auditées, dont 62 nouveaux théorèmes**, en deux lots bornés (402.716 s et 280.615 s). Aucun avertissement, sorry, admit ou nouvel axiome. Les 186 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Quinze jalons formels, toujours 262 affirmations scientifiques.

**Le point 2 complet reste ouvert.** Il faut encore aligner les groupes dérivés sur les labels canoniques, prouver l’équilibre individuel des degrés et borner les profils de première couche, puis achever Taylor, extraction et récupération. La centralité démontrée porte sur les groupes construits ; l’équilibre central complet n’est pas revendiqué. Raccord causal, conséquences et rattrapage historique restent ouverts. Manuscrit et PDF inchangés, priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : lissage fini, adjoints et défaut cubique — 12 octobre 2026

**Le lissage fini effectif est compilé.** Toute trajectoire d’équilibrage de marges naturelles initialement dans [q−N,q+N] comporte au plus24N²pas, avec écarts entre2et2N. Les mots, leurs opérateurs tensoriels et leurs matrices appartiennent à des familles finies indépendantes de q. Pour tout K≥0, une même famille équilibre tous les tenseurs entiers de masse16q+10 avec ν(A)−λ_q≤K/q³, pour tous les q≥6. Le tenseur lissé conserve masse, non-négativité et marges entières ; sa norme diminue et ses six marges q et dix marges q+1 par mode sont déduites.

L’adjoint exact, dans l’ordre de composition correct, est compilé. Ses matrices sont bistochastiques ; tous leurs coefficients positifs ont une minoration positive commune. Les sommes des cubes des trois modes diminuent sur tout profil non négatif, coordonnées nulles incluses. Lean prouve les identités polynomiales de variance et de défaut cubique pondéré, et le défaut quantitatif d’une ligne mélangeant deux coordonnées séparées. Le test scalaire du tenseur équilibré est ramené au tenseur original, avec le véritable λ_q dans l’inégalité.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_011/verification.json) valide **128 modules et790déclarations auditées, dont64nouveaux théorèmes et une instance de finitude**, en deux lots bornés (494.952s et 273.661s). Aucun avertissement, sorry, admit ou nouvel axiome. Les169entrées du jalon précédent et les4976fichiers historiques protégés sont inchangés. Quatorze jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Il faut encore exclure les mélanges entre niveaux pour q assez grand, puis prouver centralité et équilibre individuel de tous les tenseurs proches, borner les profils de première couche et achever Taylor, extraction et récupération. Raccord causal, conséquences et rattrapage historique restent ouverts. Courbure au bord et majorant C0/q³ demeurent validés. Manuscrit/PDF inchangés ; priorité historique non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : localisation des maximiseurs et offsets des marges — 12 octobre 2026

**La localisation des maximiseurs et la première étape globale de stabilité sont compilées.** Pour un tenseur central équilibré à cellules ≥κq et profil borné par R, tout maximiseur est à distance O(q⁻²) du test scalaire en coordonnées cubiques, sans intériorité supposée. Une limite centrale strictement positive fournit la minoration uniforme et place finalement tous les maximiseurs dans le même domaine 1/64<p_ti≤1. Lean prouve aussi 0≤λ_q−q−5/8≤2/q pour q≥6 et q(λ_q−q−5/8)→2025/16384.

Pour tout tenseur réel non négatif de masse n>0, chaque mode satisfait Σ_i(d_i−n/16)²≤32n(ν(A)−n/16), marges nulles comprises. Donc, pour tout K≥0, tout entier q≥6 et tout A entier avec ν(A)−λ_q≤K/q³, Σ_i(d_i−q)²≤832(2+K)+25/4. Les tables des offsets de marges totales appartiennent à une famille finie commune, sans support central ou équilibre individuel supposés. Cette famille concerne les marges totales ; les profils de première couche restent à contrôler.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_010/verification.json) valide **116 modules, 725 déclarations auditées dont 39 nouveaux théorèmes**, en deux lots bornés (504.803s et 205.169s). Chaque module est recompilé ; sources, objets et journaux sont contrôlés avant reprise et après chaque lot. Aucun avertissement, sorry ou nouvel axiome. Les155entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Treize jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaines obligations : matrices de lissage finies, exclusion du mélange entre niveaux, centralité et équilibre de tous les tenseurs proches, bornitude des profils de première couche, Taylor, extraction et récupération pour la limite complète. Raccord causal, conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : courbure globale au bord et majorant de norme en q⁻³ — 12 octobre 2026

**La courbure globale et le majorant effectif sont compilés.** Pour tout entier q≥7200, sans restriction de congruence, Lean prouve 0≤M_q−λ_q≤C0/q³ pour les véritables minima tensoriels, avec C0=64·1800·16²·48²·47·2880²=26488523603312640000. La courbure porte sur trois vecteurs ℓ3 indépendants et tout leur domaine fermé, coordonnées nulles comprises. Le graphe central, sa coercivité, la tangente exacte et le résidu d’ordre1/q sont démontrés ; les hypothèses de masse, marges, support, positivité q/7200 et erreurs<2880 sont déduites du constructeur entier universel. La constante du manuscrit est conservée.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_009/verification.json) valide **107 modules, 686 déclarations auditées dont 57 nouveaux théorèmes**, en deux lots bornés (437.888s et 147.432s). Chaque module est recompilé ; sources, objets et journaux du premier lot sont contrôlés avant reprise. Aucun avertissement, sorry ou nouvel axiome. Les138entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Douze jalons formels, toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaines obligations : stabilité des maximiseurs, estimations de Taylor, extraction et récupération, puis limite complète. Le raccord causal, les conséquences et le rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : construction entière uniforme après arrondi — 12 octobre 2026

**Pour tout q≥7200, un véritable tenseur entier de masse16q+10 est construit avec marges totales q/q+1 et support central.** Ses cellules de couche sont naturelles, non négatives et au moins q/7200 sur chaque cellule permise. L’erreur de chacune des4096cellules fusionnées au tenseur relaxé de référence et l’erreur de chacun des48degrés de première couche sont strictement inférieures à2880. Le constructeur couvre tous les q≥7200, sans restriction de congruence ni recherche bornée de résidus, avec restes et déficits nuls inclus.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_008/verification.json) valide **95modules,629déclarations auditées dont46nouveaux théorèmes**, en deux lots bornés (444.655s et 110.863s). Les entrées et les objets compilés du premier lot sont contrôlés avant la reprise ; chaque module est effectivement recompilé. Aucun avertissement, sorry ou nouvel axiome. Les125entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Le registre contient onze jalons formels et toujours262affirmations scientifiques.

**Le majorant de norme en q⁻³ n’est pas encore compilé.** Prochaine étape : courbure globale jusqu’au bord, puis gradient résiduel et majorant, avant stabilité, Taylor, extraction et récupération. Le point2 complet, le raccord causal, les conséquences et le rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : équivalence CP pour tous les profils D6 — 12 octobre 2026

**Pour tout q naturel tel que q≡7mod45 et tout profil réel δ, les conditions CP explicites sont équivalentes à l’existence d’un véritable plan entier central réalisant δ.** La suffisance ne suppose ni grand q, ni profil canonique, ni degrés strictement positifs, ni symétrie. Les affectations finies et les calendriers à trois modes sont construits avec comptes nuls inclus. Les plans sont raccordés au vrai domaine tensoriel entier et au minimum M_q. Ce résultat porte sur la famille D6, sans assertion CP générale à tout format ou horizon.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_007/verification.json) passe en 542.097s : **87 modules, 583 déclarations auditées dont 22 nouveaux théorèmes**, sans avertissement, sorry ni nouvel axiome. Les 113 entrées du jalon précédent et les 4976 fichiers historiques protégés sont conservés. Le registre contient dix jalons formels et toujours 262 affirmations scientifiques.

**Le point2 complet et le rattrapage intégral restent ouverts.** Prochaine étape : réparation entière des marges après arrondi pour tous les q≥7200, puis majorant uniforme en q⁻³, courbure, stabilité, Taylor, extraction et récupération. Le raccord causal et les conséquences restent à formaliser. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

## Lean : identité exacte de la relaxation scalaire — 12 octobre 2026

**Pour tout q≥6, le véritable minimum relaxé λ_q est égal au maximum scalaire et à la norme du tenseur central de référence.** La minoration utilise un vrai test ℓ3 à deux niveaux sur toutes les couches0à3 ; le minimiseur équilibré est construit, sans symétrie ou support central supposés. La majoration découle d’un certificat AM–GM pondéré contre tous les vecteurs indépendants admissibles, y compris au bord. Les marges pondérées stationnaires sont calculées exactement. Lean prouve aussi q+5/8≤λ_q≤q+1 pour q≥6 et λ_q/q→1.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_006/verification.json) passe en 513.589s : **81modules,561déclarations auditées dont37nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les102entrées du jalon précédent et les4976fichiers historiques protégés sont conservés. Le registre contient neuf jalons formels et toujours262affirmations scientifiques.

**Le point2 complet reste ouvert.** Prochaine obligation : construire un majorant entier uniforme d’ordre q⁻³, puis prouver courbure, stabilité, Taylor, extraction et récupération pour conclure la limite complète. CP général, raccord causal et rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

## Lean : relaxation tensorielle à marges équilibrées — 12 octobre 2026

Les permutations indépendantes des étiquettes préservent la véritable norme multilinéaire ; leurs mélanges convexes la contractent. Chaque transfert entier d’une unité de marge est réalisé par un tenseur réel non négatif conservant la masse et les marges entières. La décroissance stricte des carrés naturels donne une chaîne terminante sans borne de recherche. Les niveaux q/q+1 et les comptes six bas/dix hauts sont déduits des degrés, sans alignement de catégories supposé. **Le vrai minimum relaxé λ_q est atteint par un tel tenseur équilibré pour tout q naturel.**

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_005/verification.json) passe en 509.465s : **75modules,524déclarations auditées dont24nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les93entrées du jalon précédent et les4976fichiers historiques protégés restent inchangés. Le registre contient huit jalons formels et toujours262affirmations scientifiques.

**L’identification de λ_q au maximum scalaire reste ouverte** : il faut encore prouver la minoration par les couches et la norme exacte du tenseur de référence. CP général, majorant entier en q⁻³, courbure, stabilité, Taylor, récupération, limite complète, raccord causal et rattrapage historique restent ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

## Lean : véritables minima tensoriels et maximiseur scalaire — 12 octobre 2026

La norme multilinéaire ℓ3 porte désormais sur trois vecteurs indépendants ; son maximum est atteint et continu en les4096coefficients. Les véritables domaines entiers de masse16q+10 et leur relaxation conservant les marges entières ont des minima atteints, avec λ_q≤M_q. Les plans CP sont reliés à ces tenseurs. Le maximiseur scalaire est construit, unique et global pour q≥6 ; Lean prouve q(t_q−1)→45/128 sans supposer sa stationnarité. Le tenseur central de référence est admissible et donne λ_q≤q+1.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_004/verification.json) passe en 507.843s : **71modules,500déclarations auditées dont84nouveaux théorèmes**, sans avertissement,sorry ni nouvel axiome. Les78entrées du jalon PB et les4976 fichiers historiques protégés restent inchangés. Le registre contient sept jalons formels et toujours262affirmations scientifiques.

**La formule identifiant le vrai minimum relaxé au maximum scalaire reste à démontrer.** CP général, majorant entier en q⁻³, courbure, stabilité, Taylor, récupération, limite complète, raccord causal et rattrapage historique restent ouverts. Prochaine étape : contraction lors de l’équilibrage des marges et réduction de la relaxation aux deux couches. Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, tout local, sans commit ni publication.

## Lean : PB D6 global et minimum atteint — 12 octobre 2026

PB D6 compare désormais tous les profils satisfaisant les conditions CP de degrés explicites, contre tous les couplages admissibles, y compris singuliers et d’énergie infinie. Les conditions sont aussi déduites des véritables plans entiers `RealizesProfile`, sans centrage ajouté comme hypothèse. Le profil canonique atteint le minimum global sur les profils réalisés pour tout **q≥97, q≡7 mod45**. Les transferts et clones sont construits ; aucune accessibilité `ProfileMoves` ni recherche bornée de profils n’est supposée.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_003/verification.json) passe en 431.725 s : **61 modules, 416 déclarations auditées dont 68 nouveaux théorèmes**, sans avertissement, sorry ou nouvel axiome. Les 62 entrées du jalon précédent et les 4 976 fichiers historiques protégés sont conservés. Manuscrit et PDF restent inchangés ; priorité historique non établie.

**CP général, la limite tensorielle complète et le rattrapage intégral restent ouverts.** Prochaine étape : définir les véritables domaines tensoriels, leurs maxima et minima, puis démontrer les estimations analytiques du raccord. La construction CP générale, la réduction causale et les conséquences restent dans le périmètre. Voir [le plan](FORMALIZATION_PLAN.md). Objectif actif ; tout local, sans commit ni publication.

## Lean : équilibrages terminants et clones entiers — 12 octobre 2026

Le dual centré est relié au dual non restreint pour les charges centrées et marges normalisées. Les transferts entre modes terminent sans borne de recherche et conservent rationalité, non-négativité, effectifs et contraintes linéaires. Un facteur entier positif efface tous les dénominateurs ; des partitions finies réalisent les populations. Sur ces clones, les degrés de chaque bloc sont équilibrés par une chaîne terminante conservant bornes, sommes de degrés et certificat énergétique. La construction composée et les lemmes de comptes à deux niveaux sont compilés.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_002/verification.json) passe en 388.496s : 49 modules et 348 déclarations auditées, dont 87 nouvelles (83 théorèmes et quatre constructeurs), sans avertissement, sorry ou nouvel axiome. Les sources des jalons précédents, le manuscrit et le PDF sont conservés. **PB global et la limite tensorielle restent ouverts dans Lean** : il faut spécialiser les comptes à D6, identifier le quotient canonique et raccorder tous les profils CP, puis prouver les estimations asymptotiques. Objectif intégral actif ; tout local, sans commit ni publication. Voir [le plan](FORMALIZATION_PLAN.md).

## Rattrapage Lean : agrégation, levage et réplication — 12 octobre 2026

La nouvelle consigne est enregistrée dans AGENTS.md : achever le rattrapage formel avant de reprendre les recherches, puis formaliser en Lean avant chaque commit de recherche. Le [plan complet](FORMALIZATION_PLAN.md) conserve PB global, la limite tensorielle et les autres obligations historiques ; aucun jalon partiel ne clôt cet objectif.

Le levage uniforme et l’agrégation sont maintenant compilés pour des partitions finies quelconques, avec catégories absentes, support et marges de chaque couche. Une identité de variance donne l’égalité des énergies EReal et l’équivalence constructive des certificats. La réplication est réversible aux seuils R/sR pour tout entier s>0. Le raccord au certificat canonique D6 est compilé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_001/verification.json) passe en 356.303s :36modules,261déclarations auditées dont47nouvelles, sans avertissement,sorry ni nouvel axiome. Les sources Lean préexistantes, le manuscrit et le PDF sont conservés. **PB global et la limite q³(Mq−λq)→C restent ouverts dans Lean.** Prochaines obligations : dual physique général non restreint, symétrie des modes et équilibrage rationnel terminant, puis fermeture PB et estimations asymptotiques. Tout reste local ; objectif actif, aucun nouveau résultat de recherche ni commit. Détails : [session](../../experiments/lean_global_20261012/session.md).

Version locale **0.3**, 12 octobre 2026. Les versions de Lean, Mathlib et des neuf dépendances restent celles du jalon0.2. Les dix-sept sources Lean préexistantes sont intactes. Douze modules s’ajoutent à la chaîne.

## Portée du jalon profils

[profile_realization_certificate](DegreeSix/ProfilesMain.lean) donne une racine réelle θ du certificat, le couplage D6 admissible de valeur E, le degré six de C=ΓE, la réalisation entière du **même profil de charges** pour tout q≥97, q%45=7, et des couplages régularisés strictement positifs dont l’énergie est majorée par E/(1−η). Ce théorème d’existence n’a aucune hypothèse analytique importée.

**Ce jalon ne termine ni PB global ni l’asymptotique des normes spectrales.** La réalisation CP prouvée est celle du profil canonique, pas la caractérisation de tous les profils. La relation `ProfileMoves` décrit seulement des chaînes finies de mélanges de profils avec leurs permutations autorisées. Aucun théorème ne prétend que tout profil CP appartient à cette relation vers le profil canonique; le passage par populations et clones demeure indispensable dans la preuve analytique.

| Module ajouté | Conclusion compilée |
|---|---|
| `ProfileComparison` | Convexité conjointe par témoins de majoration universels; faisabilité des mélanges; F(B,δ)≥‖δ‖²/3 pour tout δ centré et tout B admissible, même singulier |
| `ProfileSymmetry` | Réindexation des sommes, marges, centrage et énergie; témoins admissibles pour les mélanges avec permutations respectant types et support |
| `ProfileBalancing` | Comparaison de toute chaîne finie construite; poids rationnel transférant une unité; décroissance stricte des carrés; identification universelle des marques hautes équilibrées de total4 |
| `PopulationComparison` | Charges de catégories arbitraires fixées, populations réelles, marges de chaque couche; convexité conjointe et dilation des certificats de majoration |
| `IntegerPlan` | Plans finis de cellules à multiplicités naturelles; tensorisation non négative et entière, marges exactes et support |
| `IntegerData` | Graine q97 de74cellules distinctes et incrément45 de66cellules; 192marges et supports contrôlés par le noyau |
| `IntegerProfiles` | Réalisation canonique à q=97+45k pour tout k naturel, puis pour tout q≥97 de la classe7mod45 |
| `ProfileRegularization` | B₀ admissible et strictement positif sur toutes les cellules autorisées; 2700B₀ a cellules5/21; majoration variationnelle de la régularisation sans inverse |
| `AsymptoticBridge` | Γ=c²/32, rescaling exact du polynôme de Taylor, bornes conditionnelles des valeurs d’adhérence, récupération conditionnelle et union finie des60résidus |
| `ScalarAsymptotics` | Identité exacte de stationnarité; borne |q(t−1)−45/128|≤7/q et limite scalaire sous les hypothèses explicites de stationnarité et d’intervalle |
| `ProfilesMain`, `ProfilesAudit` | Certificat non conditionnel reliant D6, CP canonique et régularisation; audit des82nouveaux théorèmes et des2constructeurs de comparaison |

`EnergyBound B δ R` signifie **pour tout potentiel centré p**, objective(B,δ,p)≤R. Sa correspondance avec energy(B,δ)≤R est prouvée dans EReal. Les témoins de convexité ne supposent donc ni atteinte d’un infimum, ni échange inf/sup, ni finitude des énergies de tous les concurrents. Les catégories absentes ne sont pas divisées dans `PopulationComparison`; l’équivalence avec le problème étiqueté n’est pas encore démontrée.

`RealizesProfile q δ A` impose support central, degrés naturels de couche1 égaux à d*(q)+δ, et degrés totaux q/q+1 à chaque étiquette. `planTensor_margin`, `planTensor_integral` et `canonical_integer_tensor` relient la liste au véritable tableau étiqueté. Le seuil97 suffit; sa minimalité n’est pas revendiquée. La graine et l’incrément sont retranscrits depuis le constructeur historique, avec comparaison d’empreinte et génération déterministe.

Le raccord scalaire suppose q≥1, 1≤t≤1+1/q et S(q,t)=0. Ces hypothèses donnent une borne quantitative, puis q(t−1)→45/128 lorsque q→∞. L’existence et la caractérisation du maximiseur scalaire du manuscrit restent à raccorder. `compared_cluster_lower_bound` suppose un filtre non trivial, un couplage limite admissible, une chaîne de comparaison construite, et pour chaque potentiel centré la convergence et la domination des tests. `recovery_squeeze` suppose des majorants réalisants à précision arbitraire. Ces hypothèses sont affichées dans les signatures; elles ne sont pas déclarées prouvées pour les suites de tenseurs du manuscrit.

Le contrat causal reste inchangé : un encodeur et un transducteur communs à toutes les préparations et politiques, action avant observation, label initial seulement, seize états persistants, horloge externe, aucun label ou historique recopié ni graine persistante gratuite. Ce contrat et l’égalité avec la valeur spectrale ne sont pas encore encodés. Les plans et populations sont des outils mathématiques, sans ajout de mémoire au simulateur.

## Reproduction du jalon0.3

Depuis la racine, dans WSL, avec le compilateur et les dépendances déjà installés :

```bash
python3 -B experiments/lean_profiles_20261012/verify.py
```

Le [rejeu0.3](../../experiments/lean_profiles_20261012/validation_001/verification.json) passe en **328,351s** :29modules et214déclarations, dont84nouvelles, sans avertissement ni axiome ajouté.

Le script recompile séquentiellement29modules, contrôle les générateurs historiques et nouveaux, les versions figées, les empreintes et les axiomes de214déclarations. Chaque commande est plafonnée à540secondes. Les snapshots et sorties sont séparés dans une nouvelle validation; les rapports précédents restent intacts. Les essais de développement et leurs échecs sont conservés. Aucun téléchargement, accès réseau, push ou publication.

Prochaine chaîne à fermer : agrégation/levage et réplication exacte dans PB, terminaison et retour des clones, puis CP général; définition de la norme tensorielle, majorant entier préalable, stabilité, calcul hessien/Taylor, récupération et extraction compacte. La limite q³(Mq−λq)→C demeure une preuve analytique du manuscrit, pas encore une conclusion Lean.

## Jalon antérieur0.2 : couplage à profil fixé

Version locale **0.2**, 12 octobre 2026, sous WSL2. Lean **4.34.1**, Mathlib
`d13f23b723b8a846827a245b89c10fc7d3f11612`; neuf dépendances figées.
Les sources du certificat algébrique 0.1 et ses rapports sont conservés sans modification.

## Résultat formel actuel

[physical_optimal_certificate](DegreeSix/CouplingMain.lean) prouve l’existence
d’un réel θ dans l’intervalle ouvert

\[
2651617505/10^{11}<\theta<2651617507/10^{11}
\]

qui annule `thetaPoly`, avec un couplage étiqueté explicite B*, un potentiel
physique centré p, et les conclusions suivantes :

- B* satisfait toutes les contraintes de faisabilité définies ci-dessous.
- Le potentiel vérifie exactement `laplace B* p = charge`.
- La valeur variationnelle de B* est l’énergie finie `pencilEnergy θ = bᵀP(θ)⁻¹b`.
- Pour **tout** couplage étiqueté admissible B, cette valeur est au plus celle de B.
- L’énergie minimale et son multiple C=2025E/524288 ont chacun un polynôme minimal sur ℚ de degré exactement six.

`fixed_profile_minimum` exprime aussi cette conclusion comme un **minimum
atteint** (`IsLeast`) de l’ensemble des valeurs étendues. L’existence et
l’unicité de la racine isolée proviennent de `physical_root_exists_unique`.
Il ne s’agit donc pas d’un énoncé rendu vrai par une hypothèse de racine impossible.

## Hypothèses et domaine des concurrents

La formalisation de l’optimalité fixe **le profil de charges D6**. Les trois
modes ont chacun seize étiquettes, représentées par `Fin 16`. Les catégories
0,1 sont basses, les catégories 2,3 hautes; 1,3 sont marquées.

| Mode | Bas non marqués | Bas marqués | Hauts non marqués | Hauts marqués |
|---|---:|---:|---:|---:|
| A₀ | 3 | 3 | 9 | 1 |
| A₁ | 3 | 3 | 9 | 1 |
| S | 4 | 2 | 8 | 2 |

Chaque étiquette de ces quatre catégories porte respectivement la charge
`(-4/9, 5/9, -2/15, 13/15)`. Les sommes de charges et celles du potentiel
sont prouvées nulles dans chaque mode.

`Feasible B` contient exactement les conditions suivantes :

1. B est un tableau réel non négatif sur `Fin 2 × Fin 16 × Fin 16 × Fin 16`.
2. L’indice de couche 0 impose exactement un indice haut dans la cellule;
   l’indice 1 en impose exactement deux. Toutes les autres entrées sont nulles.
3. Pour **chaque** couche, mode et étiquette, la marge de couche 0 vaut 2/9
   sur les bas et 1/15 sur les hauts; la marge de couche 1 est son complément à 1.

Les deux couches sont disjointes. Cette représentation décrit un tableau sur
les deux couches centrales de `[16]³`; elle n’impose aucune égalité entre
étiquettes ou entre modes à un concurrent. Elle comprend les tableaux à
coordonnées réelles quelconques, les zéros de support et les faces singulières.
Aucune hypothèse de symétrie, de connexité ou d’inversibilité n’est ajoutée à B.
Les 96 contraintes de marge sont des énoncés universels compilés, au moyen
d’un lemme de sommation sur les catégories; elles ne sont pas remplacées par
une vérification sur quelques cellules représentatives.

L’espace des potentiels est `Fin 3 → Fin 16 → ℝ`, avec somme nulle dans
chaque mode. La définition de la valeur est première :

\[
F(B,δ)=\sup_{q\in U}\left(2δ^\top q-
\sum_{\ell,i,j,k}B_{\ell ijk}[(q_{0i}-q_{1j})^2+
(q_{0i}-q_{2k})^2+(q_{1j}-q_{2k})^2]\right).
\]

Elle prend ses valeurs dans `EReal`, où un supremum non borné vaut réellement
+∞. La preuve couvre donc également les concurrents singuliers et ceux dont
l’énergie est infinie.

Le théorème `fixed_profile_optimal` n’a que deux hypothèses sur θ : appartenir
à l’intervalle ouvert et annuler `thetaPoly`. Non-annulation des dénominateurs,
ordre `0<z,u,w<x<1/2`, relation `zu=xw`, bornes `0<τ<2/5`, positivité des
quatorze masses, marges, centrage, stationnarité et inégalités duales sont
**démontrés**. Ils ne sont pas importés comme hypothèses ou résultats Python.

## Chaîne de preuve

| Source | Contenu vérifié par Lean |
|---|---|
| [Criteria](DegreeSix/Criteria.lean), [FiniteCertificates](DegreeSix/FiniteCertificates.lean) | Irréductibilité modulo 53 puis critère non monique avec primitivité et conservation du degré. |
| [Witnesses](DegreeSix/Witnesses.lean), [Algebra](DegreeSix/Algebra.lean) | Identité d’élimination de degré 24, Gauss, dénominateur non nul et degrés six de θ, E et C. |
| [RealRoot](DegreeSix/RealRoot.lean), [Pencil](DegreeSix/Pencil.lean), [Main](DegreeSix/Main.lean) | Existence et unicité réelle, déterminant, numérateurs, inverse matriciel et certificat algébrique. |
| [CouplingModel](DegreeSix/CouplingModel.lean) | Valeur étendue, forme de Dirichlet, carré complété, critère stationnaire et comparaison duale générale. |
| [CouplingData](DegreeSix/CouplingData.lean) | Populations, étiquettes, quatorze masses, normalisations, tableau du candidat et contrat `Feasible`. |
| [CouplingSigns](DegreeSix/CouplingSigns.lean) | Quinze identités polynomiales positives, ordre des amplitudes, relation critique, équation de τ et masses positives. |
| [CouplingLift](DegreeSix/CouplingLift.lean) | Levage uniforme, toutes les marges et faisabilité, centrage et valeur linéaire de l’énergie. |
| [CouplingStationarity](DegreeSix/CouplingStationarity.lean) | Combinaisons linéaires exactes du système matriciel et de l’équation de τ, puis toutes les équations étiquetées. |
| [CouplingDual](DegreeSix/CouplingDual.lean) | Prix des coûts complets, écarts non négatifs sur chaque cellule et complémentarité du candidat. |
| [CouplingMain](DegreeSix/CouplingMain.lean) | Minimum atteint contre tous les concurrents étiquetés admissibles, et degré six de sa valeur. |
| [Audit](DegreeSix/Audit.lean), [CouplingAudit](DegreeSix/CouplingAudit.lean) | Signatures explicites et dépendances transitives de 63 déclarations algébriques et 67 nouveaux théorèmes. |

Les preuves de signe utilisent des identités de Bernstein sur `[1/40,3/100]`,
qui contient l’intervalle isolant. Chaque polynôme est écrit comme une constante
rationnelle strictement positive plus une somme de produits non négatifs.
Les générateurs Python standard proposent les témoins; `ring`, `positivity`
et les autres tactiques produisent des termes vérifiés par le noyau Lean.

Le dual contient les coûts **complets** du potentiel physique, avec ses
moyennes et sa correction de type. L’identité entre forme de Dirichlet et
coûts, les contraintes de marge et la complémentarité donnent le minorant
pour tout B. La stationnarité et la non-négativité de la forme de Dirichlet
donnent l’égalité au candidat par carré complété; aucune preuve de connexité
n’est nécessaire pour cette égalité.

Les comptages 25 triplets de catégories positifs, 48 admissibles, 2 136 cellules
étiquetées positives et 2 880 admissibles sont aussi contrôlés par un calcul
fini Python exact dans le rejeu. Ces comptages explicatifs ne sont pas des
prémisses des théorèmes Lean.

## Frontière de la formalisation

L’optimalité prouvée est complète **à profil de charges fixé**. L’équilibrage
entre tous les profils (PB), la réalisation entière (CP), la réduction IG,
les estimations de stabilité/courbure et l’identification de C à la limite
`q³(Mq−λq)` restent à formaliser. Il n’est pas revendiqué ici que la comparaison
entre profils ou le résultat causal asymptotique soient déjà compilés dans Lean.
Le noyau exact du Laplacien et le comptage de ses composantes ne sont pas
formalisés dans ce jalon; ils ne sont pas nécessaires au certificat stationnaire.

Le contrat causal du manuscrit — m=16, T=3, r=10, q≡7 mod45, toutes les
préparations et politiques adaptatives, action avant observation, label accessible
seulement à l’initialisation et toutes les mémoires comptées — appartient au
raccord ultérieur. Ce projet traite actuellement son certificat algébrique
et son problème variationnel à profil fixé.

La formalisation n’établit aucune priorité historique.
L’[audit d’antériorité](../../manuscripts/degree_six/prior_art_audit.md) et ses
lacunes sont conservés. Le source LaTeX et le PDF restent inchangés.

## Reproduction locale

Depuis la racine du dépôt, avec l’installation locale déjà présente :

```bash
python3 -B experiments/lean_coupling_20261012/verify.py
```

Ce rejeu **hors ligne** compare les témoins régénérés aux sources, contrôle la
transcription historique et les versions, puis recompile les **17 modules**
séquentiellement, y compris les deux audits. Il sauvegarde les sources, journaux,
paramètres et empreintes dans `experiments/lean_coupling_20261012/validation_NNN/`.
Un seul processus Lean actif, deux fils d’exécution, plafond de **540 secondes
par commande**. Le rapport final est `verification.json`.

Le rejeu algébrique 0.1 reste disponible séparément avec
`python3 -B formal/degree_six/verify.py`; son périmètre est celui des neuf
modules historiques. Les anciens rapports ne sont pas réécrits.

Le compilateur portable est dans `.tools/`, les dépendances et objets compilés
dans `.lake/`; ces dossiers sont exclus de Git. Les versions sont figées par
[lean-toolchain](lean-toolchain) et [lake-manifest.json](lake-manifest.json).
Aucun outil ni dépendance n’a été téléchargé pendant ce nouveau jalon.

Pour reconstruire l’installation après suppression des caches, utiliser
l’[archive officielle Lean 4.34.1](https://github.com/leanprover/lean4/releases/tag/v4.34.1)
`lean-4.34.1-linux.tar.zst`, SHA256
`47bf4bbd78f70c2e9670598ab7124d92b6efb7330ff33e5fbb4030f6fd72e4e4`, extraite
dans `.tools/`. Ajouter `.tools/lean-4.34.1-linux/bin` au PATH. Récupérer
[Mathlib au commit figé](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612)
dans `.lake/packages/mathlib`, puis exécuter `lake update` pour récupérer les
dépendances et leur cache officiel. Seule cette réinstallation demande le réseau.

## Confiance et provenance

Aucun `sorry`, `admit`, axiome ajouté, `native_decide` ou oracle Python dans les
sources finales. Les audits n’autorisent que `propext`, `Classical.choice` et
`Quot.sound`, fondements usuels de Lean/Mathlib. Les objets de Mathlib proviennent
du cache officiel de la version figée; la bibliothèque entière n’a pas été
reconstruite ici. Aucune nouvelle licence du laboratoire n’est introduite.

Les [journaux de session](../../experiments/lean_coupling_20261012/session.md)
conservent les essais, erreurs, commandes et empreintes. Le rejeu final est
distinct des tentatives de développement. Tout reste local, sans publication.
