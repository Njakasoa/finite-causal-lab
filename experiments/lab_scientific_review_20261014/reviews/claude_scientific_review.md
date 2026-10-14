# Revue de la proposition de Claude — portée scientifique et fidélité aux sources

Date : 14 octobre 2026. Revue locale de Luna Max, à partir de la réponse archivée et des sources du dépôt. Ce document vérifie la fidélité éditoriale et la portée des énoncés; il ne constitue ni une expertise scientifique humaine ni une relecture complète de toutes les preuves.

## Avis

La réponse de Claude fournit une bonne ossature éditoriale : elle sépare les contrats, réserve les revendications de nouveauté, distingue les statuts de preuve et propose de déplacer les journaux et identifiants dans un supplément. Plusieurs calculs d’exemples concordent avec les sources. Mais Claude déclare explicitement n’avoir lu aucun fichier local, aucune source primaire et n’avoir rien compilé; son propre avis se fonde sur un résumé et quelques calculs à la main. La proposition ne doit donc servir que de brouillon.

La proposition n’est pas publiable telle quelle. Elle contient 24 appels à `\aligner{...}`, plusieurs attributions bibliographiques encore à vérifier, une erreur de statut GH.5, des formulations trop larges sur certains degrés algébriques, et un nombre d’« obligations ouvertes » ambigu. Elle ne comprend ni correspondance réalisée des 262 affirmations, ni bibliographie vérifiée, ni preuve que le bloc LaTeX compile.

## Corrections scientifiques à appliquer avant de reprendre le texte

### 1. GH.5 est déjà compilé dans sa portée tensorielle complète

La ligne 629 de la proposition porte `A ; Lp : critère et réalisation compilés`, tandis que le registre FCL-062 décrit encore la formalisation comme partielle et dit que le raccord transducteur/succès reste ouvert. Ces statuts documentaires sont en retard sur les modules actuels.

G032 compile `finite_gh_integer_attainment_iff`, `finite_gh_integer_minimum_eq_iff` et `finite_gh_integer_gap_pos_iff`. Ils donnent l’équivalence nécessaire-suffisante des deux divisibilités GH.5 pour le domaine entier complet : `m,T≥2`, `q≥1`, `0<r<m`, sans hypothèse initiale de marges équilibrées, de support ou de symétrie. La portée inclut les cas `b=0` et `k=0` ou `k=T−1`. La suffisance et l’existence d’un tenseur entier de profil GH sont aussi compilées par `finite_gh_integer_realization` / `finite_gh_integer_construct_profile`.

G041 compile séparément le pont causal : l’erreur minimax opérationnelle vaut `1−M^(−T)` et une machine commune l’atteint pour toutes les préparations et politiques de sa portée. La composition de G032 et G041 donne donc la conclusion opérationnelle en cas d’atteinte GH. En revanche, l’algorithme cyclique décrit dans la preuve analytique n’est pas à qualifier de « procédure cyclique formalisée » sans établir une correspondance précise avec le terme Lean de construction. Dans le corps, marquer le critère tensoriel et son existence comme compilés; présenter le raccord à la machine comme l’assemblage de deux théorèmes compilés, sauf si un théorème combiné est effectivement cité.

### 2. Le compte « 450 » désigne des objets différents selon le registre

Le texte propose de laisser « 136 supports et 450 obligations » ouverts (lignes 51 et 1031). Ce libellé doit indiquer sa source et son univers.

FCL-235 concerne un lot fini de 480 cartes (120 profils × quatre cartes) : 450 cartes ont des intervalles de marges impossibles et sont donc éliminées; les 30 restantes sont exclues par des signes rationnels exacts. Ce nombre de 450 n’est pas une quantité ouverte. FCL-261 rapporte séparément 664 obligations signées, dont 214 exclues et 450 sans borne trouvée, ainsi que 136 supports encore non fermés parmi 154. Si le texte conserve le second nombre, il doit le définir comme le reste de ce décompte précis FCL-261, et le séparer des 450 cartes rejetées de FCL-235. Un nombre nu « 450 obligations ouvertes » prête à confusion et n’est pas une synthèse fidèle des deux lots.

### 3. Restreindre le résultat de degré 32 à son contrat asymptotique

Le théorème de degré 32 des lignes 771–789 doit être annoncé comme un résultat analytique pour le contrat IG/CP/PB : `m,T≥2` et `0<r<m` fixés, puis `q→∞` dans une classe CP suffisante. Il ne porte pas sur des problèmes finis arbitraires, toutes les graines possibles ou tout profil non canonique. Il ne borne pas les coordonnées d’un optimum à q fini. FCL-224 et FCL-225 portent, eux aussi, sur un maximum quadratique et des témoins dans la portée d’un profil canonique fixé; ne pas les transformer en énoncés sur tous les optimiseurs.

La proposition de classe limite peut être comprise, mais elle doit conserver ses paramètres fixés avant la limite et la restriction à une classe. La borne 32 reste analytique et non formalisée. L’abstract gagnerait à rattacher explicitement le degré à ce régime au lieu de le laisser comme une borne sans hypothèses immédiatement visibles.

### 4. Ajouter la borne globale à trois tours, qui manque au plan scientifique

Le projet annonce le degré 32 mais ne formule pas le résultat distinct FCL-180 : à `T=3`, pour tous les paramètres IG admissibles, le minimum et des témoins optimaux peuvent être pris dans un corps de degré au plus 6. La preuve analytique couvre quatre branches : `k=0` ou `k=2`; `k=1,h=0`; `k=1,h>0` et `r f_H` entier; et `k=1,h>0` et `r f_H` non entier. La condition `r f_H` entier n’est donc qu’une branche, pas l’hypothèse de tout le théorème. Ce résultat est non compilé en Lean et ne doit pas être confondu avec le résultat D6 compilé, beaucoup plus particulier. Comme l’article vise l’ensemble du laboratoire, ajouter ce théorème et sa portée, ou expliquer explicitement pourquoi il est omis.

### 5. Maintenir les quantificateurs mesurables sous la loi intégrée

G043 compile la réduction des politiques à graine privée mesurable vers un mélange fini de tables, et les valeurs de la loi observable intégrée sur les transcripts, pour les espaces de graines dans l’univers Lean fixé. Cela ne formalise pas une mesure générale complète sur `Ω × trajectoires`; la représentation de mémoires privées mises à jour est également distincte. Le texte a raison de laisser cette mesure produit dans les questions ouvertes (ligne 507), mais l’abstract et la proposition de robustesse doivent dire qu’il s’agit de lois de transcript intégrées, pas de loi jointe portant aussi sur la graine.

### 6. Garder D6 dans son seul régime et expliciter l’échelle énergétique

Le résultat degré six correspond à `(m,T,r)=(16,3,10)` avec `q≡7 mod 45`, sous le contrat IG/CP/PB et pour les paramètres fixés. Les formules d’exemple C sont cohérentes : `p=5/8`, `β=7/8`, `g=45/64`, `V=2`, `c=g/V=45/128`, puis `Γ=c²/(2m)=2025/524288` pour `m=16`; la constante est `C=Γ E*`, et non `Γ` seul. Le manuscrit doit définir `E*` et conserver le facteur `c²/(2m)` utilisé dans la formule générale de l’énergie.

Le critère GH spécialisé donne l’atteinte exacte pour `q≡5 mod45` (pour `q≥6`), alors que la limite D6 examinée est la classe obstructive `q≡7 mod45`. Le pont compilé G044 identifie la constante D6 seulement pour les classes suffisantes compatibles qui possèdent un témoin `q₀≡s (mod P)` et `q₀≡7 (mod45)`; il ne ferme pas les autres classes et ne donne pas de période minimale. Le contrôle de période suggéré dans la réponse est pertinent : les classes d’atteinte GH et la classe D6 positive ne doivent pas être amalgamées. Le code établit cette distinction via la période de récupération des classes et la progression commune; ne pas annoncer `45|P` comme nécessaire si la preuve n’en a pas besoin.

### 7. Exemples finis : bons contrôles, mais pas de théorème spécialisé compilé

Les vérifications `n=12,T=3` sont arithmétiquement cohérentes : `m=10` donne `D=6,L=2,σ=1/2`; `m=9` donne `D=9,L=4,σ=1/3`; FCL-054 donne le seuil minimal 10 états, analytiquement. La comparaison statique à `m=10` donne `1/8`. L’instance `m=2,n=3,T=3` suit du critère GH et de G041, mais doit être décrite comme une spécialisation exacte de théorèmes généraux, pas comme un nouveau théorème Lean portant sur ce tuple.

La borne d’arrondi `α+Tβ=1/625` est correcte pour des lignes de noyau **jointes**. Les contrôles sur un nombre fini de politiques ne remplacent pas l’uniformité G042. L’exemple D de saturation correspond au mécanisme de FCL-006 et se vérifie par l’événement de correspondance des `T−1` défis; toutefois la réponse n’identifie pas sa variante à un certificat local précis. Elle laisse d’ailleurs « 14 cas exacts » à aligner. Citer la preuve analytique de saturation et supprimer cette mention non vérifiée, ou joindre le certificat exact annoncé.

### 8. Les nombres d’antériorité sont D6-ciblés, pas un audit des 262 affirmations

Les 15 textes à passages consultés et les 8 dossiers partiels/inaccessibles viennent de `manuscripts/degree_six/prior_art_audit.md`, dont la cible est explicitement le problème D6 (tenseur `16³`, masse `16q+10`, classe `q≡7 mod45`, énergie et degré six). Ce décompte ne couvre pas toutes les affirmations FCL-001–262. La proposition annonce une recherche ciblée et ne revendique pas la priorité; garder ces réserves, mais préciser dans le corps et dans le supplément que le nombre est D6-spécifique. Les sources inaccessibles restent non vérifiées; aucune attribution ne peut être extrapolée de leur titre ou d’une citation indirecte.

## Éléments éditoriaux et statut du registre

- Le registre FCL-073 et FCL-075 partage huit entrées identiques de statut G041–G044. Ce sont des notes de portée communes répétées entre les deux revendications; les déplacer vers une note transversale réduirait le bruit sans confondre les deux théorèmes.
- Les mentions FCL-062, FCL-073 et FCL-075 doivent être réconciliées avec les validations G032–G044 avant figer la table de statuts. La longue liste additive de G034–G044 ne doit pas être transformée en 219 lignes Lean dans le corps.
- La proposition contient 24 appels `\aligner{...}`; ils couvrent notamment les définitions C1, les équations source FCL-016/FCL-059, le dual FCL-019, la référence T=2, les degrés par couche, l’invocation spectrale FCL-053, les coordonnées de l’énergie, le polynôme/intervalle D6, les dimensions de réduction, les strates, les contre-exemples et les axiomes/version Lean. Chacun doit être résolu depuis sa preuve locale ou omis avec une limite explicite.
- L’audit n’a confirmé l’absence d’une entrée bibliographique, ni compilé le bloc. Les macros de statut `\niv` et commentaires `% reg:` sont utiles au travail, mais doivent être remplacés/nettoyés avant un PDF de soumission; tous les énoncés du corps doivent avoir une correspondance exacte avec un statut et une preuve du supplément.
- Le plan S9 (carte 262 affirmations vers environ 25 théorèmes du corps) est une proposition, pas une annexe déjà produite. Préparer la carte, les preuves, les certificats et la bibliographie primaire avant de déclarer la synthèse complète.

La réponse Claude a un statut terminal réussi d’un seul tour et affirme elle-même n’avoir lu aucun fichier ni compilé le LaTeX. Ce rapport a confronté ses propositions aux sources locales indiquées ci-dessous; il ne valide pas l’ensemble du manuscrit final ni sa nouveauté.

## Sources locales contrôlées

- `reports/claims.json` : portées FCL-061/062, FCL-180, FCL-218/220/221, FCL-223–225, FCL-235, FCL-261.
- `proofs/general_horizon_integer_margins.md` et `formal/degree_six/DegreeSix/GeneralTensorGHInteger{Minimum,Construction,Arithmetic}.lean`, avec `validation_032/verification.json`.
- `formal/degree_six/DegreeSix/GeneralCausalOperationalMinimax.lean` (G041) et `GeneralCausalMeasurableMinimax.lean` (G043).
- `proofs/sparse_memory_threshold.md`, `proofs/preparation_robust_encoding.md`, `proofs/adaptivity.md`, `proofs/memory_minimax.md`.
- `proofs/universal_degree_thirty_two.md`, `proofs/three_round_integer_type_boundary.md`.
- `proofs/degree_six_integer_gap.md`, `GeneralD6ClassConstant.lean`, `GeneralCausalClassLimits.lean`, validation G044.
- `experiments/round62_search/finite_scope.md`, `finite_verification.json`, `proofs/independent_profile_obstructions_78.md`.
- `manuscripts/degree_six/prior_art_audit.md` et `main_v0_19.tex`.
