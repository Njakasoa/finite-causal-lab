# Certificat algébrique D6 dans Lean

Version locale 0.1, 12 octobre 2026. Lean **4.34.1**, Mathlib au commit
`d13f23b723b8a846827a245b89c10fc7d3f11612` (version 4.34.1).
Le projet est conservé dans ce dépôt, sous WSL2.

## Énoncé et hypothèses exactes

Le théorème [physical_pencil_certificate](DegreeSix/Main.lean) établit l’existence
d’un réel θ dans l’intervalle ouvert

\[
2651617505/10^{11}<\theta<2651617507/10^{11},
\]

tel que le polynôme `thetaPoly` du manuscrit s’annule en θ, que `pencil θ`
est inversible et que chacun des trois nombres suivants a un polynôme minimal
sur ℚ de degré exactement six :

\[
\theta,\qquad E=b^\top P(\theta)^{-1}b,\qquad C=\frac{2025}{524288}E.
\]

L’existence réelle est démontrée. L’unicité dans cet intervalle ouvert est
établie séparément par `physical_root_exists_unique`.

L’énoncé général `algebraic_degree_six` quantifie sur **tout corps K muni d’une
structure d’algèbre sur ℚ**, et sur tout θ de K. Sa seule hypothèse supplémentaire
est `thetaPoly.aeval θ = 0`. Il conclut les degrés minimaux de θ, de `energy θ`
et de `constant θ`. La non-annulation du dénominateur est **démontrée**, et
n’est pas une hypothèse cachée. Les axiomes d’un corps incluent sa non-trivialité.
Toutes les sources désactivent `autoImplicit` pour éviter un paramètre créé
accidentellement par un identifiant inconnu.

`energy θ` est `numPoly(θ)/denPoly(θ)`. Ces deux polynômes sont les numérateur
N et déterminant D du certificat historique, chacun multiplié par **4100625**.
La matrice `pencil` est exactement le faisceau 4×4 du manuscrit, dans l’ordre
(x,z,u,w), et `chargeVector = (10/3,26/15,10/9,26/15)`.
`pencil_energy_eq` prouve le raccord avec l’inverse matriciel pour tout réel t
avec `denPoly(t) ≠ 0`; `denominator_ne_zero` fournit cette condition aux racines.

## Chaîne vérifiée

| Source | Contenu vérifié par Lean |
|---|---|
| [Criteria.lean](DegreeSix/Criteria.lean) | Critère de degré six sur F₅₃ et transfert non monique, avec primitivité et conservation du degré explicites. |
| [FiniteCertificates.lean](DegreeSix/FiniteCertificates.lean) | Puissances modulaires et identités de Bézout pour les polynômes de θ **et de E**, puis irréductibilité sur F₅₃. |
| [Witnesses.lean](DegreeSix/Witnesses.lean) | Polynômes entiers/rationnels et identité d’élimination de degré 24. |
| [Algebra.lean](DegreeSix/Algebra.lean) | Gauss, irréductibilité sur ℚ, dénominateur non nul, polynômes minimaux de θ et E, degré de C par changement de variable rationnel inversible. |
| [RealRoot.lean](DegreeSix/RealRoot.lean) | Signes exacts aux deux bornes, dérivée négative sur [0,1], existence et unicité de la racine dans l’intervalle. |
| [Pencil.lean](DegreeSix/Pencil.lean) | Déterminant 4×4, équation des numérateurs, solution et énergie matricielle. |
| [Main.lean](DegreeSix/Main.lean) | Assemblage des énoncés généraux et du témoin réel matriciel. |
| [Audit.lean](DegreeSix/Audit.lean) | Signatures avec quantificateurs et dépendances transitives des 63 théorèmes/instances. |

Le critère fini exclut tous les facteurs irréductibles possibles de degrés 1,
2 et 3 par leur divisibilité dans `X^(53^d)−X`. Un polynôme réductible de degré
six aurait un tel facteur. Les certificats de Bézout donnent donc une preuve
d’irréductibilité, et non une recherche bornée de facteurs. C’est une variante
du test de Rabin historique, dont le contrôle de la puissance 53⁶ n’est pas
nécessaire avec ces trois exclusions.

Le degré de E est établi directement par l’irréductibilité de son polynôme,
et par l’identité d’élimination à la racine de θ. Il n’est pas déduit du seul
degré de θ. L’indépendance des six puissances de E utilisée par les certificats
Python historiques n’est pas supposée ni importée comme axiome.

Les témoins produits par [generate_certificates.py](generate_certificates.py)
sont **non fiables par construction** : Python ne fait qu’écrire des candidats.
Les identités sont ensuite démontrées par `ring` et vérifiées par le noyau Lean.
L’isolation réelle utilise continuité et monotonie; aucun résultat de Sturm
externe n’est pris comme hypothèse.

## Frontière de cette formalisation

La positivité des masses, les marges du couplage étiqueté, sa stationnarité et
son optimalité globale **ne sont pas encore formalisées**. Les preuves IG/CP/PB,
la stabilité, la courbure et l’identification de C à la limite
`q³(Mq−λq)` restent des preuves analytiques du manuscrit accompagnées de
vérifications Python exactes. Le présent module n’en fait aucune hypothèse
et n’en tire aucune conclusion formelle.

Le contrat causal — m=16, T=3, r=10, q≡7 mod45, toutes les préparations et
politiques adaptatives, action avant observation, label accessible seulement
à l’initialisation et toutes les mémoires comptées — relève de ce raccord
ultérieur. Il n’est pas encodé dans ce module purement algébrique.

La formalisation ne démontre aucune priorité historique. L’
[audit d’antériorité](../../manuscripts/degree_six/prior_art_audit.md) conserve
ses lacunes. Le manuscrit et son PDF sont inchangés par cette étape.

## Reproduction locale

Les outils et dépendances sont dans `.tools/` et `.lake/`, exclus de Git.
Leurs versions et les neuf commits de dépendances sont figés par
[lean-toolchain](lean-toolchain) et [lake-manifest.json](lake-manifest.json).
Avec l’installation locale présente :

```bash
cd /home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/formal/degree_six
python3 -B verify.py
```

Ce rejeu ne demande aucun accès réseau. Il vérifie la transcription depuis
les artefacts historiques, régénère les témoins en mode comparaison, puis
**recompile les neuf modules séquentiellement**, y compris l’audit. Chaque
compilation a un plafond de **540 secondes**, un seul processus Lean actif
et deux fils d’exécution. Le rapport et les sources sont sauvegardés dans
un nouveau dossier `experiments/lean_degree_six_20261012/validation_NNN/`.

Pour reconstruire l’installation après suppression des caches, utiliser
l’[archive officielle Lean 4.34.1](https://github.com/leanprover/lean4/releases/tag/v4.34.1)
`lean-4.34.1-linux.tar.zst`, de SHA256
`47bf4bbd78f70c2e9670598ab7124d92b6efb7330ff33e5fbb4030f6fd72e4e4`, extraite
dans `.tools/`. Ajouter `.tools/lean-4.34.1-linux/bin` au PATH. Récupérer
[Mathlib au commit figé](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612)
dans `.lake/packages/mathlib`, puis exécuter `lake update` pour récupérer les
dépendances et leur cache officiel. Cette installation nécessite le réseau;
les vérifications suivantes sont locales. Le projet n’attribue aucune nouvelle
licence aux travaux du laboratoire.

## Confiance et provenance

Aucun `sorry`, `admit`, axiome ajouté, `native_decide` ou oracle Python n’est
présent dans les sources finales. L’audit autorise uniquement les fondements
usuels de Lean/Mathlib : `propext`, `Classical.choice`, `Quot.sound`. Les objets
compilés de Mathlib proviennent de son cache officiel pour la version figée;
la bibliothèque entière n’est pas reconstruite ici depuis ses sources.

Les essais de développement, échecs, interruption de performance à 486 secondes,
corrections du lanceur et empreintes sont conservés dans
[le journal de session](../../experiments/lean_degree_six_20261012/session.md).
La validation finale doit être lue dans son dossier `validation_NNN`, distinct
des essais intermédiaires et de leurs rectifications de provenance.

Prochaine étape proposée : formaliser la faisabilité et l’optimalité du couplage
avec le même θ, puis le raccord à la limite asymptotique. Rien n’est publié.
