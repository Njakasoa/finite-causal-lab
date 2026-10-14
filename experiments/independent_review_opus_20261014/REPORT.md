# Revue indépendante complète du dépôt et validation de `manuscripts/lab_review` — 14 octobre 2026

Relecteur : Claude Opus 5.5 (Claude Code), effort High. La session principale a lu l'article en entier et coordonné six relectures parallèles par sous-agents, chacune dans un dossier distinct.
- Aucun fichier préexistant n'a été modifié. Les 7 fichiers suivis déjà modifiés avant la revue sont restés identiques.
- Aucun commit, aucun push, aucune publication.
- Au plus 2 processus de calcul par relecteur ; chaque commande sous 10 minutes, sauf un `leanchecker --fresh` de 507 s.

Empreintes des livrables relus :
- `main_v0_1.tex` : `fcd3c005…`
- `supplement_v0_1.tex` : `a3825490…`

Rapports détaillés :

| Volet | Rapport |
|---|---|
| Formalisation Lean | [lean/REPORT.md](lean/REPORT.md) |
| Supplément, l. 1–1540 (degré six) | [supplement/REPORT_part1.md](supplement/REPORT_part1.md) |
| Supplément, l. 1540–4800 (catalogue, annexes M et N) | [supplement/REPORT_part2.md](supplement/REPORT_part2.md) |
| Vérifications numériques et exactes de l'article | [numerics/REPORT.md](numerics/REPORT.md) |
| Intégrité, reproductibilité, ZIP, registre | [integrity/REPORT.md](integrity/REPORT.md) |
| Bibliographie et antériorité | [bibliography/REPORT.md](bibliography/REPORT.md) |

## 1. Verdict

**Fond scientifique : validé dans la portée déclarée. Aucune erreur mathématique ni aucun contre-exemple trouvés.**

**Livrables : validation conditionnelle.** Ils demandent une révision mineure du texte, la correction du ZIP et un complément d'antériorité avant toute diffusion hors du labo.

Ce que la revue établit, par niveau :
- **[L] Lean.**
  - Aucun `sorry`, aucun axiome autre que `propext`, `Classical.choice` et `Quot.sound`.
  - Les 219 identifiants cités existent.
  - Les empreintes G044 (489 sources et 489 `.olean`) correspondent.
  - La recompilation et le rejeu noyau (`leanchecker --fresh` sur le cône du minimax causal) passent.
  - Les 10 résultats marqués [L] sont fidèles, dont 2 avec réserve de portée. Le modèle causal est correct : l'action précède l'observation, l'étiquette n'est lue qu'à l'encodage, l'état `Fin m` est la seule mémoire, et c'est bien un inf sur les machines d'un sup sur toutes les préparations et politiques adaptatives.
- **[X] Recalcul exact indépendant de la classe D6** (16,3,10) :
  - polynôme irréductible de degré 6 ;
  - E* = 3,0081375964… ;
  - C = 2025/524288·E* ;
  - couplage primal sur 48 sommets et certificat dual concordants.
- **[A] Annexes analytiques sans Lean.**
  - Annexe M (borne ≤ 32) : convaincante.
  - Annexe N (T=3, degré ≤ 6) : correcte sur le fond, mais pas autonome.
- **[N] Contrôles numériques** (13 familles, encadrements certifiés de M) : aucune contradiction. Le critère d'atteinte entière concorde sur 43 cas, la formule des chemins et m_min sur 195 tests ; (9−√17)/32, (13√13−41)/18 et le théorème m+1 concordent aussi.
- **Session principale.** Les quatre exemples ont été recalculés à la main : blocs, succès 1/4, données GH (9,1,3,6) et (11,1,4,7), dimensionnement n=12, borne 1/625. Les coordonnées des figures 2 et 4 ont été contrôlées.
- **Intégrité.**
  - Les empreintes des 6 livrables sont cohérentes avec tous les certificats et la chronologie est cohérente.
  - La recompilation Tectonic hors ligne donne un texte identique ; on a bien 21 et 123 pages, sans `??`.
  - 415 tests passent.
  - Le registre, le catalogue et le supplément sont cohérents (262 affirmations).

Ces contrôles ne valent pas validation par les pairs. La nouveauté reste non établie (voir §3).

## 2. Corrections demandées avant diffusion

### Priorité 1 — fond et honnêteté des niveaux

1. **`3 < E* < 4` n'a pas de contrepartie Lean.** Le Thm « Reference class of degree six » est marqué [A, L]. Il faut marquer cet encadrement [X] (Annexe A) ou ajouter un lemme Lean.
2. **Antériorité manquante.** Il manque la littérature des corrélations temporelles à mémoire bornée :
   - Budroni–Fagundes–Kleinmann, NJP 21 (2019) 093018 ;
   - Kleinmann et al. 2011 ;
   - Vieira–Budroni, Quantum 2022 ;
   - Hoffmann 2018, Spee 2020, Mao 2022, Brierley 2015.

   Ces textes formulent déjà le cadre « machine à m états, horloge externe, aléa initial ». Il faut les citer, et restreindre la nouveauté candidate au contrat VT minimax à étiquette adversariale, à la réduction tensorielle et aux résultats entiers et asymptotiques. Aucun de ces textes n'anticipe les résultats centraux.
3. **Attributions à corriger.**
   - Prop. « Uniform bit » : elle découle du th. 4.1 de Kubjas–Rosen pour tout T ; citer aussi la thèse de Ganardi pour √2−1.
   - Ajouter Friedland–Gaubert–Han (LAA 2013) pour la norme ‖·‖_T.
   - Citer Zhang–Li–Guo dans prop:static, et renvoyer à FCL-053/054 au lieu de FCL-054 seul.
4. **Phrase BEH trop forte** (« its integer realization are covered »). BEH réalise des graphes simples, pas des matrices à multiplicités. De plus, la « symmetric block representation described in the supplement » n'existe pas dans le supplément.
5. **Annexe N non autonome** pour un théorème vedette [A] sans Lean. Il faut intégrer depuis `proofs/full_three_round_degree.md` :
   - les colonnes et coûts de transport ;
   - la source des signes (MC) ;
   - les catégories absentes (RC.2) ;
   - la substitution de couche 2 ;
   - l'étape p* ∈ q(θ*)+H.

   Il faut aussi citer les dépendances par identifiant FCL.
6. **Prop. PB (supplément l. 465–485) trop condensée.** Elle est compilée en Lean (G044), donc ce n'est pas une lacune de validation. Mais il faut écrire le domaine de x, le retour après dilatation et la symétrie des modes, ou renvoyer explicitement au jalon Lean.
7. **Portée de thm:32 et thm:t3-degree par rapport aux C_s de thm:global-classes.** Il faut une phrase de raccord : toute classe de période P est une classe CP admissible.
8. **Réserves de portée Lean à reporter dans l'article** :
   - graine privée : univers fixé et `MeasurableSingletonClass` ;
   - dichotomie laplacienne : hypothèse `c ≠ 0`, vraie ici.

### Priorité 2 — texte

9. **E* n'est pas défini** dans thm:instance : écrire E* = (2m/c²)C_s.
10. **P₀ = 2700** est appelé « the sufficient period » dans le supplément (l. 384), alors que P est la période construite par Lean. Il faut distinguer les deux.
11. **FCL-062** : `reports/claims.json` le dit toujours « PARTIELLE », alors que le catalogue le dit « superseded ».
12. **FCL-077** : « true constant 27/320 » est la limite d'une famille non minimisante, alors que C_s = 0 dans cette classe.
13. **« zero-weight histories »** (main l. 268) n'est traité que pour les tables.
14. **Formulations à corriger dans l'article.**
    - « not attained for every T ≥ 2 » → « for any T ≥ 2 » (prop:bit).
    - « one rational parameter of rank at most four » (main l. 971) est à reformuler.
    - Figure 1 note Y_t, le texte o_t : à harmoniser.
15. **Bibliographie.**
    - cao : « S. Wang » → « Z. Wang ».
    - Ajouter les versions publiées de lu, cao, kubjas, glasser, aaronson et zhang.
    - Six entrées ne sont pas citées par le supplément.
16. **Lisibilité du catalogue.** Formules en ASCII (`\textasciicircum{}` ×74, `\textasciitilde{}` pour ~), commentaire résiduel « Proposed insert » (l. 4235), nombreux conflits de notation (s, c, k, ℓ, λ, β, P).

### Priorité 3 — livrables et dépôt

17. **ZIP `review_material_v0_1.zip` non anonyme et non conforme.**
    - 92 fichiers contiennent `/home/njakasoa/…` (17 931 occurrences).
    - Il contient 2 520 sources tierces du cœur Lean (`.tools/`), ce que son README exclut. Cause : `make_review_bundle_v2.py`, l. 31, n'exclut pas `.tools`.
    - Il n'est mentionné dans aucun README.
18. **Formalisation non versionnée.** 460 des 488 modules `DegreeSix/*.lean`, `manuscripts/lab_review/` et les manuscrits 0.3 à 0.19 ne sont pas suivis par git. Seuls 28 modules sont suivis : le dernier commit (bc21ff3) est antérieur aux jalons récents. L'essentiel du travail Lean n'existe donc que dans l'arbre de travail, sans sauvegarde git.
19. **Risque de commit massif.** Environ 5 Gio ne sont ni suivis ni ignorés, dont 3,6 Gio de `.olean` sous `experiments/lean_global_20261012/*/compiled/`. Il faut ignorer `*.olean`, `*.ilean`, `compiled/`, `*.zip` et `render.lock` avant tout `git add`.
20. **Reproductibilité.**
    - `reproduce.py` échoue sous Python 3.14 : le manifeste du round17 enregistre la version de l'interpréteur.
    - Le parcours complet dépasse 10 minutes.
    - `lake build` (cible `DegreeSix`, qui n'importe que `Main`) ne vérifie que 8 modules ; il faut importer les 46 modules de tête ou utiliser `globs`.
    - Deux oleans orphelins sont à nettoyer.
21. **Hygiène documentaire.** `STATE.md` (3 811 lignes) et `README.md` (2 545 lignes) sont des journaux empilés plutôt qu'un état reprenable. Un résumé court en tête, avec les obligations ouvertes, aiderait.

## 3. Ce qui reste ouvert (inchangé par cette revue)

- La nouveauté et la priorité ne sont pas établies.
- La borne de degré six pour T ≥ 4 est ouverte.
- L'identification IG.1/IG.2 des témoins D/P est ouverte.
- Restent aussi ouverts : FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, mémoires privées mises à jour, mesure complète Ω×paths, autres interfaces.
- Une recherche bornée ne prouve aucune impossibilité générale, et les contrôles flottants de cette revue sont des indices, pas des preuves.

## 4. Remarques sur la revue

- Les sous-agents n'avaient pas le droit d'écrire leurs rapports `.md`. La session principale les a enregistrés à partir de leur texte rendu ; les scripts et sorties ont été écrits par les sous-agents eux-mêmes.
- Le relecteur du supplément, partie 2, a écrit puis supprimé deux sorties temporaires à la racine. Aucun fichier préexistant n'a été touché, ce que `git status` confirme.
- `integrity/zip_extract/` et `integrity/recompile/tex_cache/` (environ 245 Mo) sont des copies jetables, conservées par défaut.
