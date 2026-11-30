# État reprenable — 12 octobre 2026

## Étiquettes distribuées, 30 novembre 2026

FCL-267 donne l’asymptotique optimale à toute longueur pour la cible ternaire uniforme et un encadrement uniforme de l’erreur. Les sous-suites paires et impaires de $2^n\varepsilon_n$ ont des limites distinctes. FCL-268 obtient les mêmes limites sans tirage privé, par deux seuils déterministes sur les bits incidents. [Théorème, protocoles et bornes finies](proofs/switched_parallel_parity.md) · [Audit d’antériorité](literature/switched_parallel_ternary_prior_art.md)

Dans la variante en un usage, un chemin commuté à trois sites sépare les tests. Toutes les coupures admettent trois valeurs communes, le prix géométrique en exclut trois et le mode partagé en réalise deux. Pour les liens et demandes indépendants, une intégration des coupures prouve l’impossibilité d’une telle séparation à toute taille. Le registre contient les entrées FCL-263 et FCL-264. [Preuve et modèle](proofs/distributed_label_cuts.md) · [Rejeu et vérifications](memory/2026-11-30.md)

FCL-265 détermine l’optimum en variation totale du chemin commuté pour la préparation uniforme et les noyaux stochastiques locaux. L’erreur optimale vaut $0{,}3285525206332467\ldots$ et l’erreur déterministe optimale vaut $1/3$. [Preuve et protocole](proofs/switched_ternary_total_variation.md) · [Certificat de la loi jointe](experiments/distributed_label_cuts/total_variation.json)

FCL-266 résout le cas de deux usages indépendants avec traitement conjoint des deux registres. L’erreur atteinte est $71/576$, contre $1/8$ si tous les noyaux sont déterministes. La borne repose sur une contrainte par mode et sur le fait que quatre modes se partagent trois étiquettes. [Preuve de l’optimum](proofs/switched_two_use_total_variation.md) · [Certificat à seize entrées](experiments/distributed_label_cuts/two_use_total_variation.json)

## Publication GitHub — 14 octobre 2026

Le dépôt est **public** depuis le 14 octobre 2026 : [github.com/Njakasoa/finite-causal-lab](https://github.com/Njakasoa/finite-causal-lab), branche `main`. La publication a été autorisée explicitement par l'auteur. Le push a porté sur les sources, certificats, manuscrits, revues et la vidéo, au commit `ba2abfd` ; les artefacts régénérables (`.olean`, ZIP de revue, copies jetables) sont exclus par `.gitignore`.
- **Ce que vaut cette mise en ligne :** une diffusion publique datée, pas une soumission à une revue. Aucune licence n'est attribuée (tous droits réservés par défaut).
- **Ce qu'elle ne change pas :** la nouveauté et la priorité restent non établies.
- **Mentions antérieures :** « local », « sans commit ni push » ou « aucune publication » décrivent l'état à leur date.
- **Suite :** tout nouveau push, changement de visibilité, licence, soumission ou contact reste soumis à autorisation.

## Vidéo pédagogique (motion design, sans voix off) — 14 octobre 2026

[Vidéo MP4](experiments/edu_video_20261014/render/memoire_finie_simulation_causale_v1.mp4) de 3 min 16 en 1080p, avec des textes en français. Elle explique l'article 0.2 en 8 scènes, de l'exemple à 3 étiquettes jusqu'à la classe de degré six.
- Rendu local et reproductible : `experiments/edu_video_20261014/edu_video.py`, avec PIL et ffmpeg ; aucun service externe.
- Chaque chiffre affiché est rattaché à sa source dans le [README](experiments/edu_video_20261014/README.md).
- Aucun nouveau résultat ; non publiée.

## Version 0.2 de l'article et du supplément lab_review — 14 octobre 2026

[Article 0.2](manuscripts/lab_review/main_v0_2.tex) ([PDF](manuscripts/lab_review/main_v0_2.pdf), 22 pages) et [supplément 0.2](manuscripts/lab_review/supplement_v0_2.tex) ([PDF](manuscripts/lab_review/supplement_v0_2.pdf), 127 pages). Ils corrigent les constats de la revue indépendante ; voir le [journal des changements](experiments/lab_review_v0_2_20261014/CHANGES.md) et la [vérification](experiments/lab_review_v0_2_20261014/verification.json).

- **Ce qui change :**
  - `3<E*<4` est marqué [X] et E* est défini correctement (avec F=+∞ hors orthogonalité) ;
  - antériorité des corrélations temporelles ajoutée ; attributions Kubjas–Rosen, Friedland–Gaubert–Han et Zhang–Li–Guo ; BEH nuancé ;
  - PB, annexe M et annexe N complétées ;
  - catalogue inchangé (262/262), avec des remarques de relecture.
- **Ce qui ne change pas :** aucun nouveau théorème, aucune nouvelle formalisation (G044 inchangé).
- **Contrôles :** une seconde relecture indépendante a trouvé un défaut bloquant, qui est corrigé.
- **Restent à faire :**
  - revue visuelle des pages ;
  - lemme Lean pour `3<E*<4` ;
  - citation Ganardi ;
  - registre FCL-062 ;
  - ZIP 0.2 anonymisé ;
  - versionnement git.

Publié ensuite sur GitHub avec le reste du dépôt (voir « Publication GitHub »).

## Revue indépendante complète et validation de lab_review 0.1 — 14 octobre 2026

La [synthèse de la revue](experiments/independent_review_opus_20261014/REPORT.md) porte sur Lean, le supplément, la numérique, l'intégrité et la bibliographie. Aucun fichier préexistant n'a été modifié, sauf ce bloc.

**Verdict.** Aucune erreur mathématique ni aucun contre-exemple trouvés.
- Lean G044 : sans `sorry`, avec les 3 axiomes standard, et les 219 identifiants existent.
- 10 résultats [L] fidèles, dont 2 avec réserve.
- Classe D6 recalculée exactement.
- Annexe M convaincante ; annexe N correcte mais pas autonome.

**Validation conditionnelle des livrables.** Corrections demandées :
- marquer `3<E*<4` [X], faute de lemme Lean ;
- ajouter l'antériorité des corrélations temporelles à mémoire bornée (Budroni–Fagundes–Kleinmann 2019, etc.) ;
- revoir les attributions : Kubjas–Rosen, Friedland–Gaubert–Han, Zhang–Li–Guo, BEH ;
- compléter l'annexe N et la preuve de PB ;
- corriger le registre FCL-062 ;
- retirer du ZIP les chemins personnels et les sources `.tools` ;
- versionner les 460 modules Lean non suivis, en ignorant d'abord les `.olean`.

La nouveauté reste non établie. Publié ensuite sur GitHub (voir « Publication GitHub »).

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


## Goal actif : FCL-073 puis limite IG générale — 13 octobre 2026

Le goal demandé par l’utilisateur est créé et actif depuis createdAt1791904793. Prochain lot local : degrés de couche uniformément proches de GH pour tous les minimiseurs, famille finie de profils centrés indépendante de q, développement scalaire puis vraie limite IG FCL-075 par classe. Les obligations plus larges du labo restent ouvertes. Plan et activation : `experiments/lean_general_profiles_20261013/plan.md` et `goal_activation.json`.

Orchestration en cours : Claude Opus5.5High via WSL pour les difficultés conceptuelles, plafond128000tokens/45minutes ; Sol Max pour l’implémentation ; Luna Max pour les vérifications. G033 est la dernière validation intégrée (364 modules,2348 déclarations,638 entrées) ; les nouveaux modules en développement ne sont pas encore un nouveau jalon global. Tout local, aucune publication ni push.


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

## Reprise : courbure au bord et majorant q⁻³ revérifiés — 13 octobre 2026

La demande est déjà formalisée dans le cadre D6. La recompilation ciblée de `TensorGlobalCurvature`, `TensorIntegerNormUpper` et `GlobalCurvatureAudit` réussit sans avertissement ; les 57 signatures et axiomes sont revérifiés. La courbure couvre tous les profils ℓ³ indépendants non négatifs, coordonnées nulles comprises, sous A≥0, minorant a≥0 sur chaque cellule centrale et 1≤t≤7/6. Le majorant final est **0≤M_q−λ_q≤26488523603312640000/q³ pour tout q≥7200**, sans congruence ; les hypothèses du concurrent entier sont construites.

Les hypothèses intermédiaires, la portée exacte et les commandes figurent dans [la note de reprise](experiments/lean_global_20261012/curvature_upper_validation025_recheck_001/scope_and_session.md). Le [rapport ciblé](experiments/lean_global_20261012/curvature_upper_validation025_recheck_001/verification.json) conserve 399 entrées gelées, 261 artefacts certifiés, 4976 fichiers historiques et 19 sources Lean en développement. Trois revues internes parallèles ; aucun nouveau théorème ni jalon annoncé. Registre inchangé : 262 affirmations, 28 jalons. PB général et rattrapage historique intégral restent ouverts ; les versions générales FCL-071/072 ne sont pas closes par D6. Tout local, manuscrit/PDF et HEAD conservés, sans commit ni publication.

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

## Contrôle demandé : courbure au bord et majorant q⁻³ — 13 octobre 2026

Les sources inchangées `TensorGlobalCurvature`, `TensorIntegerNormUpper` et leur audit recompilent sans avertissement :57théorèmes audités, uniquement les dépendances logiques usuelles `propext`, `Classical.choice`, `Quot.sound`. La courbure couvre trois profils indépendants sur le domaine fermé, coordonnées nulles incluses, sous A≥0, cellules centrales≥a≥0 et1≤t≤7/6. Le majorant final est inconditionnel pour q naturel≥7200 : **0≤M_q−λ_q≤26488523603312640000/q³**, sans congruence.

Le [rapport ciblé](experiments/lean_global_20261012/curvature_upper_recheck_20261013.json) et la [note d’hypothèses](experiments/lean_global_20261012/curvature_upper_scope_20261013.md) conservent les commandes et empreintes. Trois tentatives333–335,20,699s de compilation ;278entrées gelées017 et4976fichiers historiques inchangés. Ce contrôle ne constitue pas un nouveau rejeu intégral ou jalon scientifique :registre inchangé262/20. La vraie limite D6 reste compilée au jalon017 ; le raccord causal, les dérivées/hessienne explicites et le rattrapage historique restent ouverts. Objectif intégral actif ; tout local, sans commit ni publication.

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

## Vérification ciblée : courbure au bord et majorant q⁻³

La reprise demandée confirme que ce bloc est déjà achevé. Les modules
`TensorGlobalCurvature`, `TensorIntegerNormUpper` et leur audit recompilent
sans avertissement (tentatives255–257, 21,231s cumulées). Les57théorèmes
audités utilisent seulement `propext`, `Classical.choice` et `Quot.sound`.
Les221entrées gelées du dernier rejeu intégral013 sont inchangées.
Le [rapport ciblé](experiments/lean_global_20261012/curvature_upper_recheck_20261012.json)
conserve les hypothèses, commandes, journaux et empreintes. Ce contrôle
n'est ni un nouveau rejeu intégral ni un nouveau jalon scientifique ;
le registre reste inchangé. La limite tensorielle complète et l'objectif
intégral restent ouverts. Tout reste local, sans commit ni publication.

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

## Bilan vérifié après les essais tensoriels079–094

Le [bilan actuel](reports/lab_status_20261012.md) distingue le dernier rejeu intégral003 (61modules,416déclarations auditées,78empreintes d'entrée inchangées) des huit modules tensoriels/scalaires supplémentaires compilés individuellement, contenant75théorèmes. TensorReference échoue encore à l'essai094 sur une application de somme positive ; ne pas citer ses conclusions comme validées. Les nouvelles sources n'ont pas encore passé un rejeu intégral et un audit des axiomes. PB D6 est audité ; CP général, identification de la relaxation à la formule scalaire, limite tensorielle complète, raccord causal et rattrapage historique restent ouverts. Manuscrit0.2/PDF WSL20pages inchangés, priorité non établie, tout local. Registre inchangé :262affirmations et six jalons formels. Ce bilan n'ajoute ni preuve ni validation intégrale ; objectif actif. Voir [checkpoint](experiments/lean_global_20261012/status_checkpoint_tensor_objects_20261012.json).

## Lean : PB D6 global et minimum atteint — 12 octobre 2026

PB D6 compare désormais tous les profils satisfaisant les conditions CP de degrés explicites, contre tous les couplages admissibles, y compris singuliers et d’énergie infinie. Les conditions sont aussi déduites des véritables plans entiers `RealizesProfile`, sans centrage ajouté comme hypothèse. Le profil canonique atteint le minimum global sur les profils réalisés pour tout **q≥97, q≡7 mod45**. Les transferts et clones sont construits ; aucune accessibilité `ProfileMoves` ni recherche bornée de profils n’est supposée.

Le [rejeu intégral](experiments/lean_global_20261012/validation_003/verification.json) passe en 431.725 s : **61 modules, 416 déclarations auditées dont 68 nouveaux théorèmes**, sans avertissement, sorry ou nouvel axiome. Les 62 entrées du jalon précédent et les 4 976 fichiers historiques protégés sont conservés. Manuscrit et PDF restent inchangés ; priorité historique non établie.

**CP général, la limite tensorielle complète et le rattrapage intégral restent ouverts.** Prochaine étape : définir les véritables domaines tensoriels, leurs maxima et minima, puis démontrer les estimations analytiques du raccord. La construction CP générale, la réduction causale et les conséquences restent dans le périmètre. Voir [le plan](formal/degree_six/FORMALIZATION_PLAN.md). Objectif actif ; tout local, sans commit ni publication.

## Bilan vérifié : frontière entre audit complet et travail en cours

Le [bilan actuel](reports/lab_status_20261012.md) conserve les checkpoints
historiques et distingue les sources plus récentes du dernier rejeu complet.
Validation002 reste le dernier audit intégral :49modules,348déclarations ;
ses62empreintes d'entrée correspondent aux fichiers actuels. Depuis,
`D6BlockArithmetic`, `D6Reencoding`, `D6PartitionCounts` et
`D6CanonicalQuotient` compilent individuellement aux essais058/060/062/064,
avec sources inchangées, sans nouveau rejeu intégral ni audit des axiomes.
`BlockMoments` échoue à l'essai065 sur une réécriture de somme ;
`PopulationGlobalPB` est préparé mais non compilé. Le quotient canonique
conditionnel compile individuellement ; PB pour tous les profils demeure
ouvert. CP général, limite tensorielle, raccord causal et rattrapage intégral
restent ouverts. Les262affirmations et cinq jalons formels sont inchangés.
Ce bilan ne constitue pas une nouvelle validation scientifique ; objectif
actif, travail local non commité, manuscrit/PDF conservés, priorité non établie.

## Lean : équilibrages terminants et clones entiers — 12 octobre 2026

Le dual centré est relié au dual non restreint pour les charges centrées et marges normalisées. Les transferts entre modes terminent sans borne de recherche et conservent rationalité, non-négativité, effectifs et contraintes linéaires. Un facteur entier positif efface tous les dénominateurs ; des partitions finies réalisent les populations. Sur ces clones, les degrés de chaque bloc sont équilibrés par une chaîne terminante conservant bornes, sommes de degrés et certificat énergétique. La construction composée et les lemmes de comptes à deux niveaux sont compilés.

Le [rejeu intégral](experiments/lean_global_20261012/validation_002/verification.json) passe en 388.496s : 49 modules et 348 déclarations auditées, dont 87 nouvelles (83 théorèmes et quatre constructeurs), sans avertissement, sorry ou nouvel axiome. Les sources des jalons précédents, le manuscrit et le PDF sont conservés. **PB global et la limite tensorielle restent ouverts dans Lean** : il faut spécialiser les comptes à D6, identifier le quotient canonique et raccorder tous les profils CP, puis prouver les estimations asymptotiques. Objectif intégral actif ; tout local, sans commit ni publication. Voir [le plan](formal/degree_six/FORMALIZATION_PLAN.md).

## Bilan demandé : checkpoint après le dernier rejeu

Voir [le bilan complet](reports/lab_status_20261012.md). Le dernier rejeu intégral validé reste celui de 36 modules et 261 déclarations. Depuis, `PopulationCentering` et `PopulationModes` compilent individuellement (tentatives027/029), sans nouveau rejeu ni audit intégral. `PopulationTermination` échoue à la tentative030 ; ses théorèmes ne sont pas validés. Le rejeu global doit être étendu pour les nouvelles sources avant de pouvoir qualifier l'arbre actuel entier de compilé. PB global, CP général et la limite tensorielle restent ouverts dans Lean. Aucun nouveau résultat scientifique ou jalon formel ajouté au registre ; objectif actif, tout local et dernières additions non commitées.

## Rattrapage Lean : agrégation, levage et réplication — 12 octobre 2026

La nouvelle consigne est enregistrée dans AGENTS.md : achever le rattrapage formel avant de reprendre les recherches, puis formaliser en Lean avant chaque commit de recherche. Le [plan complet](formal/degree_six/FORMALIZATION_PLAN.md) conserve PB global, la limite tensorielle et les autres obligations historiques ; aucun jalon partiel ne clôt cet objectif.

Le levage uniforme et l’agrégation sont maintenant compilés pour des partitions finies quelconques, avec catégories absentes, support et marges de chaque couche. Une identité de variance donne l’égalité des énergies EReal et l’équivalence constructive des certificats. La réplication est réversible aux seuils R/sR pour tout entier s>0. Le raccord au certificat canonique D6 est compilé.

Le [rejeu intégral](experiments/lean_global_20261012/validation_001/verification.json) passe en 356.303s :36modules,261déclarations auditées dont47nouvelles, sans avertissement,sorry ni nouvel axiome. Les sources Lean préexistantes, le manuscrit et le PDF sont conservés. **PB global et la limite q³(Mq−λq)→C restent ouverts dans Lean.** Prochaines obligations : dual physique général non restreint, symétrie des modes et équilibrage rationnel terminant, puis fermeture PB et estimations asymptotiques. Tout reste local ; objectif actif, aucun nouveau résultat de recherche ni commit. Détails : [session](experiments/lean_global_20261012/session.md).

## Jalon Lean profils D6 — CP canonique et raccords partiels, 12 octobre 2026

Demande : poursuivre PB, CP et raccord asymptotique en Lean, en local. Base8fc0698, arbre initial propre. Douze modules ajoutés, sans modifier les dix-sept sources Lean préexistantes. Les versions Lean4.34.1, Mathlib et neuf dépendances restent figées. Aucun téléchargement, accès réseau ou sous-agent.

CP canonique est désormais démontré pour tout q≥97, q%45=7. La graine97 possède74cellules distinctes de masse1562, l’incrément45 en possède66 de masse720. Supports et192marges sont prouvés par le noyau; somme et dilation donnent les réalisations universelles. La liste est reliée à un véritable tenseur étiqueté entier et non négatif. Le profil est exactement celui du certificat D6, avec les mêmes populations et charges.

Les composants PB compilés comprennent convexité conjointe profil/couplage par témoins universels, permutations préservant types et support, comparaison de toute chaîne finie construite, transfert rationnel d’une unité et décroissance des carrés, comptes hauts équilibrés(1,1,2), convexité et dilation de la relaxation de populations, et F≥‖δ‖²/3 contre tous les couplages admissibles même singuliers. ProfileMoves ne prétend pas relier tout profil CP au canonique; l’argument par clones reste une obligation distincte.

Le raccord prouve Γ=(45/128)²/32=2025/524288, le rescaling du polynôme de Taylor, des bornes conditionnelles sur les valeurs d’adhérence, la récupération conditionnelle, l’union des60résidus et leur arithmétique. B₀ est strictement positif sur toutes les cellules autorisées, admissible, et2700B₀ a cellules5/21; la majoration variationnelle de régularisation couvre les faces singulières sans inverse. Sous stationnarité S(q,t)=0 et1≤t≤1+1/q,q≥1, la borne explicite |q(t−1)−45/128|≤7/q donne le raccord scalaire. profile_realization_certificate relie sans hypothèse importée la racine D6, le degré six de C, CP canonique et les régularisations positives.

Rejeu intégral PASS_LEAN_CANONICAL_CP_PB_COMPONENTS_CONDITIONAL_ASYMPTOTIC_BRIDGE :29modules recompilés séquentiellement en328,351s,214déclarations auditées dont84nouvelles(82théorèmes et2constructeurs). Aucun avertissement,sorry,admit,native_decide ou nouvel axiome; seuls propext,Classical.choice,Quot.sound. Vingt-huit essais de développement, dont onze échecs conservés avec sources, commandes, sorties et empreintes. Plafond540s par commande, au plus deux processus Lean pendant le développement et un au rejeu. Le registre reçoit une troisième entrée formal_verifications, sans modification des262affirmations ni des entrées antérieures. Manuscrit et PDF restent inchangés.

Portée encore ouverte : PB global(agrégation/levage, symétrie des modes, réplication, terminaison et retour des clones), CP général pour tout profil, définition des normes tensorielles, majorant entier préalable, stabilité, Taylor/hessienne, récupération et extraction compacte. Les hypothèses de convergence des tests et de domination sont explicites dans le raccord; elles ne sont pas encore prouvées pour les suites du manuscrit. La limite q³(Mq−lambda_q)→C n’est pas encore formalisée. Prochain objectif précis : agrégation/levage de la relaxation de populations et identité de réplication, puis fermeture PB globale. Contrat causal inchangé; aucune nouvelle mémoire, priorité historique ou publication. Détails : experiments/lean_profiles_20261012/session.md.

## Jalon Lean D6 : couplage à profil fixé — 12 octobre 2026

Demande explicite : poursuivre la formalisation de la faisabilité et de l’optimalité du couplage, avec hypothèses explicites, en local. Base b8c9c67. Huit modules ajoutés dans formal/degree_six/DegreeSix/, sans modification des sources Lean algébriques préexistantes. Lean 4.34.1, Mathlib et les neuf dépendances restent figés; aucun téléchargement ni accès réseau pour ce jalon.

Le candidat est un tableau réel étiqueté sur deux couches disjointes de trois modes à seize étiquettes. Les populations, catégories hautes/basses et marquées, charges et toutes les marges de couche sont encodées explicitement dans Feasible. Quinze identités polynomiales positives prouvent l’ordre des amplitudes, les dénominateurs, les bornes de tau et la positivité des quatorze masses. Le levage vérifie universellement les 96 marges; le système matriciel et l’équation de tau donnent les 48 équations de stationnarité. Les prix complets incluent centrage et correction de type.

physical_optimal_certificate prouve l’existence d’un candidat admissible et stationnaire à la racine isolée, sa valeur finie E=bᵀP(theta)⁻¹b, les degrés six de E et C, et son optimalité contre tout concurrent étiqueté admissible du profil fixé. fixed_profile_minimum exprime le minimum atteint par IsLeast. Aucune symétrie, connexité ou inversibilité du concurrent n’est supposée. La valeur est définie par un supremum dans EReal, couvrant aussi les faces singulières et les valeurs infinies.

Rejeu complet PASS_LEAN_D6_COUPLING_FEASIBILITY_AND_FIXED_PROFILE_OPTIMALITY en 269,699 s : 17 modules recompilés séquentiellement, 63 déclarations algébriques et 67 nouveaux théorèmes audités; seuls propext, Classical.choice et Quot.sound apparaissent. Aucun avertissement, sorry, admit, nouvel axiome ou native_decide. Six essais de développement ont échoué sur des détails de sommes, d’API ou de conversion d’indices; snapshots, commandes, sorties et empreintes conservés. Chaque commande scientifique est plafonnée à 540 s; au plus deux processus Lean pendant le développement, un pendant le rejeu final.

La portée reste le profil canonique D6. PB entre profils, réalisation entière CP, réduction IG, stabilité/courbure et identification avec la limite q³(Mq−lambda_q) restent à formaliser. Prochaine étape formelle proposée : comparaison PB des profils, puis CP et raccord asymptotique. Les priorités éditoriales restent la relecture indépendante et l’audit d’antériorité; aucune priorité historique établie. Le registre reçoit une deuxième entrée formal_verifications, sans modification des 262 affirmations ni des entrées antérieures. Manuscrit, PDF, certificats et sources algébriques préexistants conservés. Aucun push, publication, contact, appel Claude, paiement ou nouvelle licence. Détails : experiments/lean_coupling_20261012/session.md.

## Jalon Lean D6 algébrique — 12 octobre 2026

Demande explicite de l’utilisateur : commencer la formalisation Lean du certificat de degré six, avec toutes les hypothèses explicites, en local. Base 25dd6a2218e4ef89e6c17523c4004618d823774e. Le projet formal/degree_six/ utilise Lean 4.34.1 portable sous WSL2, Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612 et neuf dépendances figées. Aucun changement des sources mathématiques ou du PDF historiques.

Le théorème général quantifie sur tout corps K muni d’une structure d’algèbre sur ℚ et toute racine θ de thetaPoly; aucune hypothèse d’irréductibilité ni de dénominateur non nul n’est importée. Les deux polynômes sont prouvés irréductibles modulo 53 puis sur ℚ; l’identité d’élimination de degré 24 et le changement de variable rationnel donnent les degrés six de θ, E et C. Le déterminant 4×4, les numérateurs et E=bᵀP(θ)⁻¹b sont vérifiés. Un théorème réel prouve l’existence et l’unicité de θ dans l’intervalle ouvert 2651617505/10¹¹..2651617507/10¹¹; le certificat réel final est donc non conditionnel à l’existence d’une racine.

Rejeu final PASS_LEAN_ALGEBRAIC_D6 en 130,837 s : neuf modules recompilés séquentiellement depuis les sources, transcription comparée aux artefacts gelés,63déclarations auditées. Seuls propext, Classical.choice et Quot.sound apparaissent; aucun `sorry`, `admit`, nouvel axiome ou native_decide. Chaque commande scientifique est bornée à 540 s; un essai trop coûteux a été arrêté à 486,129 s, puis remplacé par des certificats factorisés. Échecs, paramètres, journaux et rectifications de provenance sont conservés dans experiments/lean_degree_six_20261012/.

La formalisation couvre uniquement le certificat algébrique. Masses positives, marges, stationnarité, optimalité globale, IG/CP/PB, stabilité/courbure et identification de C à la limite q³(Mq−λq) ne sont pas formalisées. Prochaine étape formelle proposée: faisabilité et optimalité du couplage. La relecture indépendante et l’audit d’antériorité demeurent les priorités éditoriales; la priorité historique n’est pas établie. Registre : nouvelle entrée séparée formal_verifications, sans modification des 262 affirmations historiques. Aucun push, publication, contact ou appel Claude.


## PDF D6 produit sous WSL — 12 octobre 2026

À la demande de l’utilisateur, la compilation locale passe par WSL2 avec Tectonic0.17.0 portable dans /tmp. Le PDF manuscripts/degree_six/main.pdf contient20pages. Premier lancement255,094s, puis deux compilations hors ligne d’environ1s avec les ressources en cache. Corrections limitées aux espacements de la matrice, césures, tableau de provenance et accent Horobeţ; un contrôle par inversion exacte des corrections retrouve intégralement le source0.2 initial. Aucun changement mathématique.

Références résolues, aucun caractère manquant ni texte hors des pages. Inspection visuelle du titre, du certificat et de la bibliographie. Les avertissements restants de composition sont conservés: une ligne dépasse de moins de4points sa largeur de composition, sans sortir de la page, et trois lignes bibliographiques sont peu remplies. Les journaux et les essais initiaux restent dans experiments/manuscript_pdf_wsl_20261012/. Le registre reçoit une sortie PDF distincte; ses affirmations et entrées éditoriales historiques restent intactes. Compilation TeX réussie, sans formalisation des preuves. Aucun nouvel appel Claude, push ou publication. Prochain jalon scientifique inchangé: relecture indépendante et approfondissement de l’antériorité.

## Manuscrit D6 version 0.2 — stabilité et courbure autonomes

Demande poursuivie: intégrer les preuves de stabilité et de courbure, en local. Base du jalon: 0214b188dd7c0f6cdb244789600405df61f2b6a1. Le source manuscripts/degree_six/main.tex développe désormais l’asymptotique de t_q, les dérivées de la moyenne géométrique, la courbure globale jusqu’au bord, la construction entière uniforme et chacune des cinq étapes de stabilité. L’identification variationnelle inclut le calcul hessien, la localisation en q⁻², la réalisation sur toute une classe, la régularisation sans continuité supposée du pseudoinverse et le passage des sous-suites aux minima globaux. La réalisation canonique découle aussi de CP dans le texte; les graines restent un contrôle complémentaire.

Ces estimations ne dépendent plus de preuves laissées dans les notes du dépôt. Voir manuscripts/degree_six/proof_review.md. Contrôle rationnel de toute la période d’arrondi (2 700 résidus), constantes et graphe: PASS. Les sept contrôles exacts D6/NP53 passent de nouveau. Les 262 affirmations, les huit audits historiques, l’entrée manuscrite0.1, ses artefacts et les quinze sources ciblées sont conservés. Une deuxième entrée éditoriale séparée consigne0.2, sans nouveau théorème ni conclusion de priorité.

Compilateur intégré toujours indisponible: configuration du bac à sable Windows requise. Aucun PDF, aucune formalisation logique compilée. Prochain jalon proposé: relecture scientifique indépendante de tout le manuscrit et fermeture des lacunes bibliographiques; auteurs et affiliations à renseigner avant soumission. Aucun push, dépôt public, contact ou appel Claude. Le goal applicatif de cette continuation porte uniquement sur les preuves intégrées; l’objectif scientifique majeur historique reste distinct et non atteint. Détails: experiments/manuscript_stability_20261012/session.md.

## Manuscrit D6 version 0.1 — nouvelle priorité du 12 octobre 2026

À la demande explicite de l’utilisateur, le premier manuscrit est rédigé dans manuscripts/degree_six/main.tex, avec certificat exact, chaîne IG/CP/PB et conséquences sur corps, incréments fixes, hauteur et graphe des optima. Il réexpose FCL-218 à FCL-221; les262affirmations et les huit audits historiques du registre sont conservés. Une entrée éditoriale manuscrite est ajoutée séparément, sans nouveau théorème.

L’audit manuscripts/degree_six/prior_art_audit.md consigne quinze textes primaires avec passages directement lus et huit dossiers partiels ou non vérifiés. Degré six générique et géométrie ED, c-optimalité, symétrisation, poids irrationnels et Presburger sont attribués. La priorité historique de la réalisation précise reste non établie. Le voisin matriciel BSH2026 était déjà connu du labo, confirmé ici.

Replays D6 et NP53 PASS, sept contrôles scientifiques au total, sans nouvel appel Claude ni modification des artefacts gelés. Le premier prend16,242s et le second0,961s. La compilation PDF est indisponible: le compilateur intégré demande de terminer la configuration du bac à sable Windows. Aucun PDF ni aucune formalisation logique compilée annoncés.

Prochain jalon actif de rédaction: intégrer les estimations détaillées de stabilité et de courbure, puis relire la chaîne analytique de manière autonome; fermer les lacunes Kunert–Martin/Kiefer et vérifier versions finales/corrigenda. La version0.1 indique explicitement ses preuves condensées. La note80 sur164/165 est conservée comme piste scientifique ultérieure;136supports restent ouverts. Aucun goal applicatif automatique créé, aucune publication, aucun push ou contact. Voir experiments/manuscript_degree_six_20261012/session.md.


Les entrées suivantes conservent les priorités et résultats antérieurs au choix du premier manuscrit.

## Reprise du 12 octobre 2026 — round79 validé, suite identifiée

La session interrompue « Construire le labo causal fini » s'arrêtait après
la validation79 PASS, avant le bilan terminal et le commit local. Le rejeu
de reprise a exécuté les trois contrôles hors ligne en
1,177 s :4 379 empreintes gelées concordantes,
262 affirmations et huit audits primaires conservés. Tous les 4 390 fichiers
préexistants sont inchangés pendant ce rejeu ; aucun appel Claude relancé.

Prochain objectif proposé : existence d'une selle complète sur 164/165 hors H1
(x−z−u≠0), par témoin exact ou obstruction uniforme sous le contrat R79.
La note80 existante consolide IC76/SG77 ; elle n'est pas un nouveau théorème.
136 supports indépendants restent ouverts ; borne universelle 32 et degré
maximal d'instance 6 inchangés. Le goal applicatif de ce nouveau chat est vide
à la reprise ; aucun objectif automatique n'a été créé. L'objectif scientifique
majeur du labo reste non atteint.

Reprise : experiments/session_recovery_20261012/verification.json.
Plan précis : reports/round80_next_steps.md.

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


Préférence persistante d’orchestration : agents Codex de recherche Sol 6.1 Max ;
Claude Opus 5.5 High pour les analyses approfondies, avec timeout de 3600 secondes.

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


## Jalon47 — branche médiane bas/s+ fermée

ML47/FCL-206 validé indépendamment :124170 coefficients,62 faces,20
mutations scientifiques ; preuve relue root. Le correcteur
49(p+q)³(1−α−ρS)²H transforme l'équation critique en contradiction à
la masse11. NZ>0 traite les singularités avant inversion. Avec MR46 et
le complément, deux cas signés nouveaux sont exclus :34 restent ouverts,
17 après complément ;20 simplexes paramétriques restent non certifiés.

Un Sol6.1Max et un Claude Opus5.5High ; Claude1144,168s sous plafond1800s,
un appel sans relance. Ses annonces de fichiers/exécutions absents sont
rejetées comme preuves. Root vérifie cinq identités de résidu,25 pivotsLDL
sur un profil,17 identités critiques et quatre diagnostics IG. Aucun de
ces diagnostics ni résultat Claude n'est une dépendance de ML47.
Objectif majeur actif ; rationalité centrale générale non établie.

## Tour44 en cours — p10 dans l’ordre u>z

Base0b2d851 propre ;43 classé progrès vérifié. Sol6.1Max traite les
certificats de p10/A<B, root la couverture et les candidats IG exacts.
ClaudeOpus5.5High reçoit le nouveau modèle par différences de valeurs,
un appel1800s sans document joint. LP42 n’est pas transféré à cette
branche sans preuve ;40cas signés restent ouverts.


## Jalon43 validé — exclusion des supports bas

LB43/FCL201 exclutπ0/p00 et leurs compléments sous le contrat précis :
la racine critique imposeU>X, contraire à la dominance.24cas signés
supplémentaires exclus,40restants.64260coefficients vérifiés ;415tests
passent et39mutations sont rejetées. Registre201entrées.
ClaudeOpus5.5High : un appel770.671s sur1800s ; un Sol6.1Max.
Objectif majeur actif. Prochaine cible : p10/A<B (ν>λ), deux triangles,
sans supposer l’unicité du critique sur ces nouveaux supports.
Voir reports/round43_review.md et reports/round43_validation.json.

## Jalon42 validé — supports bas

LD42 : D>0 sur[0,1), inversion licite. LP42 : une racine critique
éventuelle unique et simple, λ>1/2,C(1)<0. Deux classes IG réfutent
le signe fort, sans selle admissible.64cas signés restent ouverts.
Validation ciblée PASS :415tests,103mutations rejetées ; registre200.
ClaudeOpus5.5High un appel793.490s sur1800s ; un Sol6.1Max.
Objectif majeur actif ; prochaine difficulté : dominance et masses
à la racine unique. Voir reports/round42_review.md et reports/round42_validation.json.

## Tour41 en cours — contraintes des supports restants

Base75a25e9 propre ; tour40 classé progrès vérifié. Sol6.1Max cherche
une fermeture de p01/A>B par les masses et des partitions motivées.
ClaudeOpus5.5High reçoit la forme4×4 corrigée, ses100identités déjà
vérifiées et les limites du tour40 ; un seul appel1800s, tâche autonome
sans document joint. Il vise les signes aux bornes deθ, pas une reprise
des dérivations acquises. Root ajoute le gap physique aux masses sur
π2λ,λ<1/4 : les essais40 n'avaient pas combiné ces deux contraintes.
Aucun nouveau résultat universel annoncé ; registre196 inchangé.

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

## Résultats40 relus — EG40 et CL40

Prochaine action scientifique prioritaire : étendre la partition motivée
par ST aux supports p01/A>B encore ouverts. Conserver les événements
et collisions actifs explicitement. Deux pistes secondaires déjà préparées :
π2λ avecλ<ν etλ<1/4 (les essais de multiplicateurs constants ont échoué),
etπ0/p00 via la forme4×4 corrigée de Claude (signes aux bornes deθ et
singularités4×4 à traiter, sans les assimiler à D=0). Le relevé détaillé
est `experiments/round40/coverage_after.json`. Ne pas relancer les
recherches échouées à paramètres identiques sans nouvelle contrainte.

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

## Tour40 en cours — supports centraux restants

Base a5f0afc propre ; tour39 classé progrès vérifié. Cartographie des240
cas signés :100 exclus par marges,40 autres parTP39,100 encore ouverts
(50 après complément). Ce comptage ne couvre pas les collisions actives
u=z et ne présume pas la faisabilité physique. Sol6.1Max examinep10/p01 ;
ClaudeOpus5.5High examineπ0/p00 via une mission autonome, sans document
joint, un appel1800s. Root étudieπ2A/p11 et audite les propositions.
Les supports extrêmes impliquent une moyenne extérieure mais l'autre
peut être centrale : aucun théorème de rationalité globale ne suit de ce
seul constat. Objectif majeur actif ; aucune nouvelle exclusion annoncée.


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


**Objectif actif : « continuer jusqu’à ce qu’on a un percée majeur ».**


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

## Boucle31 — obstruction canonique et famille globalement résolue

Base972ab45. VF.3 réfute la localisation universelle sur V au profil PB :
l impair≥3 non congru à1mod3, r=l+1, classe CRT explicite. Les marges
imposent une masse≥2(l−1)/(3l(l+1)) sur M=2 dans une couche où V impose
M0/1. Exemple m7r4q0mod18, masse≥1/9. La preuve par inclusion-exclusion
est indépendante du calcul de facettes. Pas de valeur énergétique nouvelle
pour cette famille, ni exclusion de tous les autres profils ex aequo.

VF.1 caractérise la faisabilité dans les trois régimes de moyenne ; VF.2
prouve V non vide quand les quatre catégories du groupe répété A sont
présentes. Ce résultat ne prouve pas l'optimalité sur V. Vérificateur
indépendant : trois enveloppes complètes7/10/7sommets, six contrôles CRT,
six mutations rejetées ; reproduction aux octets identiques. Registre163–164.

Claude terminé823,797s sur1800, opus5.5 réel, aucun redémarrage. Faisabilité
centrale concordante ; propositions L31/Y non validées, échanges à compléter.
CO Sol intégré et relu : E11419675/2704603 pour m22r8q29 ; borne générale
g≤1/(T−1), sous-gradient PB complet et obstruction à la domination séparée
des couches.28inégalités,15orbites,16mutations ; couplage invariant unique.
Audit primaire31 attribue le cadre de transport implicite ; textes de
plans expérimentaux proches toujours partiellement inaccessibles.
VF.4 ajoute un témoin central m8r5q19mod45 : V est vide dans les deux
couches, masses forcées1/15 et7/9. Vérification exacte et revue Sol.
SA.1–4 relus intégralement par Sol : un seul mode portant les variations
internes impose un unique couplage invariant B0. Formule globale tousT≥3
sous fractions extrêmes IG ; famille infinie T3,r=l+2, malgré V vide.
Trois matrices exactes aux horizons3/5 ; E1021/1065,4073/8490,19121/19593.
Registre163–168. Validation intégrale PASS :415tests en48.875s, toutes
les reproductions, total227.545s. Lot31PASS0,512s,57empreintes,22mutations.
Le premier lancement a détecté l’ancienne empreinte de reproduce.py ; journal
conservé et seule cette empreinte du manifeste entropy actualisée.
Commit et patch locaux suivent ; objectif actif. Pistes non établies dans
reports/round31_next.md.

## Trentième boucle — complexité binaire de la valeur

Base4b17cc4. BX prouve un algorithme exact théorique polynomial dans les
bits de m,T,r,q pour la VALEUR globale IG. Profil PB puis séparation des
LP orbitaux par minimisation entière convexe en8comptes, dimension fixée.
Hypographe centré explicite pour approximation convexe binaire ; hauteur
algébrique indépendante du nombre de contraintes par BPR ; reconstruction
KLL avec degré et hauteur garantis. Sortie polynôme minimal + intervalle.
Relecture Sol et lecture des quatre textes primaires. Aucun moteur complet
implémenté ; pas de calendrier à q fini, rationalité universelle ouverte.

Contrôles root :4paramètres,16évaluations rationnelles,1480coûts,
216528identités,64coupes, deux horizons40/100bits par identité de carré ;
13mutations rejetées. Ces contrôles ne remplacent pas les preuves universelles.
ClaudeOpus5.5High terminé588,954s sur1800s, seul appel, seulement tâche et
deux documents autorisés. K/Q/LB/SW relus avec hypothèses ; SW seulement
suffisant, H+ non acquis pour restreint. Localisation générale non résolue.
Nouveauté historique et portée majeure externes non établies. Objectif actif.

CM ajoute une réduction conditionnelle des faces centrales T3 à une seule
quadrique active de rang≤4 et une borne de degré algébrique≤6. Localisation
centrale et potentiel monotone sont des hypothèses, pas des conclusions
universelles. Deux minima globaux exacts E88/49 et320/121 ;24circuits,
1176cellules et16mutations. Arête irréductible active dans la face de
transport au vrai optimum, sans irrationalité de sa valeur. Preuve relue
par root, contrôle indépendant Sol. Registre154–162 ; aucune formalisation.

Validation intégrale PASS :415tests en49,355s, toutes les reproductions exactes ;
total234.865s. Lot30PASS53,187s,41empreintes,27mutations rejetées, certificats
régénérés à l’identique. Journaux reports/round30_validation.log et
round30_reproduction.log ; note de clôture reports/round30_session.md.

## Vingt-neuvième boucle — support constant et nouvelle classe rationnelle

Base202e357. CS améliore UD : direction propre commune zL=−r,zH=m−r,
5variables de potentiel,6marges indépendantes par couche,17variables réelles
au total. Fixer un potentiel optimal puis appliquer la complémentarité donne
un optimum global sur16orbites au plus. Le témoin est algébrique dans un corps
de degré absolument borné ; des témoins rationnels l'approchent sur le même
support. Les orbites ne bornent pas les cellules étiquetées ni la mémoire.
Aucun moteur QE ou formalisation compilée ; rationalité générale ouverte.

NX proposé par Claude, relu root/Sol : rationalité à T3 sous deux inégalités
de marquage peu dense, huit catégories positives. Exemple m13r6q26mod63,
conditions37/42 et20/21 ; valeur non calculée. Sol certifie E56/27 pour
m9r4q6 et E55473/20123 pour m14r5q93. Ce dernier réfute les contrastes
communs entre groupes : différence57/40246. L'unicité du potentiel est
justifiée par connexité du couplage, pas par la seule coercivité de B0.
Arête exposée nonfactorisée de rang4 : obstacle de méthode, pas irrationalité.

Quatre contrôles de support,370orbites,94transferts ;13mutations root rejetées.
Sol : deux couplages globaux, arête exposée, quatre strates factorisées et
18mutations rejetées. NX contrôlé en rationnels séparément de sa preuve.
Un lot Sol6.1Max et une revue ClaudeOpus5.5High,804,759s sur plafond1800s,
modèle servi confirmé, seuls deux documents autorisés. Audit primaire GPW1987
complet sur §§2–5 ; plusieurs antécédents proches restent inaccessibles.
Nouveauté et portée majeure externes non établies. Objectif toujours actif.
Validation complète PASS :415tests en49,515s, toutes les reproductions exactes,
total178,869s. Lot29 en2,216s,48empreintes,31mutations et1archive défectueuse
rejetées ; journaux reports/round29_validation.log et round29_reproduction.log.
Registre FCL146–153. Aucun push ou publication. Objectif actif.

## Vingt-huitième boucle — profil canonique global et dimension uniforme

Base19f1ee0. PB prouve que le profil minimal N0 avec comptes hauts aussi
équilibrés que possible atteint toujours l'optimum global, même sans rfH entier.
MB (Claude) donne la convexité en populations ; root combine mélange rationnel,
dilation, BR et quotient entier, relus par Sol. RP donne indépendamment la
rationalité globale si rfH entier et une borne rationnelle de relaxation sinon.
UD réduit le problème global à24variables réelles maximum et O(T^5)contraintes
quadratiques. BPR implique degré algébrique uniformément borné et coût exact
théorique polynomial en T numérique et les bits des autres paramètres.
Aucun moteur QE exécuté ; aucune formalisation compilée.

AM (Sol) pénalise les comptes asymétriques sur la grille minimale. Avec GN,
les classes m15T3r6q4mod9 et m33T3r12q29mod42 ont une unique orbite de profil
optimal, E288/107 et1567500/247501 ; C3888/334375 et41895000/3623662141.
Trois témoins globaux supplémentaires T4/5/6, réplication cyclique, retour
noncommensurable rfH2/3 et94orbites vérifiés rationnellement. Sol :10profils,
383inégalités duales,96cellules primales.26mutations rejetées (16root+10Sol).

Un lot Sol6.1Max et une revue ClaudeOpus5.5High ; Claude terminé470,236s,
plafond1800s, modèle servi confirmé et seulement deux documents autorisés.
Registre FCL138–145, littérature et revue28, sources et échecs archivés.
Percée structurelle interne ; priorité historique et importance majeure
externe non établies. Les passages des boucles antérieures sont historiques :
la suffisance globale de N0 et l'existence d'un profil modal équilibré sont
maintenant résolues. Restent rationalité globale noncommensurable, structure
des couplages optimaux, optima à q fini et audit des travaux sur plans exacts.
Validation complète PASS :415tests en53,241s, toutes les reproductions
exactes passent, total193,587s. Nouveau lot1.862s,
50empreintes et26mutations rejetées ; journaux reports/round28_validation.log
et round28_reproduction.log. Objectif actif.

## Vingt-septième boucle — rationalité des profils échangeables

Base dd23b6b. AF simplifie le critère global : C_s=Lambda iff fL=fH,
car Tf entier suit automatiquement. GN prouve la monotonie universelle
T≥3 de la borne AC et le seuil g(N0+2) des profils non minimaux.
GM-ext résout les couches k0 et T−1 à tout horizon : énergie globale g(N0).
EP prouve la rationalité à tout horizon des profils identiques dans les modes,
à deux charges par type de moyenne nulle ; valeur, potentiel et couplage.
Réduction théorique à O(T²)quadratiques planes, O(T^8)opérations rationnelles.
Ces profils ne sont pas démontrés globalement optimaux dans toutes les classes.

Certificats : huit cas extrêmes,476inégalités duales,huit graines ; quatre
profils EP avec checker autonome. Lot Sol :16profils,13Farkas,6graines,
3atteintes AC dans m14T3r5q31mod135, énergie globale71407/18176.
Les énergies288/107(m15) et1567500/247501(m33) restent à profil fixé.
Douze mutations root et huit Sol rejetées. Échecs conservés dans les notes.
Claude terminé en632,990s, modèle servi Opus5.5, effortHigh demandé,
plafond1800s et uniquement les deux documents autorisés. TP proposé par
Claude, relu root et Sol ; les autres bornes retrouvées étaient déjà connues.
Un lot Sol6.1Max et une revue Claude, sans relance ni agent supplémentaire.
Registre FCL131–137, literature/round27.md, reports/round27_review.md.
Validation complète PASS :415tests en53.538s, toutes les reproductions
exactes passent, total196.072s. Nouveau lot1,543s,42empreintes,20mutations
rejetées ; journaux reports/round27_validation.log et round27_reproduction.log.
Nouveauté et percée majeure non établies. Objectif actif : attaquer les
profils asymétriques et la suffisance globale de la norme minimale N0.

## Vingt-sixième boucle — critère exact d’égalité globale

Base9e152ae. EF ferme la réciproque SE sous h>0 : C_s=Lambda si et
seulement si fL=fH=f et Tf entier. Valeur c_IG²f(1−f)/2, témoin limite
rationnel. PG réduit les deux groupes de modes à une table axiale2×2×2,
dont l’enveloppe entière possède exactement deux coupes de parité. Les
inégalités sont prouvées pour tous les dénominateurs, sans grille prémisse.

Trois classes certifiées, deux profils minimaux séparés par Farkas,
six graines CP,279orbites duales ;70bases et huit arêtes du cube,
32classes de parité, douze mutations root et huit Sol rejetées. Le filtre
1264classes et les20564contrôles sont des découvertes arithmétiques finies.
Registre FCL126–130, preuves PG/EF, notes experiments/round26/notes.md.
Claude terminé en923,323s, modèle servi confirmé ; S3 classe tous les
profils d’égalité à T3, relecture et comparaison exactes. Claude laisse
T≥4 ouvert sans avoir reçu PG/EF. Reproduction : journaux de cette boucle.
Délégation un lot Sol6.1Max et une revue ClaudeOpus5.5High à plafond1800s.
Nouveauté et percée majeure non établies ; audit literature/round26.md.
Validation complète PASS : 415tests en57.315s, toutes les reproductions
exactes passent, total198.843s. Nouveau lot0,904s,44empreintes ; journaux
reports/round26_validation.log et round26_reproduction.log.
Objectif actif, classes strictes et rationalité globale encore ouvertes.

## Vingt-cinquième boucle — rayon universel et minima globaux

Base1525138. BP ferme deux minima globaux (trois classes avec miroir) :
m11T3r4q29/39mod42 C63438732/5486524417 ; m12T3r5q2mod35
C848578325/72370962432. Quinze anciens profils strictement dominés,
trois fermés ; douze énergies fixées restent ouvertes. Reproduction BP PASS.

UR calcule le spectre de B0 et borne tous les profils compétitifs :
N≤TE0≤(T−1)N0/(T−2), T≥3. BR ramène la liste à O_T(m^(T−1)),
avec l'algorithme théorique FA ; pas de moteur QE exécuté.
SE, proposé par Claude, construit une famille infinie non commensurable
atteignant la borne de norme lorsque les proportions de marquage sont
entières dans chaque type. La nécessité arithmétique seule reste insuffisante
pour conclure ; erreur logique finale Claude corrigée et conservée.

Douze contrôles spectraux complets, deux témoins SE et graines q129/q510,
huit altérations rejetées ; BP ajoute14contrôles négatifs. Claude terminé
en547,332s, Opus5.5High demandé et modèle servi vérifié, plafond1800s,
deux documents autorisés uniquement. Sol6.1Max pour le lot et la revue.
Registre FCL121–125, preuves BP/UR/SE et notes experiments/round25/notes.md.
Validation globale PASS :415tests en53.810s puis toutes les reproductions exactes, total186.569s. Nouveau lot5.782s,50empreintes et22altérations rejetées (8root+14Sol).
Journaux reports/round25_validation.log et round25_reproduction.log.
Nouveauté et percée majeure non établies ;
audit primaire literature/round25.md. Objectif actif.

## Vingt-quatrième boucle — profil quartique et rationalité invariante — vérifiés

Base2e3cb75f675c8070c34c3da42758ed9659623519. IP réfute la rationalité de
tous les profils CP : m4T3r1q2mod3, charges basses(±10,0),(±11,0),(±14,0)
ordonnées dans chaque triplet, charges hautes0. E≈282.8098347301651,
polynôme irréductible de degré4, primal unique18cellules positives.
Certificat global54cellules,20cellules dualement tendues, rang20 ; revue
Sol6.1Max et vérificateur root indépendant (mod103,v25 pour le rang).
Témoin rationnel et dual exact : encadrement<2^−100. CP q≥44.

Ce profil n’est pas équilibré BR ; la constante globale de sa classe vaut0.
Six transferts équilibrés m8T3r3 sont tous rationnels, recherche bornée sans
impossibilité générale. Faux transport par groupes séparés corrigé et
contre-exemple conservé. Preuve proofs/irrational_profile_energy.md ;
registreFCL115–117, notes experiments/round24/notes.md.

Lot Claude terminé en925,118s, modèle servi Opus5.5High confirmé, sans timeout.
Délai1800s demandé ; seuls tâche et deuxdocuments autorisés transmis.
RT–K : petite dimension invariante≤2, ou3avecmodfixé, implique rationalité
sous hypothèseB0positive. Preuve root précisée ; deux calculs manuels
reconstruits,40inégalités duales, grainesq23/q28, Φ2675/164016 au profil
binaire non minimal à trois valeurs. RegistreFCL118–119.

Réduction certifiée à(4,5,6) : E≈52.4033740715007, degré4, primal unique,
54inégalités et mineur20 modulo23. Graines entièresq20/q26, seuilCP20,
encadrement rationnel<2^−100,7corruptions rejetées. Lot distinct gelé
round24_reduced, preuve reduced_irrational_profile.md, FCL120. Le premier
exemple et les échecs restent conservés. Tous les lots sont locaux.

Validation globale PASS :415tests en53.082s puis toutes les reproductions,
total180.12s. Nouveau lot2.084s,80empreintes, septcorruptions supplémentaires
du lot réduit rejetées. Rapports round24_validation.log et round24_reproduction.log.
Commit local et patch du vingt-troisième jalon basés sur2e3cb75 ; dernier
commit par git log -1. Audit literature/round24.md :
Sagnol, Nie–Ranestad, Sion, outils antérieurs ; nouveauté et percée non
établies. Aucun résultat irrationnel sur le minimum global. Prochain axe :
profils équilibrés hors de la classeRT–K et vrais supports optimaux ;
aucune nouvelle recherche exhaustive large sans cible structurelle.
Objectif actif.

## Vingt-troisième boucle : rationalité et supports optimaux — vérifiés

Base14e03714eb424b8acc30a90307175715155afc9e. TR établit la rationalité
de tous les profils CP à deux tours, avec énergie quadratique rationnelle
par morceaux et primal rationnel. Réduction à un bloc bistochastique,
réarrangement puis QP ordonné ; relu par root et Sol6.1Max.16certificats,
11cas avec multiplicateurs de tri actifs,300inégalités duales,8tests ciblés.
Les constantes globales T2 étaient déjà connues ; pas d’optimum à q fini.

AO fournit un critère nécessaire d’irrationalité sur CHAQUE support optimal :
les parallélogrammes doivent manquer de rang. Une factorisation récursive
peut encore exclure l’irrationalité ; arbre exact7nœuds/4feuilles pour un
support m8,T5,r3,q5. Les deux autres supports dimension8/rang7 ont aussi
des arbres complets (23et29feuilles) ; leurs sous-faces restent ouvertes. Aucun exemple irrationnel ni rationalité générale.
Cas m8,T3,r3,q1mod45 : E213083/95243 ; écart dual6006600/221249489
impose l’orbite18 nulle. Les sixorbites horsface sont aussi strictement
exclues. C’est un optimum de profil, pas une nouvelle constante globaleIG.

Lot Sol gelé :263certificats,233/251anciensprofils fermés,18ouverts,
100bases et arbre récursif vérifiés ;11corruptions rejetées. Cinqarchives
régénérées identiquement en42,87s,52empreintes. TroisJSON compressés
lossless et archives d’échecs préservées. Relecture analytique root favorable.

Lot Claude : premier appel590,031s sans résultat ; reprise ciblée après
demande explicite utilisateur de trente minutes. Appel Opus5.5High viaWSL,
timeout1800s, seuls tâche et les deuxdocuments autorisés, outils désactivés.
Appel prolongé réussi en538,191s, modèle servi claude-opus-5-5 confirmé.
SQ retient le quotient des moments ; MS donne une formule rationnelle
explicite pour m4T3r1 aux mêmes triplets bas dans tous les modes.10certificats,
540inégalités duales et4corruptions. Formule relue par Sol ; détails Claude
corrigés et antécédent Σ-contre-monotonie audité. OP classe tous les optima
comprimés du cas de bord par un trapèze2D/quatrecoins :21duaux,4corruptions.
Calculs locaux toujours bornés à dixminutes. RegistreFCL106–114.
Audit primaire élargi : multisymétrie, QP paramétrique, réarrangement,
polytopes optimaux rationnels et AQuA. Nouveauté/importance non établies.
Validation globale PASS : 401tests en53.315s, toutes reproductions
exactes, total178.185s. Nouveau lot47,073s,89empreintes. Journaux
reports/round23_validation.log et round23_reproduction.log. Commitlocal
et patch du vingt-deuxième jalon basés sur14e0371 ; dernier commit par git log -1.
Objectif actif : nouveauté et importance majeure restent ouvertes. Prochain axe :
profils modaux distincts et obstructions après quotient des moments, avec
contrôle des sous-faces plutôt que seuls supports suggérés.

## Vingt-deuxième boucle : dimension comprimée et degré algébrique uniforme

Basef3a075eaf5d0135828d060a193cc001038b660fa. BR permet d’équilibrer les degrés
à l’intérieur de chaque bloc mode/type sans augmenter le minimum d’énergie.
Les profils se décrivent par T totaux hauts, avec somme imposée. FA réduit
chaque problème à au plus4^T masses et un bloc PSD de taille4T+1, singularités
incluses. La constante IG a un degré algébrique borné par T seul. L’algorithme
exact théorique est polynomial en m numérique à T fixé ; ni polynomial en
log(m), ni solveur QE exécuté, ni rationalité générale ne sont affirmés.
Revue analytique root+Sol6.1Max favorable, avec théorème14.16 BPR lu.

MF fournit un critère conditionnel de rationalité par circuits factorisés.
Un profil minimal fixé m24,T12,r5,q74mod95 est fermé exactement : énergie
22447514/22539019, face de variance71336/9025>D_AC12816/9025, dual24orbites.
Ce n’est pas le minimum global sur tous les profils. Aucun principe général
de face minimale ni de norme minimale n’est démontré. L’exploration m5T3r2
ne produit pas de contre-exemple global ; archives négatives conservées.

Délégation moitié/moitié : Sol6.1Max et ClaudeOpus5.5High via CLI WSL.
Claude réussi en460,197s, modèle servi confirmé, deux documents autorisés
seulement avec la tâche. Correction de sa remarque J1 ; obstruction BR.6
retenue après preuve directe. Revue brute et empreintes conservées.

Certificats :6cas,14équilibrages stricts ; compression6cas/1267cellules ;
fermeture MF exacte et8altérations rejetées. Trois certificats régénérés
aux octets identiques. Dix nouveaux tests ciblés. Validation complète PASS :393tests en52,917s,
toutes reproductions exactes, total131,704s. Nouveau lot0,700s,50empreintes.
Journal reports/round22_validation.log. Patch du vingt et unième jalon basé
surf3a075e ; dernier commit via git log -1. Registre FCL-100 à105, revue round22,
sources primaires literature/round22.md. Objectif toujours actif : application
spécifique à IG démontrée sous les lemmes cités, priorité et importance ouvertes.
Aucune formalisation compilée. Prochain axe : audit multisymétrique précis,
et rationalité ou premier exemple irrationnel après la compression FA.

## Vingt et unième boucle : faisabilité explicite et profils contraints

Baseca269e5f173026cdad3369c0da819cb6d7ba86b6. CP (proofs/variance_escape.md)
caractérise exactement les profils centraux réalisables par intégralité,
bornes des degrés et sommes prescrites. Le glouton classique de Gale,
appliqué séparément aux couches puis aux labels, fournit chaque réalisation.
D_s de IG devient explicite ; P_deg=lcm(den uL,den uH) divise P0 et suffit
pour la limite. Seuil rationnel et cas h0,k0,kT−1 traités ; période minimale
non revendiquée. Relecture root CP.1–6 ; contrôle indépendant exhaustif :
13cas,59911multisets,69profils, ensembles prédits/réalisés identiques.
Lot CP :85profils/170réalisations,56couches,7rejets,8369cellules,7tests.
Périodes suffisantes :27→3 pour m4T3r1,108→9 pour m5T3r2.
20optima de profils minimaux sont certifiés sur la face ; les balayages
585profils T3 et532profils T4/T5 restent des recherches bornées négatives.

VP (proofs/variance_escape_profiles.md) classifie une sortie stricte de face
pour les profils FIXÉS (a,−a,0),(b,−b,0), m3,T2,r1,q impair : exactement
0<min(|a|,|b|)<max(|a|,|b|)/2. Exemple1,3 : énergie18 contre56/3 sur la face,
variance16 contre14. Ces profils ne sont pas minimaux : le profil nul atteint
GH globalement.81cas,16sorties,486calendriers et8tests ciblés passent.
Les recherches au profil minimal ne donnent aucune sortie certifiée.

Délégation : un lot Sol6.1Max, un lot ClaudeOpus5.5High via CLI WSL.
Le lot Claude atteint590,028s sans réponse ; modèle servi non confirmé.
Seuls tâche et deux documents autorisés envoyés. Aucun résultat attribué
à cette tentative. Le refus automatique d'un nouveau chemin sous-agent
est consigné ; CP reste dans son chemin initialement autorisé.

Validation globale PASS :383tests en53,802s, toutes reproductions exactes,
total130,380s. Nouveau lot :3certificats régénérés identiquement,
53empreintes,8corruptions supplémentaires rejetées,1,899s. Journaux
reports/round21_validation.log et round21_reproduction.log. Patch du
vingtième jalon basé surca269e5, dernier commit via git log -1.

Registre FCL-096 à099 ; revue reports/round21_review.md ; audit Gale1957
et Leskelä–Vihola2015 dans literature/round21.md. Strassen1965 non vérifié
directement. Nouveauté, importance majeure et formalisation compilée ouvertes.

## Vingtième boucle : famille infinie et constante universelle

Base1e3dd0bd6820c67ec616d6bd8fc5278598bdb887. FC couvre r pair>=2,T3,
m=2r+1,q≡1+3r/2 modulo3r(r+1)/gcd(r+2,6). Un sommet marqué impose une
covariance incompatible avec AC malgré une face de variance réalisable.
Graines et incréments entiers explicites ; profil minimal unique à symétries
près. Le défaut vaut4(r+2)(r−1)/[3(r+1)(9r²+4r−4)]>0.

FX calcule pour r pair>=4 la limite entière C(r) de q³(M_q−lambda_q) :
3r²(r+1)²(108r⁴+5r³−160r²−28r+48)/[16(2r+1)^5(12r⁴+13r³−12r²−18r−4)].
Neuf orbites positives, inverse explicite, dual global sur13orbites. L'optimum
conserve la variance minimale, mais dépasse strictement AC ; les autres
profils sont éventuellement exclus. La formule intérieure ne s'applique pas
à r2, traité par VO. Pas d'optimum exact général à q fini. Récupération IG
à epsilon fixé avant q→infini, puis epsilon→0, sur toute la classe.

Un lot Sol6.1Max construit FC et relit FX ; un lot ClaudeOpus5.5High via WSL
construit la pénalité QC. Modèle Claude confirmé, succès en540,797s, outils
désactivés ; seuls les deux fichiers autorisés et la tâche ont été envoyés.
Son cas d'égalité impossible a été corrigé dans QC.5. Le gradient exact donne
la borne VO5832/498575, pas la constante optimale. Réponse brute conservée.

Vérificateur FX indépendant : identités de degré<=352,353 zéros rationnels,
29 certificats de signes par coefficients translatés. L'universalité repose
sur ces arguments algébriques, pas une grille. Lot FC :8valeurs de r,
92332cellules de face,1465cellules de graines/incréments,5mutations rejetées.
10tests ciblés FX/QC PASS ; revue indépendante de86identités par coefficients.
Validation globale PASS :368tests en55,172s, toutes les reproductions exactes,
total136,185s. Nouveau lot :2certificats identiques,45empreintes,4,086s.
Journal reports/round20_validation.log ; patch reports/nineteenth-milestone.patch
basé sur1e3dd0b, dernier commit accessible par git log -1.
Registre FCL-092 à095. Preuves FC,FX,QC ; revue reports/round20_review.md.
Pukelsheim–Rieder1992 audité : arrondis et constantes périodiques connus.
Nouveauté, importance majeure et formalisation compilée NON établies.

## Dix-neuvième boucle : obstruction structurelle et dual exact

Base9dfacdb569c843fa793d4865e66ab17174c706a9 ;342tests précédents et toutes
reproductions validés. Patch dix-septième jalon447661octets,382fichiers,
SHA256550aabceb3a2b56d100737abb207b676ff95e5ac7654f27fe06a31e187786e3b.

VO réfute l’atteinte générale de AC au profil minimal : m5,T3,r2,q≡4mod9,
variance minimale réalisable mais covariance forcée34/81 au lieu de188/405.
Sur toute la classe, q³(M_q−lambda_q)→11502/978125>324/27875. Certificat
dual sur90cellules, témoin63cellules,15équations inverses, graineq4 et
incrément9. Autres profils exclus par une borne strictement supérieure.
864calendriers finis contrôlés ; récupération analytique par IG à epsilon
fixé avant q→infini. Ni optimum exact général à q fini ni nouveauté établie.

SC donne le critère linéaire des covariances après symétrisation. Sol a
construit le contrôle m3,T5,r1 : C=0,25/5184,175/41472,175/41472,25/5184
pour t=(q−3)mod5, avec4témoins et5graines. Il a ensuite revérifié VO sur
les90cellules étiquetées et relu SC. Un lot gpt-6.1-sol Max et un lot
ClaudeOpus5.5High : répartition moitié/moitié conforme à la préférence.
Claude a utilisé les deux seuls documents explicitement autorisés ; modèle
servi claude-opus-5-5 confirmé, succès en433,886s. Deux imprécisions de sa
réponse sont corrigées dans SC ; réponse brute et commande conservées.

Exploration :702systèmes en44,124s,671atteintes,21obstructions de degrés,
10obstructions propres. Vérification indépendante des systèmes archivés,
sans certificat général de couverture d’orbites. L’argument VO ne dépend
pas du balayage.16nouveaux tests ciblés PASS ; reproduction des2certificats
aux octets identiques en1,537s. Validation globale PASS :358tests en49,927s,
toutes reproductions validées, total123,377s ; journal reports/round19_validation.log. Registre FCL-088 à091 et revue round19.
Audit primaire ciblé : Sagnol, Cossette–Marceau–Mutti–Semeraro et
Fontana–Semeraro. C-optimalité et variance scalaire sont des outils connus.
Aucune formalisation compilée ni percée majeure établie. Objectif actif.

## Dix-huitième boucle : borne arithmétique et coefficient ternaire

Base b66686063174b20fbb4b24c446a72c8134eacbce, seizième jalon antérieur,
330tests et reproductions validés. Patch antérieur :339532octets,
354fichiers reconstruits identiques, SHA256
fa6e546efc97549b9c3c3bb494ee451f4de382fc8bd581243b33356e3574b8e9.

AC affine le minorant de IG par une variance entière conditionnelle à
chaque couche : Phi≥c²N²/[2m(TN−D)]. La condition propre complète reste
nécessaire pour l’égalité. TF calcule le coefficient pour m3,T4,r1 :
16/2025,0,16/2025,64/10125 selon q modulo4. Preuves dans
proofs/arithmetic_curvature_bound.md, proofs/ternary_four_gap.md et
proofs/ternary_four_construction.md. Ce résultat ne résout pas les
valeurs exactes à q fini. L’objectif majeur reste actif.

4graines,3témoins limites,9régularisations,2592calendriers vérifiés.
12tests ciblés PASS0,791s ; reproduction propre PASS1,094s aux octets
identiques. Les342tests globaux ont passé lors du premier lancement,
ensuite arrêté par l’ancienne empreinte de reproduce.py dans round4.
Échec conservé et empreinte actualisée. Validation globale finale PASS :
342tests en53,543s, toutes reproductions validées, total129,018s.
Journal reports/round18_validation.log. Aucun calcul du lot en arrière-plan.
Registre étendu à FCL-087 ; notes reports/round18_review.md.

Préférence explicite utilisateur : sous-agents Codex gpt-6.1-sol effort max,
moitié des lots délégués souhaitée à Claude Opus5.5High via CLI WSL.
Lot Sol terminé. Commande Claude trouvée à /home/njakasoa/.local/bin/claude ;
revue demandée avec --model claude-opus-5-5 --effort high, limite590s,
outils désactivés. L’utilisateur a explicitement autorisé l’envoi de la
tâche et de RESEARCH_QUESTION.md et proofs/integer_gap_limit.md après
rejet automatique initial. Réponse reçue : succès code0 en413,392s, modèle servi claude-opus-5-5
confirmé. La revue ne trouve pas d’erreur fatale ; ses demandes de
compléments sont traitées dans reports/round18_review.md. Une imprécision
de dénominateurs dans sa propre réponse est signalée, archive brute conservée.

Audit primaire : variance minimale et c-optimalité déjà couvertes ;
Cossette–Marceau–Mutti–Semeraro2504.17679v2 examiné, avec ses théorèmes
sur les sommes de Bernoulli. Aucune nouveauté ni percée majeure établie,
aucune formalisation compilée. Aucun push ou publication.

## Dix-septième boucle : coefficient binaire à tous horizons — vérifié

Le tour précédent est un progrès vérifié : commit abbcf1b0abe03f6787d76fbc56492c4a35d561bb,
309 tests, toutes reproductions en119,033s. Patch du quinzième jalon :
499829octets,338fichiers reconstruits identiques, SHA256
9399504a92f4da34c248b3a3e564d5d6e745c92e305ec1cdd408eb3efb09a794.
État de départ propre, date et documents obligatoires relus.

BO (`proofs/binary_odd_gap.md`) prouve pour m=2,T=2k+1 fixé,
theta={k(q−k)/T}, v=Ttheta(1−theta), tau={ktheta}, c=T/(T²−1) :
C=c²v/[2(T−4tau(1−tau)/v)] si theta>0, et0 sinon.
La limite de q³(M_q−lambda_q) porte sur toute classe modulo T.
Les profils minimaux sont nécessaires pour TOUS les optima éventuels ;
les limites doivent concentrer chaque compte d'intersection sur deux
entiers voisins. Cela ne suffit pas à classifier les calendriers finis.
Avec CG, le coefficient binaire est explicite pour tous T fixés.

Le passage rayon→énergie exacte exige une équation propre. Un échange
T5 conserve marges et variance mais augmente l'énergie de25/4288 à
3844575/658224704. Ce contre-exemple est conservé et vérifié par une
équation inverse rationnelle indépendante du calculateur. La réalisation
entière utilise une graine par classe et un incrément de période T,
puis une régularisation dont epsilon est fixé avant q→infini.

24 témoins T3/5/7/9,2560 cellules dominantes,328 cellules de graines ;
21 tests ciblés PASS0,495s. Reproduction propre round17 PASS0,342s,
octets identiques, 7 sources et4 archives protégées par SHA256.
Un premier test du nouveau contre-exemple avait échoué : le checker
attendait20 cellules au lieu des18 effectives. Attente corrigée, archive
inchangée, défaut et régression conservés dans reports/round17_review.md.
Relecture mathématique par le même agent ; aucune expertise indépendante.

Audit : Sagnol couvre l'énergie inverse contrainte ; Fontana–Semeraro
couvrent la loi entière minimale ; Mutti–Semeraro replacent les deux
couches et les compléments dans une classe connue. Aucun passage lu ne
calcule BO.1 ; cette observation n'établit ni priorité ni percée majeure.
Aucune formalisation compilée. Objectif majeur toujours actif.
Validation globale PASS : 330 tests en 51,752 s, puis toutes les
reproductions exactes ; total 122,098 s. Journal :
reports/round17_validation.log. Registre FCL-001 à FCL-084.
Aucun calcul de recherche laissé en arrière-plan.

## Seizième boucle : limite générale et formule commensurable — vérifiées

Le tour précédent est un progrès vérifié : commit 317b5de, 256 tests,
toutes reproductions PASS en 120,927 s. Patch du quatorzième jalon appliqué
à 41816fc : 313 fichiers identiques, 1 420 584 octets, SHA256
3d13109f2adc66a77857209e2f7b59bebb11a334ef4ce86c8d62de94667ca0c9.

IG (`proofs/integer_gap_limit.md`) établit l’existence de la limite
q³(M_q−lambda_q) dans chaque classe d’une période P0 explicite, à
m,T,r fixés. La constante minimise, sur une liste finie de profils
entiers réalisables et un polytope de degrés limites, une énergie
quadratique de Laplacien. Les singularités restent admises par valeur
étendue ; une régularisation dense donne la récupération globale.
La constante est positive dans chaque classe obstructive et nulle dans
les classes d’atteinte GH. Succès : coefficients T C_s aux échelles
q⁴ (relatif) et q^(T+4) (absolu). Preuve et constantes relues en interne.

CG (`proofs/commensurate_integer_gap.md`) donne une formule fermée
pour TOUS m,T,r tels que m divise Tr : k=Tr/m, f={k(T−k−1)/T},
C=f(1−f)/(2T²). La limite porte sur tous q. Si f=0, GH est exactement
atteint dès le régime stabilisé q>k(T−k−1)/T. La construction cyclique
compte simultanément indices hauts et sommets marqués, traite une
obstruction de parité et réalise les degrés par couches. Le tenseur
limite B est entier, à marges 1, et L_B delta=T delta. L’égalité limite
utilise une régularisation dense, puis une récupération sur tous q.
Trois relectures internes n’ont identifié aucun défaut ; aucune
formalisation compilée ni expertise externe n’est annoncée.

Les outils continus sont déjà couverts par Sagnol 2011 Th.4.3
(c-optimalité contrainte), la périodicité de faisabilité par
Ginsburg–Spanier 1966 et certains équilibrages scalaires par Haus 2015 /
Bellini–Karaşan–Pınar 2016. L’identification à l’écart spectral entier
n’est pas couverte dans le corpus lu ; priorité et importance majeure
restent non établies. Audit : `literature/round16.md`.

Contre-exemples conservés : limite déconnectée à énergie infinie ;
énergie finie 27/640 mais vraie constante 27/320 par somme directe ;
profil du bon réseau irréalisable faute de graine. Le certificat donne
5 contrôles quadratiques finis, une direction divergente et 21 multisets
supérieurs exhaustifs. Constantes 9/320, 1/128, 1/81 recalculées exactement.
Trois corruptions coordonnées ont renforcé le vérificateur avant sa
validation. Le complément CG vérifie 20 constructions, les quatre branches
de parité, 103 cellules dominantes, 170 cellules de graines et 556 sommets.

Validation globale : **309 tests PASS en 49,493 s**, dont 53 nouveaux ;
toutes les reproductions PASS, total **119,033 s**. Journal :
`reports/round16_validation.log`. La reproduction propre à round16
régénère les archives sans les écraser et protège 7 sources et 14 archives
par SHA256. Son premier lancement a réussi en 0,102 s. Registre :
FCL-001 à FCL-080. Rapport et revue : `experiments/round16/RESULTS.md`,
`reports/round16_review.md`. Aucun calcul laissé en arrière-plan.
La base du patch du quinzième jalon local est indiquée ci-dessous ;
l’objectif majeur demeure actif.

## Quinzième boucle : structure entière éventuelle pour tous m,T fixés

Le tour précédent constitue un progrès vérifié : commit41816fc, preuve
globale m2,T4 et230 tests au jalon précédent. Le patch
thirteenth-milestone.patch a reconstruit les295 fichiers suivis ;
6163227 octets, SHA256
0d4e6f4dec68b157cf13a08dfe5b19a58c8839d84534d3a4d115cd5eabcc3b49.
Cette boucle vise un théorème général plutôt qu'un horizon isolé.

ES (`proofs/eventual_integer_structure.md`) : fixer m,T>=2 et0<r<m,
n=mq+r. Pour q assez grand, TOUS les minimiseurs entiers ont marges
q/q+1 et support dans les couches k,k+1, k=floor(Tr/m). Il n'y a
aucune hypothèse initiale de symétrie, connexité, marges ou support.
Les constantes et le seuil dépendent de m,T,r, sans uniformité en T.

EC (`proofs/eventual_layer_construction.md`) : planchers uniformes par
cellule, puis résidu de taille bornée réalisé par fenêtres cycliques
continues entre couches. Marges exactes, proximité bornée de C*.
AM–GM quantitatif et connexité de la couche dominante donnent une
courbure d'ordre q ; gradient résiduel d'ordre1/q, donc
lambda<=norme_construite<=lambda+C/q^3, seuil et C explicites.
La masse supérieure peut rester constante quand m|Tr ; la couche
dominante est néanmoins connectée pour T>=3. Exception T2,r=m/2 :
GH est atteint exactement, aucun argument de courbure nécessaire.

ES borne d'abord tous les écarts de marges par dualité et Taylor. Les
lissages appartiennent alors à un ensemble fini. Mélanger les deux
niveaux dans une colonne coûte un ordre1/q en norme, incompatible avec
EC. Sinon, les sommes de groupes sont conservées ; une cellule
extérieure coûte un ordre1/q², puis un degré individuel incorrect
offre un gain d'ordre1/q. Cela exclut tous ces concurrents.

EL (`proofs/eventual_layer_counterexamples.md`) ajoute : degrés de
couche centrés à distance O(1), sur un réseau fixe, donc profils
centrés en nombre borné. Cela ne borne pas le nombre de tenseurs.
Le succès optimal a déficit absolu O(q^(-(T+4))) à lambda^(-T),
relatif O(q^-4). Avec p=r/m,beta=Tp−floor(Tp),g=Tp(1−p),
V=T²p(1−p)−beta(1−beta)>0, normeoptimale=q+p+g²/(2Vq)+O(q^-2).
La constante restait ouverte à cette boucle ; IG/CG la traitent désormais
ci-dessus par caractérisation générale et formule commensurable.

Trois relectures des pièces analytiques sans défaut identifié, avec
empreintes dans `proofs/eventual_layer_independent_notes.md`.
Audit `literature/round15.md` : BSEH pour la relaxation matricielle,
CGST1986 pour la proximité bornée des points entiers sous faisabilité,
Aldaz pour le défaut AM–GM. La construction locale est autonome.
Aucun passage couvrant ES pour T>=3 identifié dans ce corpus borné ;
priorité et importance majeure restent non établies. Aucune compilation
formelle. Objectif actif ; progrès vérifié, aucun blocage scientifique.

26 modèles rationnels comprimés,954 cellules,52482 labels,718 lignes
résiduelles,278 noyaux vérifiés indépendamment. Poids1,z réalisables :
ne pas leur attribuer l'écart EC de la norme OPTIMISÉE. Certificat
0110f1e237d7faa89ea4098bfd0da9cd5ffd83b23b71740d29df7a9e82a2ab77.
26 nouveaux tests passent séparément. Validation globale : 256 tests PASS
en 49,629 s ; toutes les reproductions PASS, total 120,927 s. Journal
`reports/round15_validation.log`. Première reproduction round15 : 0,257 s,
13 sources et archives protégées. Registre : 74 affirmations, 204 fichiers
de preuve/certificat référencés présents. Aucun calcul restant.

## Quatorzième boucle : optimum entier complet à deux états et quatre tours

FG (`proofs/binary_four_round_global.md`) résout désormais le problème pour
TOUT n, y compris les classes où la relaxation GH n'est pas atteinte.
Pour n=2q+1, tous les calendriers optimaux ont, après symétrie,
A01=1, A02=A13=u, A03=A12=v, A023=A123=1, u+v=q−1 ; autres cellules
nulles. Le succès ne dépend pas du partage u,v. Il existe exactement
floor((q−1)/2)+1 orbites optimales. Les noyaux réalisateurs ne sont pas
tous classés ; le théorème classe les calendriers de la forme normale.

Pour h=q−1>=1, N(y)=h+2y−hy^4 et y est l'unique racine dans (1,rho),
N(rho)=0, de N(y)^4(h+y)=y^8(h+2y+y^5). Avec x=N(y)/y^4,
s=1/[(x+h)(h+y)(h+2y)(x+h+y)]. Pour n3, s=(9−sqrt17)/32 ; pour
n=2q pair, s=q^(-4) et tous les minima ont leurs marges égales à q.
n<=2 est exact. Erreur TV=1−s, même E et Q pour toutes préparations
et politiques, action avant observation, temps externe, deux états
persistants avant/après émission, aucun aléa persistant extérieur.

La preuve universelle n'utilise aucune énumération comme prémisse :
FB exclut toute marge déséquilibrée par Collatz et dualité l4/l(4/3).
FL exclut les couches0/1/4 pour q>=4 par concavité quantitative ; trois
témoins rationnels autonomes couvrent q1/2/3. BF classe ensuite tous les
tenseurs des couches2/3 : deux triples distincts et w=0, les partages
croisés u/v sans effet sur la norme. Les triples identiques et w>0 sont
strictement sous-optimaux. Trois relectures internes sans défaut identifié.

19 modèles rationnels, 152 noyaux, 675 mots constants, jusqu'à n201 ;
écarts absolus de succès <2^−96 et relatifs <2^−80. Vérificateur root
indépendant du constructeur, relu intégralement. Certificat SHA256
0856597b01b4f670cbe9d602df08c8dcabcb31ca36da235d95e081bed298bea2.
Recherche n9/n11 : 799 types équilibrés, 794 exclusions rationnelles,
2 et3 orbites optimales, 11191 tenseurs équilibrés orientés ; couverture
de 9 033 664 tenseurs par quotient et exclusion des déséquilibres.
Certificat17954d0ca596124661335dd7ab8ad7d64ea69ff595192effda6a2f611557ec02.
68 arrondis infructueux conservés. Reproduction des petits témoins :
108 essais, 101 échecs conservés, premiers succès aux échelles29 et67.
Un test de corruption initialement inopérant a été corrigé et documenté.

Audit `literature/round14.md` : Aldaz pour la stabilité AM–GM ;
Li–Shao–Qi et Wang–Shan–Wang pour les transformations spectrales et leurs
hypothèses. Aucun passage couvrant précisément FG identifié dans ce
corpus limité ; ni priorité ni importance majeure établies. Aucune
formalisation compilée. Objectif actif, progrès vérifié, aucun blocage.

Validation globale : 230 tests PASS en 51,448 s ; toutes les reproductions
PASS, total 122,806 s (`reports/round14_validation.log`). Reproduction
round14 initiale : 0,863 s, octets identiques, 25 empreintes protégées.
Aucun changement de src ni des anciens certificats. Registre FCL-066..070.

Prochaine cible scientifique :
déterminer si l'équilibre et le confinement sur deux couches persistent
dans les classes entières obstructives à horizon général, ou exhiber un
contre-exemple exact. Ne pas extrapoler FG aux autres horizons ni réduire
la contribution à une accumulation de petits cas.

## Treizième boucle : relaxation générale, toutes mémoires et tous horizons

GH (`proofs/general_horizon_integer_margins.md`) détermine le minimum
tensoriel sur les tenseurs REELS à MARGES ENTIÈRES, pour n=mq+r,
q>=1, 0<r<m et T>=2. Poser l=m−r, k=floor[T r(q+1)/n],
b=T r(q+1)−nk, a=n−b. La valeur est

    lambda=max_(z>0) (a z^k+b z^(k+1))/(l+r z^T).

Le maximum a une unique racine positive z>1 ; q<lambda<q+1.
Tous les minimiseurs ont marges q/q+1, support dans les couches k,k+1,
et quatre degrés par couche constants : ka/(Tr), (T−k)a/(Tl),
(k+1)b/(Tr), (T−k−1)b/(Tl). Aucune symétrie ni connexité imposée.
L'équilibre n'est pas supposé : contraction bistochastique, égalité par
groupes puis stationnarité et intégralité forcent les marges originales.

Le domaine ENTIER atteint lambda exactement si Tr|ka et Tl|(T−k)a.
Une construction par fenêtres cycliques puis répartition des états réalise
chaque cas. Le succès opérationnel est alors lambda^(-T), même encodeur
et mêmes noyaux pour toutes préparations et politiques, action avant
observation, temps externe, aucun état persistant gratuit. La borne est
strictement meilleure que l'entropique quand b>0 ; pour b=0, elle retrouve
le cas d'égalité ancien n|T r(q+1). Si les divisibilités échouent, l'optimum
entier général reste ouvert : GH ne prouve pas l'équilibre dans ces classes.

Trois relectures internes sans défaut identifié. Audit `literature/round13.md` :
T=2 couvert par Ben-Shimon–Eisner–Hoory ; deux couches par ordre convexe
discret connu, incidences régulières par outils classiques de Gale–Ryser.
La recherche n'a pas identifié de passage couvrant l'énoncé précis T>=3 ;
cela ne prouve ni priorité ni importance majeure. Objectif actif, aucun blocage.

19 modèles rationnels, 241 noyaux, 232 produits de mots constants vérifiés
indépendamment ; écarts de succès <2^−80. Certificat
413e09b62a03acdeb7098d092ac1f36ed8d6a2c7c5e87ff5229110c65ccea24e.
Obstruction (14,5,2) et premier lancement à 18 cas conservés.
Quatre classifications m2,n5/7,T4/5 : 386 types, 379 exclusions,
1,2,2,2 orbites optimales, couverture de 13 183 296 tenseurs par quotient
et borne analytique sur les marges. Sept arrondis échoués conservés.
Certificat 6348f72ce7423e1ada4293b4855026558b94c3b9911f2c552e372aa41029ecc6.
Égalités entre les gagnants n7 prouvées par poids symboliques et dualité,
pas par flottants. Répéter un optimum T2 est strictement sous-optimal à T4
pour n5 et n7, même après réoptimisation des probabilités.

Reproduction initiale indépendante : 2,349 s, octets identiques et toutes
empreintes préservées. Validation globale : 200 tests PASS en 44,509 s,
toutes les reproductions PASS, total 105,582 s ; journal
`reports/round13_validation.log`. Aucune modification du noyau src.

## Douzième boucle : optimum global à deux états et trois tours

Le régime m=2,T=3 est désormais résolu pour tout n. Pour n=2q+1,
le candidat aux coins nuls, a_i équilibrés de somme q−1 et compléments
a_i+1 est globalement optimal et constitue l’unique orbite minimale.
BI.1 prouve la stricte diminution lors de chaque transfert entier non trivial,
par incompatibilité de deux équations quadratiques/quartiques. La valeur
impaire est donnée par BT.4–8, une unique racine positive admissible.
Pour n=2q, tous les minimiseurs ont leurs six marges égales à q et le
succès vaut q^(-3) ; n<=2 est exact. Preuves :
binary_three_round_{relaxation,balance,construction,corners,rigidity}.md.

BB exclut toutes marges déséquilibrées : mu=q+1/2, candidat de norme
<=mu+31/(64mu), concurrent non équilibré >mu+36/(64mu). BC compare
l’écart entier à la pénalité des coins : défaut de tangente>=5h/27||Delta||²,
h=floor((q−1)/3), gain<= (r−1)²(r+r^-2)²/(10h). Pour q>=4,
r<9/8 et le gain est strictement sous le coût d’un coin entier. q2,3
sont traités par six fractions explicites, sans énumération nécessaire.
Puis convexité et permutations équilibrent les a_i. Deux audits internes
ont recalculé les constantes, un troisième a relu l’assemblage.

Relaxation BR : sur les tenseurs réels à MARGES entières, le minimiseur
orienté est le tenseur symétrique aux coins nuls. Il est entier exactement
si q≡1 mod3. Le tenseur réel uniforme sans contrainte de marges a une
norme plus petite : ne pas confondre les deux domaines. Outils spectraux
connus, Nikiforov et Friedland–Gaubert–Han audités ; Liu–Kang–Shan ne
permet pas d’imposer l’équilibre spectral entier. Priorité et portée
scientifique non établies ; objectif de percée majeure toujours ouvert.

Vérification finie supplémentaire : n9,n11,n13, 120784 tenseurs,
3185 types, 3182 exclusions rationnelles, une orbite gagnante par cas.
Certificat SHA256 875551c6b26d8b5b853479fe907edd73fd9fd86c6b1236ab16de308cb8b519fd.
Archives de découverte conservées ; reproduction autonome 48,985 s.
Validation globale : 169 tests PASS en 43,765 s ; toutes les reproductions
PASS, total 102,312 s (reports/round12_validation.log). Aucun changement de src ni anciens certificats.

## Onzième boucle — jalon précédent, conservé

La onzième boucle donne la mémoire minimale exacte pour toute tolérance
TV <=3/4, à tout horizon T>=2 dans le contrat robuste. Le minimum spectral
utilisé est connu et attribué ; la portée opérationnelle est prouvée.
Deux cas denses T3 sont classés par certificats exacts. Progrès vérifié,
aucun blocage ; nouveauté et percée majeure non établies, objectif actif.

## Onzième boucle : tous horizons et seuil de mémoire

Preuve proofs/sparse_memory_threshold.md. Pour n>m,T>=2, poser
D=T(n−m). Si D<n, c=n−D et L=ceil(n/c), alors

    s(n,m,T)=1/[4cos²(pi/(L+2))].

Le succès s est >1/4, =1/4 ou <1/4 exactement selon D<n,D=n,D>n.
Pour epsilon<3/4, K=max{a>=1:sigma_a>=1−epsilon} et
m_min=ceil(((T−1)n+ceil(n/K))/T). Au bord epsilon=3/4,
m_min=ceil((T−1)n/T). Pour epsilon rationnel, les réalisateurs peuvent
être rationnels. Exemple n=100,T=10 : epsilon=2/3 demande93 états, epsilon=1/2
95 états. Le temps est externe ; aucun oubli de l’encodeur ni graine cachée.

Preuve : raffiner à exactement m blocs, cycle d’incidence ⇒s<=1/4 ; forêt
⇒c=Tm−(T−1)n composantes. Le minimum connexe au chemin lâche est connu
(Zhang–Li–Guo, 2018/2020, Th.2), appliqué seulement après exclusion des cycles
et multiplicités. Les chemins de longueurs équilibrées réalisent toutes
les capacités des parts grâce au coloriage cyclique de leurs jonctions.
La borne s<=2^(-2D/n) donne la stricte inégalité au-delà du seuil.
Comparaison auxiliaire tousT : s(n,m,T)<=s(n,n−1,T(n−m)), par remplacement
de chaque bloc par des collisions centre–feuille. Cette comparaison change
explicitement mémoire ET horizon ; pas une compression gratuite.

Rédaction three_round_construction ; relectures root, counterexamples et
three_round_literature, sans défaut identifié. Audit literature/round11.md
(Zhang–Li–Guo,Lu–Man,Cha–Liu–Shan) : application de résultats spectraux
connus, pas percée spectrale autonome ; priorité opérationnelle non établie.
Aucune formalisation compilée. Les partitions paires ne sont imposées qu’à
la construction ; la borne traite tous les transducteurs via la forme normale.

Dans le régime dense, m=2,T=3,n=5 ou 7 : 792+3432 tenseurs couverts,32+114 types
sous 48 symétries. Une orbite optimale par cas : (0,0,0,2,1,1,1,0) et
(0,0,1,2,1,2,1,0). Témoins rationnels dépassant 59/1000 et 9/400 ; 144 autres
types strictement exclus par le dual entropique à puissances entières.
Cela réfute P,Q,P pour tout calendrier T2 optimal, même avec probabilités
réoptimisées. Ne réfute pas l’ajout libre d’une troisième partition ; les
gagnants contiennent une paire T2 optimale. Pas de contre-exemple à
l’équilibre trouvé, ni de succès réel exact des gagnants calculé.

Code root :12 modèles, 189 lois de mots + 89 lois sous une politique adaptative,
soit278 lois complètes. Les politiques ne sont pas toutes énumérées ; garantie
uniforme analytique. Code counterexamples :144 exclusions rationnelles,
146 types, exploration flottante conservée séparément. Vérificateurs relus,
16 nouveaux tests. Validation globale : 156 tests PASS en 9,632 s, total 19,855 s ; journal
reports/round11_validation.log. Génération des modèles : 0,034 s, exploration : 0,110 s,
reproduction indépendante : 1,827 s. Manifestes et RESULTS dans experiments/round11.
Registre FCL-052..056 ; aucun changement de src ni anciens certificats.

## Dixième boucle : constante exacte et sous-degrés équilibrés

Preuve générale proofs/sharp_integer_gap_asymptotics.md ; spécialisation
indépendante à quatre états proofs/four_state_asymptotics.md. Pour m,r fixés,
g=min(r,m−r), l=max(r,m−r), D=q+1 si r<m−r, D=q sinon ; F=2q+1−D,
t=gD/l. Lambda est la racine positive de z²−(F−t)z−Dt. Dans une classe
eta=gD mod l>0, poser k=min(eta,l−eta). Alors

    q³(M(mq+r,m)−lambda) -> C_eta=l²k(l−k)²/[m³(l²−gk)].

Eta=0 reste le cas exact connu. Les constantes des déficits de succès
relatif et absolu sont 2C_eta, aux échelles q⁴ et q⁶. Une construction
symétrique à deux arrondis donne le même équivalent, donc son écart entier
sur l’écart optimal tend vers UN. Elle n’est pas annoncée comme optimale
pour chaque q fini. Les constantes 4/81 (m3), 9/128 (m4) et 36/875
(m5,g2,l3) sont des conséquences analytiques.

Tous les minimiseurs éventuels ont les sous-degrés croisés floor(t)/ceil(t),
sur les deux côtés du grand groupe. Le seuil de cette propriété est
EXISTENTIEL. Le seuil effectif Q(m) de la boucle neuf concerne seulement
les marges équilibrées et le bloc nul, pas cette conclusion renforcée.

Mécanisme : le majorant O(q^-3) borne les offsets u,v dans un ensemble fini.
Après extraction, Z/q converge vers cP, avec c=1−g/l et P bistochastique.
La quantification des sommes u_i+v_j donne 2uᵀPv>=W−S, S>=2V. Un seul
vecteur de Rayleigh z+(tau/q)R donne la constante inférieure, sans inverser
un opérateur limite arbitraire. La stricte monotonie en S impose ensuite
l’équilibre des sous-degrés. Deux arrondis cycliques donnent un témoin dont
la limite agit sur u par −c k/(l−k) ; un complément de Schur avec gap prouvé
fournit la borne supérieure exacte. Ni symétrie ni proximité d’un même
quotient constant ne sont supposées pour les minimiseurs.

Rédaction spectral_limits, relectures root/counterexamples/literature ;
dérivation m4 counterexamples, relue root. Aucun défaut identifié, aucune
formalisation compilée. Le contrat reste deux émissions, E commun à toutes
préparations, mêmes noyaux pour toutes politiques modulaires, action avant
observation, m états comptés, horloge externe et aucune graine persistante
extérieure. L’erreur TV tend vers un : pas de gain constant annoncé.

Audit literature/round10.md : McKee 2018 est désormais obtenu sur le dépôt
institutionnel alternatif, preuves lues (l’ancien HTTP403 reste historique).
Overton–Womersley 1995 et Ghosh–Boyd–Saberi 2008 documentent les outils de
perturbation et d’énergie inverse connus. Aucun énoncé couvrant la constante
arithmétique n’a été identifié dans les passages audités. Cette recherche
bornée n’établit ni priorité ni percée majeure.

16 témoins, 85 mineurs dominants positifs, 16 déterminants inférieurs
négatifs ; intervalles rationnels de largeur 2^-192. Vérificateur séparé,
revu par counterexamples ; aucun optimum fini ajouté. Génération 0,155 s,
reproduction indépendante initiale 0,240 s. Validation globale : 140 tests
PASS en 8,078 s, total 16,303 s. Journal reports/round10_validation.log,
manifestes experiments/round10/reproduction.json ; registre FCL-049..051.
Noyau src et anciens certificats inchangés ; seule l’empreinte du lanceur
est actualisée dans le manifeste historique round4. Revue round10 complète.

Les sections suivantes conservent les étapes antérieures ; leurs frontières
et indisponibilités de sources décrivent leur date, pas l’état actuel.

## Neuvième boucle : équilibre éventuel et dichotomie de chaque classe

Preuve proofs/eventual_integer_balance.md. Pour m>=2, 0<r<m et
q>=Q(m)=64m(4m)^(2m), TOUS les minimiseurs entiers de M(mq+r,m) ont
leurs deux marges équilibrées et le bloc de la classe de plus faible
masse nul. Le seuil est effectif, très grossier, non présenté comme optimal.

Mécanisme : IG.1 et degré² bornent la variance des marges par 2m ; les
lissages ont au plus m étapes par côté et un dénominateur commun <=K,
K=(4m)^m. Une masse positive du bloc interdit après lissage est >=K^-2
et coûte Omega(q^-2). Une contraction stricte du vecteur Perron à deux
niveaux a défaut >=h²/K² et coûte Omega(q^-1). Ces pertes sont incompatibles
avec le majorant O(q^-3). Sans pertes, les vecteurs tirés en arrière gardent
exactement deux niveaux. Un degré entier erroné produit ensuite un résidu
Omega(1), que le contrôle spectral exclut. Aucun équilibre initial supposé.

Avec g=min(r,m−r), l=max(r,m−r), D=q+d et d=1 si r<m−r, 0 sinon :
- l | gD : M=lambda exactement, critère connu ;
- chaque autre classe modulo l/gcd(g,l) : M−lambda=Theta(q^-3).
Plus précisément, eta=gD mod l non nul donne
liminf q³(M−lambda)>=l eta(l−eta)/(2m³)>0 et, pour q>=Q(m),
M−lambda>=eta(l−eta)/(256 m l q³).
La construction C vérifie en plus, pour q>=Q et eta!=0,
1<=(||C||−lambda)/(M−lambda)<=(2q+2)/(q−2m), facteur limite <=2.
Le limsup q³(M−lambda) est <=l eta(l−eta)/m³, deux fois la
constante inférieure. Le succès relatif a déficit Theta(q^-4),
l’écart absolu Theta(q^-6).
Cette neuvième boucle ne démontrait ni convergence de q³(M−lambda)
ni constante optimale générale ; la dixième boucle résout ensuite T=2,
et IG traite désormais tout T fixé. Cas r=0 trivial, M=q ;
m pair/r=m/2 donne toujours égalité.

Rédaction initiale counterexamples ; relectures root et literature. Seuil
quantitatif ajouté par root, relu par les deux autres. Les identités de
quotient, la finitude, le ratio résiduel et toutes les constantes ont été
contrôlés analytiquement. Agent kernel indisponible (déconnexion technique) ;
ne pas lui attribuer de revue de ce résultat. Aucune formalisation compilée.

Audit literature/round9_stability_notes.md : preuves et asymptotique de
Ben-Shimon–Eisner–Hoory relues ; la stabilité entière n’est pas un énoncé
de ces passages. Recherche complémentaire bornée sans couverture précise
identifiée. McKee 2018 sur contraction de multigraphes identifié ; texte
complet inaccessible HTTP403, preuve non vérifiée. Nouveauté non établie.

Cette boucle ne change que les preuves et documents. Validation de code
conservée : 126 tests PASS, reproduction 18,189 s au commit 1575b87 ; aucun
nouveau test ou certificat numérique prétendu pour le théorème universel.
Registre FCL-047 et FCL-048 ; revue reports/round9_review.md.

## Huitième boucle : écart entier, dimension générale et ordre optimal

La relaxation globale est connue : Ben-Shimon–Eisner–Hoory, préprint
arXiv:2607.17895v1 du 20 juillet 2026, théorèmes 1.4–1.5, preuves lues.
Pour n=mq+r, renommer les groupes (g,D),(l,F), gD<=lF, degrés q/q+1.
Avec t=gD/l, lambda est la racine positive de z²−(F−t)z−Dt.
Pour toute matrice entière admissible, M(n,m)>=lambda. Égalité si et
seulement si l divise gD ; les blocs équitables caractérisent tous les
minimiseurs dans ce cas. Cela couvre les familles quadratiques m3,
la demi-résidue pour m pair (tous q) et n=m²−1. Attribuer ces résultats.
Voir proofs/dimension_general_extrema.md et literature/round8.md.

Complément quantitatif : pour q>2m,
0<=M−lambda<=1/[4q²(q−2m)]. Pour q>=4m, avec s=M^(-2),
1−q^(-4)<=s/lambda^(-2)<=1 et lambda^(-2)−s<=q^(-6).
Construction symétrique : X arrondi cyclique de (D/l)J ; colonnes c_j
plancher/plafond de t ; Y=floor((F−t)/l)J+diag(F−c_j−l floor((F−t)/l)).
C=[[0,X],[Xᵀ,Y]] garde exactement les marges ; E=C−A* a norme <=2m.
Le vecteur de Perron à deux niveaux donne vᵀEv=0 et ||Ev||²<=1/(4q²).
Le complément de Schur donne la borne. Outils d'arrondi et de perturbation
connus ; l'écart additionnel des entrées entières est la cible distincte.

Ordre optimal : pour m3, r1/q pair ou r2/q impair, les cubiques exactes
donnent q³(M−lambda)->4/81, q⁴(1−lambda²/M²)->8/81 et
q⁶(lambda^(-2)−M^(-2))->8/81. Ne pas annoncer la constante générale 1
comme optimale, ni une constante positive pour chaque famille sans preuve.
Preuve proofs/integer_gap_asymptotics.md, relue par root, counterexamples
et literature. Pas de formalisation compilée ni de nouveauté établie.

Validation globale : 126 tests PASS en 9,472 s, total 18,189 s ; journal
reports/round8_validation.log. Trois optima m4,n9/10/11 couvrent exactement
12 302 424 matrices via exclusions de marges et 2 103 tables énumérées.
Valeurs carrées : (7+sqrt13)/2, (9+sqrt17)/2, plus grande racine de
z⁴−15z³+61z²−39z+1. Types : 1,3,1 ; multiplicités : 96,648,576.
Cinq constructions jusqu'à dimension dix passent 35 mineurs dominants
rationnels directs, en plus des identités de résidu. Audits : 17 et 16
altérations rejetées. Aucun nouveau transducteur opérationnel compté.
Sources et archives régénérées sans réécriture, empreintes contrôlées.
Registre FCL-043 à FCL-046. Noyau src inchangé, aucune dépendance nouvelle.

## Septième boucle : trois états, toutes les sommes

Poser M(n,m)=min ||A||_2 sur matrices entières non négatives m×m de somme n.
À deux tours, succès s=M^(-2). La preuve integer_matrix_extrema.md détermine
M(n,3) pour tous n>0, sans supposer l'équilibre des marges : elle l'impose
par une exclusion utilisant la somme des carrés des degrés.

n<=3 : M=1 ; n=3q : M=q ; n5 : M=2cos(pi/7).
Pour n=3q+1,q impair : M=(q-1+sqrt(9q²+14q+9))/4.
Pour n=3q+2,q pair positif : M=(q+2+sqrt(9q²+4q+4))/4.
Pour n=3q+1,q=2h,h>=1 : M est Perron de
[[0,h+1,h],[h+1,0,h-1],[h,h-1,1]], polynôme
z³-z²-(3h²+2)z-(2h³-h²-4h-1).
Pour n=3q+2,q=2h+1,h>=1 : M est Perron de
[[0,h+1,h],[h+1,0,h+1],[h,h+1,1]], polynôme
z³-z²-(3h²+4h+2)z-(2h³+3h²-1).
Les deux familles cubiques ont une unique orbite sous permutations
indépendantes des lignes et colonnes. Pas d'unicité générale dans les autres.

Étape décisive : la relaxation à marges équilibrées donne un quotient 2×2.
Pour les parités obstructives, la case singleton a>=1 coûte strictement trop ;
à a=0, sym(A)=C+(x+y)D/2+dL, x,y,d>=0. Le vecteur de Perron de C a un ordre
strict qui rend v^t Dv et v^t Lv positifs. Cela prouve le minimum entier,
pas seulement sa découverte dans une grille. Voir sections5.1–5.3.

n7 : M² est la plus grande racine de z³-11z²+33z-16 (~5,71871), strictement
sous le minimum binaire3+2sqrt2 (~5,82843). Le raccourci qP+reste est également
réfuté. Aucun contre-exemple à l'équilibre général des marges n'est conclu.

Famille m>=3,n=m²-1 : M=(m-1+sqrt(m²+2m-3))/2. TOUS les minimiseurs sont,
à permutations près, [[0,1^t],[1,C]], C entière non négative de taille m-1
avec toutes ses marges m-1. Preuve near_square_integer_extrema.md : extension
explicitement attribuée de Cioabă–Gupta–Marques2024, sans connexité supposée.
Relectures indépendantes : root et counterexamples pour cette famille ;
root, counterexamples et kernel pour la classification3×3.

Audit literature/round7.md : Cioabă–Gupta–Marques2024, thèse Gupta2025,
Kostić et al.2024 et Cheng–Weng2025 lus dans les passages identifiés.
Les quotients et comparaisons Perron sont connus, y compris sans connexité.
Aucun énoncé couvrant toute la classification entière3×3 n'a été identifié
par cette recherche bornée ; nouveauté NON établie. Schwarz1964 non obtenu.

Validation : python3 -B reproduce.py PASS,113tests en8,602s,total16,758s.
Journal reports/round7_validation.log. Six optima exacts n7..12 sur288925
matrices, tous blocs vides inclus ;36 matricesbinairesn7 contrôlées en plus.
19types minimaux, toutes multiplicités certifiées. Générateur récursif,
vérificateur indépendant étoiles/barres ; sept mineurs principaux entiers
et intervalles de racines rationnels. Pas de filtre sur les marges.
Trois modèles rationnels supplémentaires,23loisconditionnelles complètes.
Succèsn7=1000000000/5718709703 ; n8=732050807/5464101614.
N13/n14 : valeurs couvertes analytiquement ; pas de certificat exhaustif fini
supplémentaire. Classification numérique n14 reste exploratoire.
SHA certificate.json e192b6ad441c036a303c0a827f25a92a81461ffd61e1dd123dbb92cb4df089d8.
SHA operational_certificate.json03ab54f5f1d88609e6c07daf2cb234ec01332ea8ebbcceb5d52e7bb18a634488.
Le noyau src et les anciens certificats sont conservés. Seule l'empreinte du
lanceur racine change dans le manifeste d'entropie antérieur. Aucun effet externe.


## Contrats : ne pas les confondre

1. Préparation p fixe : Q peut être optimisé pour p, avec état initial
   indépendant du label tiré. Même Q pour toutes les politiques adaptatives.
2. Préparations quelconques : un canal E(s|i) lit i une seule fois et transmet
   un état parmi m ; mêmes E et noyaux Q pour toutes p, via E#p. Aucun accès
   ultérieur à i, aucune graine commune extérieure. C'est le contrat actuel.
3. Une graine commune accessible pendant tout l'horizon est une ressource
   persistante extérieure, traitée séparément. La préparation est choisie
   indépendamment de la graine, sauf dans la variante explicitement adverse.

Dans tous les cas, noyaux joints émission/transition dépendant du temps,
horloge externe, m états persistants ; l'enregistreur final du testeur est
illimité. L'interface modulaire choisit l'action avant la réponse. Un même
modèle garantit l'erreur face à toutes les politiques autorisées.

## Résultats actuels : toutes les préparations via un encodeur commun

Le succès s=max_(E,Q)min_iPr(i^T|E(i)) et l'erreur TV robuste1-s sont exacts
pour toutes les lois p et les politiques modulaires. Forme normale avec
T partitions (code initial compris), sans facteur initial a_i libre.
La redirection domine toutes les diagonales depuis chaque état initial ;
l'élagage conserve ensuite les succès pertinents depuis l'encodeur choisi.
Preuve : proofs/preparation_robust_encoding.md.

Écrire n=mq+r, S=(m-r)qlogq+r(q+1)log(q+1). Alors s<=exp(-TS/n).
Pour n>m,r>0, égalité iff n divise T r(q+1), avec construction rationnelle.
Si n<=m, s=1 ; si r=0, s=q^(-T). À n,m fixés, le rapport s/exp(-TS/n)
vaut1-O(1/T), par rotations connexes et courbure du dual, S=0 si n<=m.
Preuve : proofs/robust_capacity_asymptotics.md. Les erreurs tendent vers1
pour n>m ; le gain exponentiel porte sur les succès, pas un écart TV constant.

**Classification complète statique/dynamique.** Succès statique ceil(n/m)^(-T).
Gain dynamique strict iff T>=2,n>m et m ne divise pas n ; égalité partout
ailleurs. Construction à deux partitions équilibrées décalées, norme
strictement inférieure à ceil(n/m), puis prolongement temporel.
Preuve : proofs/robust_two_round_spectrum.md.

**T2.** Une matrice entière A_ab=|P_a intersect Q_b| de taille m×m et somme n
donne succès1/||A||². Optimiser sur toutes ces matrices est exact. Si n<2m,
poser L=ceil(n/(2m-n)) : s=1/[4cos²(pi/(L+2))], réalisé par une forêt de
chemins équilibrés avec bipartition m:m. Isolés permis, pas d'unicité affirmée.
Pour m2,tousn : n=2q donne1/q² ; n=2q+1>=3 donne4/(1+sqrt(1+4q²))².
Cas n<=2 exacts. Preuves robust_two_round_spectrum.md et
robust_two_state_two_round.md. En particulier n8,m5,T2 donne succès1/3.

**n3,m2,tousT.** Comptes des trois paires équilibrés par convexité symétrique ;
formules selon T modulo3 dans proofs/robust_three_labels.md. T1 succès1/2,
T2 (3-sqrt5)/2,T3 1/4,T4 (9-sqrt17)/32. La symétrie complète des arêtes
est spécifique à trois labels ; ne pas l'étendre sans preuve.

**Graine commune extérieure.** Succès min(1,m/n) à tous T, préparation
indépendante de la graine. Si l'adversaire observe la graine avant de choisir
i, E_theta min_i remplace min_i E_theta et rétablit exactement s privé.
À n3,m2,T3 : succès statique1/8, dynamique1/4, graine extérieure2/3.
Ce dernier cas n'est pas une compression admissible à deux états physiques.

## Antécédent couvrant important, à préserver dans toute présentation

Audit literature/round6.md : Frenkel–Weiner2015, Lalonde–Mande–de Wolf2023,
Bergou–Feldman–Hillery2013 lus ; distinctions canal complet/mémoire séquentielle,
enveloppe convexe/graine commune et critères de réussite explicites.

**Lu–Man arXiv1402.5402v3 déf3–4/lemmes3–4 couvre le calcul spectral de
TOUT calendrier fixé**, via alpha-normal labeling. Hypergraphe T-parti
T-uniforme : sommets=blocs temporels, arêtes étiquetées=labels, poids
incidence=probabilités. Multiplicités et composantes vérifiées explicitement.
Avec Lambda=max T sum_e d_e^(1/T)prod_v x_v, sum x_v^T=1, succès normalisé
=Lambda^(-T). Convention Lu–Man rho=(T-1)!Lambda. Le coût antérieur vaut
C_P(d)=Lambda^T quand la première partie est un singleton ; à T2,
A_ab=sum_(e reliant a,b)sqrt(d_e). d≡0 séparé avec C(0)=0.
Preuve et attribution : proofs/partition_hypergraph_bridge.md.

Le minimum spectral du chemin est classique, lu avec preuve dans Csikvári,
On a poset of trees, cor4.8(a),p9. Attribution historique Lovász–Pelikán1973,
original inaccessible. Donc les formules spectrales ne constituent pas en
elles-mêmes un nouvel outil. Le maillon opérationnel et l'optimisation
combinatoire sous contraintes de parties restent les cibles à auditer.
Aucune nouveauté conclue d'une recherche sans résultat ; pas Lean compilé.

## Validation et archives de la sixième boucle

Commande python3 -B reproduce.py : PASS, 101 tests en 3,542 s,total7,554 s.
Journal reports/round6_validation.log ; revue reports/round6_review.md.
Six modèles privés,28 lois conditionnelles complètes,3 extrema adaptatifs
indépendants (820 nœuds par préparation),1 contre-exemple à graine séparé.
Les deux modèles spectraux donnent13 lois ; racines à 80 bits et matrices
rationnelles. Les 16 nouveaux tests vérifient aussi les données altérées.

Vérificateurs sans imports des générateurs ou de src ; le lecteur de lois
est partagé entre les deux vérificateurs indépendants. Optimalité universelle
conditionnelle aux preuves analytiques, pas prouvée par les seules instances.
Régénération temporaire, octets et provenance contrôlés sans réécriture.
Le noyau src et les anciens certificats restent inchangés. Seule l'empreinte
de reproduce.py change dans experiments/round4/entropy_provenance.json.

SHA256 round6 :
- certificate.json :14035c4b0012e37084759772f627b8af1778e175d427fb59ec660c2db8d9a151
- shared_seed_certificate.json :6505474feb5b84ae1c9404551b7f8db8ff50b84d251e016e4c52203bc614d9d5
- spectral_certificate.json :cf52bd1bb4d5eb955a5961486fd458d050aafbfb26929402d80fca3269dcc25b

## Acquis antérieurs conservés

Préparation fixe p : coût concave symétrique et préfixe optimal tous horizons
par majorisation. n=m+1 pondéré : étoile optimale tousT ; avantage dynamique
à un horizon iff p_(m-1)<p_m+p_(m+1), seuil inclus dans la branche sans gain.
Tous n>m,p fixés : étoile éventuellement optimale ; sum_(i<=m)max(p_i,c)=1,
B=sum log(c/p_i)_+, gain résiduel ~cB exp(-1-B/2)(B/N)^N/N, N=T-1.
Preuves majorization_prefix.md,nonuniform_*.md ;85 tests au jalon précédent,
81 témoins pondérés,40 optima encadrés (27 statiques,13 gains dynamiques).

Capacité uniforme C>=K exp(NS/K), égalité arithmétique K|Nr(q+1) ; ratio
hors divisibilité<=2/(e log2) et tend vers1. Optima uniformes n=m+1,m+2
pour tousT, n=m+3,T3 exact. Quatre familles rationnelles, quatre sélections
étoile et exclusion globale n5,m2,T3 : intervalle de largeur<10^-6.
Les 34 cas,4 régimes,10 histogrammes,256 paires et tout round5 passent encore.

Audits antérieurs conservés : rang1 Kubjas–Rosen connu ; reset Yang2023 sous
KL, TV locale Wu–Noé2010 ; sMPS/NTT positives et compatibilité des coupures.
OpenAI catalogue au commit fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb, audit
initial des 8 entrées. Registre reports/claims.json : FCL-001 à FCL-099.

## Prochaine action précise

1. Préserver IG, AC, SC, VO, FC, FX, QC, CP, VP et leurs contre-exemples.
2. Chercher une condition structurelle distinguant les optima qui restent
   sur la face de variance minimale de ceux qui doivent augmenter la variance.
   FX fournit une famille du premier type ; VP réfute l'universalité pour
   les profils contraints non minimaux. Exploiter CP pour les profils minimaux.
3. Auditer précisément la formule et le mécanisme dans les textes primaires
   de c-optimalité contrainte, arrondis de plans et couplages extrémaux.
   La nouveauté et l'importance majeure restent ouvertes.
4. Garder les lots moitié Sol6.1Max/moitié ClaudeOpus5.5High via WSL ; l'envoi
   autorisé couvre la tâche, RESEARCH_QUESTION.md et proofs/integer_gap_limit.md.
5. Préserver le jalon local et son patch, les échecs et toutes les empreintes.

## Dépôt

Branche codex/first-milestone, Git isolé, aucun distant. Commits antérieurs
cedc528,28d0a81,60e0bc4,62a1838,1c71f85,57332a2,1575b87,7ed254b,30fda07 ; dernier commit via git log -1.
Patch reports/seventh-milestone.patch basé sur 57332a2 (code et construction) ;
reports/eighth-milestone.patch basé sur 1575b87 (stabilité générale). Les deux
sont hors suivi ; anciens patchs conservés. Le patch du neuvième jalon est
reports/ninth-milestone.patch, basé sur 7ed254b. Le dixième jalon dispose de
reports/tenth-milestone.patch, basé sur 30fda07. Le onzième dispose de
reports/eleventh-milestone.patch, basé sur ebe732b. Le douzième dispose de
reports/twelfth-milestone.patch, basé sur 1c3a625. Le treizième utilise
reports/thirteenth-milestone.patch, basé sur 0c8f22c. Le quatorzième utilise
reports/fourteenth-milestone.patch, basé sur 41816fc. Le quinzième utilise
reports/fifteenth-milestone.patch, basé sur 317b5de ; dernier commit via git log -1.
Le seizième utilise reports/sixteenth-milestone.patch, basé sur abbcf1b.
Le dix-huitième utilise reports/eighteenth-milestone.patch, basé sur9dfacdb.
Le dix-neuvième utilise reports/nineteenth-milestone.patch, basé sur1e3dd0b.
Le vingtième utilise reports/twentieth-milestone.patch, basé surca269e5.
Aucun push, publication, contact, paiement, licence,
installation globale, tâche planifiée ou calcul laissé en arrière-plan.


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


## Jalon44 — inversibilité du support médian p10/A<B

MD44/FCL-202 : D>0 sur les quatre domaines nécessaires, pour λ∈[0,1],
les deux bords inclus. 56 simplexes,92400 coefficients exacts reconstruits
indépendamment,24 mutations de certificat et4 géométriques rejetées.
Contre-revue analytique Sol6.1Max favorable. Aucun cas exclu par ce lemme ;
40 cas signés restent ouverts. Rationalité générale et objectif majeur ouverts.

Seize profils IG réalisés contrôlés exactement n'ont pas de racine critique
dans(0,1) ; diagnostic borné uniquement. Les essais directs sur C et sur
deux masses sont conservés comme échecs de représentation, sans conclusion
de signe général. Claude44 a terminé en810,477s, délai1800s sans relance ;
une erreur de transcription du prompt (v0_y=l au lieu de r) est documentée.
Aucune conclusion de sa matrice erronée n’est incorporée. Son exemple symétrique
est vérifié mais incompatible avec les fractions IG ; le filtre global
reste conditionnel et ne donne aucune exclusion dans l’essai ciblé.

## Validation44 ciblée PASS

415 tests en48,996s. Le nouveau raccord du lanceur global exécute réellement
les cinq contrôles44 vers un répertoire temporaire : PASS en37,070s.
92400 coefficients,56 cartes,29 mutations distinctes rejetées (24 certificat,
4 géométrie,1 manifeste). Inventaire82 entrées ;1978 fichiers historiques
hors les six fichiers de suivi/lanceur inchangés ;201 affirmations préservées,
registre202. Les lots scientifiques≤43 ne sont pas rejoués.

Un Claude Opus5.5High (810,477s sur1800s), un Sol6.1Max. Erreur du prompt
Claude documentée ; aucun résultat de matrice fautive accepté. La revue
MD44 est persistée, la revue conditionnelle R3 reçue et intégrée ; tous
les calculs sont terminés. Tour44 classé progrès vérifié structurel,
sans nouveau cas exclu ni percée majeure. Les40 cas signés restent ouverts.

Piste suivante : exploiter la comparaison globale d'énergie sous PSD et
stationnarité, en distinguant le rang singulier et les contraintes physiques.
Les correcteurs constants de masses déjà réfutés dans cette représentation
ne doivent pas être relancés sans modification mathématique motivée.


## Jalon45 — obstruction planaire vérifiée

MP45/FCL-203 : aucune selle globale p10/A<B, triangle haut, s−, ni son
complément1110/p01/bas/s+, sous le contrat précis. Deux rangées donnent
θ=Θ/(τβ), β>0 ; ST imposeν>1/3. F=Θ−2αSτβ est strictement positif
aux deux bordsλ0 etλν, donc par affinité dans l'intervalle : contradiction
à la masse cube001 non négative.3780 coefficients indépendants sur six
simplexes,2327 positifs ;10 mutations scientifiques rejetées.

Contrat complémenté et couverture audités :4cas supplémentaires exclus,
36 ouverts,18 après complément ;4mutations de couverture rejetées. Les
collisions avec colonnes supplémentaires et les autres branches restent
séparées. Aucune inversionD/Ψ ni équationC n'est requise par MP45.

Claude45 terminé en511,231s, un appel Opus5.5High sous plafond1800s.
Son modèle est corrigé avant envoi ; propositions U/W/F auditées :82 identités exactes. F(1)<0 partout
sur les domaines nécessaires, contrôlé par840 coefficients indépendants ;
la région d’exclusion proposée est donc vide ici. Aucune nouvelle case
exclue par ces propositions, distinctes de l’affirmation203. Un Sol6.1Max. Objectif majeur
actif ; aucun résultat de rationalité centrale générale revendiqué.

Validation45 ciblée PASS : 415 tests en 48,984 s ; quatre nouveaux contrôles
rejoués depuis le raccord réel du lanceur global en 10,989 s. Quinze mutations
rejetées (10 certificat, 4 couverture, 1 manifeste), inventaire de 81 entrées.
Les 202 affirmations antérieures et 2028 fichiers historiques hors les six
fichiers de suivi/lanceur sont préservés. Aucun ancien calcul lourd rejoué.
Tour45 classé progrès vérifié ; aucune percée majeure générale revendiquée.

Piste suivante : combiner les bornes affines sur λ avec les contraintes de
masses et ST sur les branches restantes. Les fenêtres et résultants mixtes
archivés ne suffisent pas ; une nouvelle implication analytique est requise
avant toute extension des calculs.

## Jalon46 — restrictions régionales vérifiées

Le tour45 constitue un progrès vérifié. MS46/FCL-204 exclut17 simplexes
bas/s− et11 haut/s+ en conservant la contrainte ST ν≥k(1−λ). Les trois
bords rationnels rendent la forme de masse strictement positive :81060
coefficients indépendants,20 mutations rejetées. MR46/FCL-205 exclut en plus
le simplexe0 bas/s+ par la projection Pν(X,Z). L'identité d'adjugée
DZ=3(p+q)NZ>0 donne D>0 sans inversion préalable ; H>0 impose une masse
ligne11 négative.6325 coefficients indépendants,10 mutations rejetées.

Les29 simplexes sont une couverture régionale, pas29 phases ou une fraction
de volume. Parmi les50 simplexes encore étudiés après45,21 ne sont pas
exclus. Les36 cas signés restent ouverts. Quatre mutations de couverture
et48 identités des pivots/projecteurs sont contrôlées. Rationalité centrale
générale, nouveauté historique et percée majeure non établies.

Un Sol6.1Max et un Claude Opus5.5High ; Claude terminé en646,613s sous
plafond1800s, un appel sans relance. Ses propositions de dualité sont
séparées des preuves MS/MR46. Les diagnostics mixtes sont conservés ;
ils ne donnent aucun candidat admissible.

Claude46 T0 final :328 identités exactes. Le premier essai avec trois
divisions flottantes est archivé et rejeté comme validation exacte ;
la version Fraction et ses contrôles de types passent. Dualité conditionnelle
relue : singularités par supremum quadratique, monotonie seulement large
sans hypothèse supplémentaire, coupes strictes avec gradient non nul.
Sur le simplexe1 bas/s+ restant, les quatre comparaisons ψ0,ψ∞,ΓS1,ΓS2
à Bsharp ne donnent aucune exclusion ; leurs coefficients de différence
sont tous non positifs. Ne pas relancer ces mêmes comparateurs sur cette
région. Prochaine cible : une contrainte supplémentaire de stationnarité
ou une coupe duale certifiée sur ce simplexe, avec PSD/PD explicitement
établie. Les hypothèses conditionnelles ne doivent pas devenir des acquis.

Validation46 ciblée PASS : les quatre nouveaux contrôles sont réellement
rejoués depuis le raccord du lanceur global en29,111s.87385 coefficients,
328 identités T0,48 identités de pivots et35 mutations rejetées ; inventaire
102 entrées. Trois profils IG réalisés confirment la non-vacuité arithmétique
des régions sélectionnées. Les203 anciennes affirmations et2074 fichiers
historiques hors suivi/lanceur sont préservés ; registre205. Le noyau et
ses tests sont inchangés : la suite415 du jalon45 reste la référence,
sans nouvelle exécution annoncée. Tous les calculs et revues sont terminés.
Tour46 classé progrès vérifié régional, sans fermeture de phase entière.

## Tour47 en cours — équation critique selon ν

Base1b70e67 ; lots≤46 gelés. Un Sol6.1Max examine le seul simplexe restant
bas/s+ par la projection Pν et l'équation critique d'enveloppe ; un Claude
Opus5.5High travaille les coupes duales et l'hypothèse PD, un seul appel
avec délai1800s, sans relance. L'identité Cν=2(NZ Ry−NX Ru) passe dans le
modèle constructeur. Le premier certificat Bernstein a un coefficient
négatif ; une élévation23→24 ne l'élimine pas. Ces diagnostics ne ferment
aucun cas et restent en attente d'une vérification indépendante.

Root a vérifié quatre profils IG intérieurs au simplexe1, dont trois
approchent son sommet limiteV5 : aucune racine critique dans(0,1).
Sept identités polynomiales justifient la famille arithmétique infinie
(l,r,a,b,s)=(3n+1,3n+2,n−3,2n+3,+1), n pair≥10. Le contrôle critique
reste limité aux trois valeurs n=10,100,1000 ; aucune conclusion générale
en n. Les36 cas signés restent ouverts ; fermer cette branche retirerait
exactement deux cas nouveaux selon le catalogue45. Objectif majeur actif.

## Validation47 ciblée PASS — état final

Les cinq nouveaux contrôles sont réellement rejoués depuis le raccord du
lanceur global en40,538s :124170 coefficients,17 identités critiques,
cinq identités Claude,25 pivotsLDL,quatre profils et sept identités de
famille.25 mutations sont rejetées ; inventaire120 entrées. Les205
anciennes affirmations et2130 fichiers historiques hors les six fichiers
de suivi/lanceur restent préservés ; registre206. La suite415 inchangée
du jalon45 n'a pas été relancée. Aucun calcul ni revue en cours.

ML47 ferme bas/s+ avec MR46 ;34 cas signés restent ouverts,17 après
complément. Tour47 classé progrès vérifié, sans percée majeure générale
revendiquée. Prochaine cible : les13 simplexes bas/s− et7 haut/s+ restants
du support p10/A<B, en recherchant une implication critique–masse nouvelle
et sans transférer automatiquement le multiplicateur ML47. Les autres
supports et les collisions complètes conservent leur statut antérieur.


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

## Consigne utilisateur persistante — durée Claude

Pour les prochains appels Claude CLI, supprimer toute limite de durée :
aucun `timeout` d'exécution et aucune interruption automatique à30minutes.
Les délais d'observation des outils restent de simples retours de contrôle,
sans relance du processus. Cette consigne ne change pas les plafonds des
expériences Python. L'appel48, lancé avant la consigne avec1800s, a terminé
normalement en1610,194s ; ses paramètres historiques restent conservés.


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

## Tour49 en cours — contraintes quadratiques sans division

Baseebd85d6 ; lots≤48 gelés. UnSol6.1Max traite les13cartesp10bas/s−,
rootp01, unClaudeOpus5.5High traite le supportextrême. L'utilisateur a
explicitement autorisé le nouveau prompt49 après rejet automatique ;
un seul appelClaude lancé, sans aucune limite de durée.

La combinaisonCν+κNXH exploiteNXH=−τNX²m11≤0 et traite toutes
singularités sans hypothèse de signe. ConstructionSolκ=13/8 positive
sur13cartes,622440coefficients ; vérification indépendante encore en cours.
Les diagnosticsp01 mixtes et la réduction entière à petites populations
sont conservés.14cas signés restent officiellement ouverts à ce checkpoint.
Objectif majeur actif ; aucune rationalité générale ni nouveauté établie.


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

Contre-revues finales49 favorables : EX49 etP01H49 parSol6.1Max ; ML49
etP01L49 parroot. Le prochain raccordcollision est identifié : CU38 couvre
1000haut etsoncomplément1110bas ; reste principalement le supportfusionné
1000bas strict avecquatre lignesP10 etliberté douceκ, etsoncomplément.
La projection doit imposeru=z,w=x ; ne pas réutiliser sans preuve les
masses uniquesp10/p01. Le replay ciblé du lanceur49 est en cours.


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

## Tour50 en cours — collision complète

Basefbb9428 ; lots≤49 gelés. La projection scalaire suru=z,w=x conserve
le couplage libreκ et annule exactement les variationsθ,η,κ sur la courbe.
La faisabilité des masses douces donne3≤4ρ+αS≤4. Les domaines fermés
ont35cartes s− et2cartes s+. Deux reconstructions, par paires et parcomptes,
concordent surles matrices, marges etpolynômes.

Le critique purC/T échoue enreprésentationBernstein surles domainescontinus,
malgré1373profils entiers finis de signepositif. L'obstructionphysiqueJ/T,
avecJ=3qλC−2B(1−λ)²Q, passe les37cartes pourλ∈(1/3,1).
Contrôle indépendantPASS :164835coefficients,1147faces,37évaluations,
44identités polynomiales et32marginales ;22mutationscertificat et5réduction.
La preuve sansdivision etla contre-revue du raccord sont en finalisation.

Le raccord conditionnel vérifie104cas signés de collision,24certificats
Farkasdirects etleurs compléments, sixidentités de prix. Il vise l'exclusion
de toute la brancheTP39àdeuxpairesdures, pasla rationalité générale ni les
branches àune seulepaire. Claude50 autorisé explicitement après refus du
contrôle automatique : ununiqueappelOpus5.5High sanslimite de durée reste
en cours, sansinterruption nirelance. Objectifmajeur actif.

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

## Validation53 finale PASS

Deux nouveaux vérificateurs exécutés depuis le vrai raccord du lanceur global,
avec deux rejets non estimables et contrôle du manifeste Sol (20empreintes).
2537fichiers historiques hors sixsuivi/lanceur et219affirmations antérieures
préservés ; registre221. La suite415tests inchangée n'est pas relancée.
Preuve NP53 contre-relue, projection tangentielle explicitée. Aucun processus
Claude ou Sol53 restant ; Claude a terminé en70,459s sans limite de durée.
Tour53 classé progrès vérifié. Objectif majeur actif : la portée externe
reste à établir. Prochaine cible théorique : borne universelle explicite
sur le degré algébrique, sans annoncer la conjecture64 comme démontrée.

## Validation54 finale — preuve analytique et audit de provenance

Q54/FCL-222 et DG54/FCL-223 sont contre-relus et gelés : degré universel
au plus32, sans hypothèse de non-dégénérescence originale. Le lemme Q54
couvre même les quadratiques individuelles indéfinies lorsque leur maximum
est coercif. Le manifeste Sol compte13empreintes (4propres,9dépendances).

L'audit54 est exécuté depuis le vrai lanceur global : empreintes, provenance
et tableau binomial uniquement, AUCUN nouveau test scientifique ni preuve
mécanique. 2566fichiers historiques hors sixsuivi/lanceur et221affirmations
antérieures préservés ; registre223. Les415tests historiques inchangés
ne sont pas relancés. Rapport dans reports/round54_validation.json.

Claude54 a terminé son unique appel générique en377,744s, sans délai maximal,
et retrouve indépendamment la réduction32 ; aucun appel ne reste actif.
Tour54 classé progrès analytique vérifié par contre-revue. La nouveauté
spécifique et la portée majeure extérieure restent non établies. Objectif
actif ; questions suivantes dans reports/round54_next_steps.md.

## Validation55 finale PASS — corps joint et contrôle distinct CR55

JT55/FCL-224 et UW55/FCL-225 sont contre-relus et gelés : un même corps
réel de degré≤32 contient valeur, potentiel et couplage optimal sur≤16orbites.
Le polytope étiqueté optimal du profil canonique fixé est défini sur ce corps.
Le manifeste de revue compte11empreintes. La preuve reste analytique.

CR55/FCL-226 est distinct : circuit catégoriel à quatre tours de rang5,
mineur principal192, contrôle par déterminants et une mutation rejetée.
Ses marges ne sont pas annoncées IG/CP ; aucune exposition énergétique,
optimalité globale ni valeur de degré>6 n'est établie. Candidat pour la suite.

Le raccord du lanceur global passe en0,442s (audit total0,618s), avec une
reproduction scientifique limitée à CR55. Inventaire2306entrées ;2592fichiers
historiques hors sixsuivi/lanceur et223affirmations antérieures conservés ;
registre226. Les415tests historiques inchangés ne sont pas relancés.
Rapports dans reports/round55_validation.json et.log.

Claude55 a terminé normalement son unique appel générique en894,349s,
sans limite de durée. Sa revue est auditée, ses erreurs et allégations de
calcul non vérifiées ne sont pas importées. Tous les processus55 terminés.
Tour55 classé progrès analytique et géométrique vérifié ; objectif majeur
actif, nouveauté spécifique et portée majeure extérieure non établies.

## Validation56 finale PASS — exposition stricte et marges CP

CR56/FCL-227 et EF56/FCL-228 sont gelés après contre-revue indépendante.
Le nouveau circuit a variation de rang5 et sa face de transport optimale
est exactement un segment sur sept orbites ;27slacksstricts sont certifiés.
Les marges CP sont positives pour m9T4r5q6mod40. Ni point-selle énergétique
global, ni valeur IG de degré>6 n'est établi.

Les quatre contrôles exacts passent depuis le vrai raccord du lanceur global
en0,611s ; audit total0,794s, quatre mutations rejetées,2337empreintes.
2623fichiers historiques hors sixsuivi/lanceur et226affirmations antérieures
sont préservés ; registre228. Les415tests historiques inchangés ne sont pas
relancés. Rapport reports/round56_validation.json.

Une complétion particulière de couche3 testée numériquement n'est pas un
candidat global ; aucune exclusion générale n'en est tirée. Sol6.1Max a
terminé et gelé17empreintes. Claude56 : aucun appel lancé ; envoi du seul
prompt préparé bloqué par contrôle automatique et autorisation utilisateur
explicitement demandée. Aucun résultat ne dépend de cette revue éventuelle.
Tour56 classé progrès exact de construction ; objectif majeur actif,
nouveauté spécifique et portée majeure extérieure non établies.

## Validation57 PASS — appel Claude56 toujours en cours

Les trois nouveaux contrôles exacts sont exécutés depuis le raccord réel
du lanceur global en0,833s,1,022s validation comprise. Ils couvrent4400cellules,
72marges,36stationnarités,4identités d'échange,1280contrôles d'étendue et
5mutations rejetées. Inventaire2383entrées ;2659fichiers historiques hors
sixsuivi/lanceur et228anciennes affirmations inchangés ; registre230.
Les415tests historiques inchangés dujalon45 ne sont pas relancés.

SO57 etEE57 sont gelés et contre-relus. Les sorties numériques restent
séparées des certificats. Objectif majeur actif, aucune portée majeure
extérieure ou priorité historique annoncée.

Claude56 : accord explicite utilisateur reçu, UN appel Opus5.5High lancé,
sans limite de durée. Session exec79442 ; PID lanceur246334, Claude246336.
Observer le même appel, ne pas relancer. Le prompt et la commande sont
gelés ; result.json,stderr.log et futur run.json de round56_claude restent
évolutifs et exclus de l'inventaire scientifique57. Aucun résultat Claude
importé à ce checkpoint. La photographie56 « autorisation en attente »
est historique et volontairement préservée.

## Validation58 finale PASS

Les deux contrôles NS58 indépendants sont exécutés depuis le raccord réel
du lanceur global en0,600s,0,786s validation comprise. Ils couvrent108orbites,
3887000cellules par symétrie,230marges et115stationnarités étiquetées ;
5mutations rejetées. Inventaire2428entrées ;2709fichiers historiques hors
sixsuivi/lanceur et230anciennes affirmations inchangés ; registre231.
Les415tests historiques inchangés dujalon45 ne sont pas relancés.

Un conflit d'empreinte documentaire initial est conservé : une note root
ajoutée pendant le gel a été séparée du fichier lu par Sol ; le manifeste
Sol est resté intact et la validation finale passe. Aucune preuve modifiée.

NS58 est gelé et contre-relu. Les critères SC/CI restent correctement
attribués aux tours antérieurs. Le scan complémentaire120profils n'a aucun
candidat passant son filtre heuristique non linéaire ; ses itérés incomplets
ne sont pas des exclusions. Un raffinement m33/T4 retombe sur x=u,y=0.
Les autres profils non convergés restent dans refinement_queue.json.

Claude56 toujours non terminal lors de la dernière observation sur79442,
PID246334/246336, sans limite de durée ni relance. Aucun résultat importé.
Objectif majeur actif : pas de nouveau degré>6, de priorité historique ou
de portée majeure extérieure établie.

## Validation59 finale PASS

Les deux nouveaux contrôles exacts sont réellement exécutés depuis le
raccord du lanceur global en0,585s,0,774s validation comprise. Ils valident
le témoin direct O59, le complément de NS58 et la relecture exacte VO19,
avec unicité des potentiels par connexité. Cinq mutations sont rejetées.
Inventaire2454entrées ;2758fichiers historiques hors sixsuivi/lanceur
et231anciennes affirmations inchangés ; registre232. Les415tests historiques
inchangés dujalon45 ne sont pas relancés.

O59 réfute y0 universel, même avec huit catégories présentes. La réunion
des deux plans y0/y=x−u−z+w reste une question distincte. Le scan100profils
T3à7 a terminé78,414s sans candidat convergé violant les deux seuils ;
aucune preuve universelle. La file de raffinement conserve notamment un
profil m32T7r26q9283 encore numériquement imprécis.

L'appel Claude56 reste vivant sur session79442, PID246334/246336, sans
limite de durée ni relance. Aucun résultat importé ; ses sorties évolutives
restent hors inventaire. Tous les nouveaux calculs Python sont terminés,
chacun sous600s. Objectif majeur actif, borne32 inchangée, aucun nouveau
degré>6 ni priorité historique ou portée majeure extérieure établi.


## Audit documentaire openai/math — 11 octobre 2026

À la demande de l’utilisateur, copie publique superficielle récupérée dans
.research_sources/openai-math à fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb.
Deux agents Luna Max : pertinence mathématique et formalisation.
Pistes concrètes : certificat PSD rationnel LDL et conventions exactes
Bernstein/intervalles. Aucune compilation Lean ni exécution des certificats
externes ; aucun nouveau théorème IG importé. Rapport :
reports/openai_math_audit.md ; provenance et notes dans
experiments/openai_math_audit/. Le registre conserve ses238 affirmations
scientifiques ; seule une entrée d’audit documentaire est ajoutée.
Travail64 préservé séparément, cas196− encore ouvert. Objectif majeur actif.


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
