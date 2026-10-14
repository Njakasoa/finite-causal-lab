# Contrôle indépendant du certificat manuscrit 0.15

Le certificat est présent et son intégrité est confirmée : `experiments/manuscript_general_singular_regularization_sync_20261013/verification.json`, SHA-256 `9c980a255e8a9c90f43db214e093cf28a50dcbfaded76f6abe076e0aefa039d5`. Il déclare `PASS_WSL_MANUSCRIPT_V0_15_GENERAL_SINGULAR_REGULARIZATION_SYNC`, version `0.15-local`, 34 pages, et référence le certificat Lean G038 SHA-256 `9fcb601bd4b8bc1e5aed52b297c2e6ca810fa922935d76eee9ba5d0480a20c6a`.

J’ai vérifié par lecture seule les empreintes déclarées : les 27 nouveaux artefacts correspondent aux fichiers présents, notamment la source installée et le PDF installé ; ils correspondent également à la source et au PDF de `attempt001`. La source a le SHA-256 `29b2b9d48cebef88c9d1781f36fbc3762666bc5c026c51298cc2a7eedf929b9b`, le PDF `7a6dc67d26512384ecf625f24ac657f5ac4fc510efac13a077bb3b15a1cc4556`. Toutes les empreintes présentes dans les instantanés précédents de manuscrits et de certificats ont aussi été comparées aux fichiers. Les métadonnées de compilation concordent : rc0, source inchangée, Tectonic épinglé, cache seulement, absence de publication externe.

Les 139 identifiants Lean sont uniques et inclus dans l’audit des déclarations du certificat G038. Les 124 identifiants du certificat 0.14 sont préservés exactement dans le même ordre après retrait des 15 ajouts G038. Ces ajouts sont :

- `DegreeSix.GeneralTensor.amplitude_graph_mix`
- `DegreeSix.GeneralTensor.ig_energy_mix_bound`
- `DegreeSix.GeneralTensor.gh_ig_limit_feasible_mix`
- `DegreeSix.GeneralTensor.ig_energy_mix_tendsto`
- `DegreeSix.GeneralTensor.gh_ig_feasible_regularization`
- `DegreeSix.GeneralTensor.gh_ig_limit_feasible_permute_iff`
- `DegreeSix.GeneralTensor.ig_profile_energy_permute`
- `DegreeSix.GeneralTensor.exists_canonical_orientation`
- `DegreeSix.GeneralTensor.ig_oriented_canonical_increment_exists`
- `DegreeSix.GeneralTensor.ig_uniform_oriented_rational_recovery`
- `DegreeSix.GeneralTensor.ExceptionalKernel.exceptional_finiteness_counterexample`
- `DegreeSix.GeneralTensor.ExceptionalKernel.canonical_reference_cell`
- `DegreeSix.GeneralTensor.ExceptionalKernel.canonical_component_kernel_zero`
- `DegreeSix.GeneralTensor.ExceptionalKernel.canonical_uniform_contrast_energy`
- `DegreeSix.GeneralTensor.ExceptionalKernel.canonical_exceptional_kernel_witness`

Le certificat confirme les 14 énoncés, 13 preuves et 15 références antérieurs, sans texte hors page, référence indéfinie, caractère manquant ni nouvel avertissement de débordement. Il conserve `goal_complete=false` et `novelty_established=false`. Le contrôle ci-dessus compare les certificats et empreintes sans relancer `verify.py` ni le contrôle G038 `--check` ; le registre a changé depuis ce contrôle global.

