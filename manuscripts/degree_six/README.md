# Premier manuscrit : constante de degré six

## Compagnon Lean 0.3 : réalisation du profil et raccords partiels

Le [compagnon local](../../formal/degree_six/README.md) prouve la réalisation CP canonique pour tout q≥97 dans la classe7mod45. Il ajoute les comparaisons par permutations/mélanges, la convexité et la dilation des populations, la régularisation positive et une borne quantitative du raccord scalaire. Les raccords de valeurs d’adhérence et de récupération conservent toutes leurs hypothèses analytiques. **PB global, CP général et l’identification finale q³(Mq−λq)→C restent à formaliser.** Le LaTeX et le PDF0.2 sont inchangés; aucune révision scientifique ou bibliographique du manuscrit n’est annoncée.

## Compagnon Lean : faisabilité et optimalité du couplage — 12 octobre 2026

Le [compagnon Lean 0.2](../../formal/degree_six/README.md) prouve maintenant la faisabilité du couplage étiqueté, la stationnarité et le minimum atteint **à profil D6 fixé**, contre tous les couplages admissibles, y compris non invariants et singuliers. Les hypothèses sont explicites; signes, marges et dual sont démontrés. La valeur minimale matricielle et C ont degré exactement six. Le [rejeu complet](../../experiments/lean_coupling_20261012/validation_001/verification.json) passe en 269,699 s : 17 modules et 130 déclarations auditées, sans avertissement, sorry ni axiome ajouté. PB entre profils, CP/IG et raccord asymptotique restent à formaliser. Le manuscrit LaTeX et son PDF restent ceux de la version 0.2, inchangés. Tout reste local.

## Compagnon Lean algébrique — 12 octobre 2026

Le [projet Lean local](../../formal/degree_six/README.md) compile maintenant le certificat algébrique : racine réelle unique dans l’intervalle rationnel imprimé, irréductibilité des deux polynômes sur ℚ, raccord à l’énergie bᵀP(θ)⁻¹b et degrés six de θ, E et C. Les 63 déclarations auditées n’utilisent que les trois fondements usuels de Lean/Mathlib; aucun `sorry` ni axiome ajouté. Le [rejeu complet](../../experiments/lean_degree_six_20261012/validation_001/verification.json) passe en 130,837 s. Les preuves d’optimalité et le raccord IG/CP/PB ne sont pas encore formalisés. Le source LaTeX et le PDF restent ceux de la version 0.2; cette formalisation est un compagnon distinct, entièrement local.


Version locale **0.2**, 12 octobre 2026. Le [source LaTeX](main.tex) contient le résultat D6, son certificat, le contrat opérationnel et ses conséquences arithmétiques. Il développe désormais les preuves de stabilité et de courbure et le passage au problème d’énergie, sans renvoi nécessaire aux notes locales pour ces arguments.

Les ajouts établissent, dans cet ordre:

1. L’unicité du paramètre relaxé, q(t_q−1)→45/128 et λ_q=q+5/8+O(q⁻¹).
2. Une courbure globale sur le produit des simplexes, y compris son bord, à partir du défaut AM–GM et du graphe des couches complètes.
3. Une construction entière explicite avec un majorant C₀q⁻³, avant toute hypothèse de structure des minimiseurs.
4. La stabilité de tous les tenseurs proches: offsets bornés, lissage fini, exclusion des couches extérieures, marges individuelles équilibrées et profils bornés, sans connexion supposée.
5. Le calcul hessien, la localisation des maximiseurs, la réalisation entière sur toute une classe, la régularisation des faces singulières et la minimisation globale.

La [relecture locale](proof_review.md) précise les obligations et les limites. Elle ne constitue pas une nouvelle contre-revue indépendante. Les notes et certificats historiques sont conservés comme provenance et contrôles complémentaires.

L’[audit d’antériorité](prior_art_audit.md), aussi en [JSON](prior_art_audit.json), conserve quinze textes primaires avec passages lus et huit dossiers partiels ou non vérifiés. Le degré six générique, la c-optimalité et l’irrationalité des plans optimaux ont des antécédents. **La priorité historique de la réalisation précise reste non établie.** Aucun nouvel audit externe n’est annoncé pour cette révision analytique.

Le [contrôle de stabilité](../../experiments/manuscript_stability_20261012/stability_verification.json) passe en arithmétique exacte: constantes, 96 marges du couplage de référence, graphe connecté et 45 directions tangentes; réalisation de l’arrondi sur les **2 700 résidus** d’une période et identité exacte de translation. Les sept contrôles D6/NP53 passent aussi. Ces calculs finis ne remplacent pas les preuves analytiques des inégalités et quantificateurs universels. Le [contrôle de transcription](../../experiments/manuscript_stability_20261012/verification.json) compare également les données algébriques au certificat gelé et vérifie la conservation des travaux préexistants.

Le [PDF local](main.pdf) est généré sous **WSL2**, avec Tectonic0.17.0: **20 pages**, références résolues et aucun caractère manquant. Les corrections du source sont purement typographiques. Les journaux, essais et empreintes figurent dans [le dossier de compilation](../../experiments/manuscript_pdf_wsl_20261012/). La compilation TeX réussie ne constitue pas une formalisation logique des preuves.

Prochain jalon proposé: relecture scientifique indépendante du manuscrit complet, approfondissement des lacunes Kunert–Martin/Kiefer et vérification des versions finales et corrigenda. Auteurs, affiliations et modalités de disponibilité des artefacts restent à renseigner avant toute soumission. Les 136 supports ouverts et les questions164/165 ne conditionnent pas D6. La révision réexpose FCL-218 à FCL-221 sans ajouter de nouveau théorème au registre.

Reproduction depuis la racine, commandes séquentielles:

```bash
python3 -B experiments/manuscript_stability_20261012/check_stability.py > experiments/manuscript_stability_20261012/stability_check.log 2>&1
python3 -B experiments/round52/reproduce.py --report experiments/manuscript_stability_20261012/round52_replay.json > experiments/manuscript_stability_20261012/round52_replay.log 2>&1
python3 -B experiments/round53/reproduce.py --report experiments/manuscript_stability_20261012/round53_replay.json > experiments/manuscript_stability_20261012/round53_replay.log 2>&1
python3 -B experiments/manuscript_stability_20261012/verify_manuscript.py > experiments/manuscript_stability_20261012/transcription.log 2>&1
```

Python standard et Fraction, calculs limités à540secondes chacun, aucun nouvel appel Claude. Les artefacts initiaux restent gelés dans `experiments/manuscript_degree_six_20261012/`; les sorties courantes sont séparées. Tout reste local, sans push, publication, contact, paiement ou licence nouvelle.

Pour recompiler sous WSL avec le compilateur portable et le cache de cette session:

```bash
XDG_CACHE_HOME=/tmp/finite-causal-tex-cache XDG_CONFIG_HOME=/tmp/finite-causal-tex-config TECTONIC_CACHE_DIR=/tmp/finite-causal-tex-cache/tectonic /tmp/finite-causal-tex-wsl/tectonic --only-cached --untrusted --keep-logs --outdir experiments/manuscript_pdf_wsl_20261012/attempt3 manuscripts/degree_six/main.tex
cp experiments/manuscript_pdf_wsl_20261012/attempt3/main.pdf manuscripts/degree_six/main.pdf
```

Le compilateur et les ressources sont temporaires dans `/tmp`; leur version, URL et empreintes sont conservées dans `toolchain.json`. Aucun paquet système ni aucune licence du dépôt n’a été modifié.
