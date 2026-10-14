# Portée du raccord canonique exceptionnel (G038)

Le nouveau module `DegreeSix.GeneralTensorExceptionalCanonicalKernel` importe le contre-exemple exceptionnel officiellement compilé et les données de référence canonique. Il identifie exactement, pour `m = 4`, `T = 2`, `r = 2` et `high` indépendant du mode,

`canonicalReference = igCanonicalReference (T := 2) 2 high0`,

avec valeur `1/2` sur chacune des huit cellules de compte haut égal à `1` et valeur `0` ailleurs. La donnée `ig_canonical_reference_data` fournit sa faisabilité IG ; la preuve de la cardinalité huit est finie et exacte.

Les théorèmes `canonical_component_kernel_zero` et `canonical_uniform_contrast_energy` établissent respectivement `amplitudeGraphGeneral canonicalReference componentKernel = 0` et `amplitudeGraphGeneral canonicalReference uniformHighContrast = 4`. Ces deux directions sont distinctes. Le théorème terminal `canonical_exceptional_kernel_witness` joint ces identités à `amplitudeDotGeneral δ componentKernel = 0`, à la vraie graine naturelle `A16` (`q = 16`, marges et support GH, profil exact `δ`), et au couplage singulier **distinct** `B` qui est IG-faisable et satisfait `igProfileEnergyGeneral B δ (scalarRootSlope 4 2 2) = ⊤`. La pente réelle vaut `1/2` par le lemme compilé importé `scalar_root_slope`.

Le terminal ne suppose ni n'affirme que `A16` minimise la norme, ne construit aucune famille `A_q`, et n'établit aucun `limsup` ni résultat universel de récupération. Il ferme seulement l'identification du vrai noyau de la référence canonique pour ce témoin. Les calculs de cellules et de paires sont des preuves Lean, sans oracle numérique, `sorry`, `admit`, axiome ajouté ni `native_decide`.

Compilation finale prescrite : `flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_singular_regularization_20261013/compile.py DegreeSix.GeneralTensorExceptionalCanonicalKernel --tag canonical_kernel`, `lake env lean -j2`, timeout `540 s`. Résultat `rc = 0`, journal vide, source inchangée pendant compilation. Source SHA-256 `6c58160f455204349f775767d2094b68fe30de0bb2e0b68d8f0ada0e14d18732` ; olean SHA-256 `2a07ad109223aae6c877e794bc7eedf5956f53fd47bd7ffb17ef4db4e3037464`. Les dix essais, dont sept échecs intermédiaires de tactiques ou de nom de lemme, gardent chacun source, journal et JSON sous le préfixe `canonical_kernel_attempt_` dans ce lot. Aucun ancien module Lean, registre, `STATE.md` ou goal n'a été modifié par ce travail.
