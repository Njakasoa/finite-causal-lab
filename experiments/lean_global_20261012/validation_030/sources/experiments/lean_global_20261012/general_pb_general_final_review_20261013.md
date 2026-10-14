# Contre-revue finale locale de PB général / FCL-140 — 13 octobre 2026

**Verdict ciblé favorable sur les empreintes gelées ci-dessous.** La chaîne Lean
réalise PB.1 pour tous `m,T≥2`, `0<r<m` et toute classe CP éventuelle non vide
dont la période `P>0` rend entières les deux pentes inférieures et dont le
résidu vérifie `s<P`. Elle construit un même profil canonique à quatre
catégories sur les vrais `Fin m` labels, CP à une graine assez grande puis
éventuellement sur toute la classe, avec la somme quadratique exacte `N0`.
Pour les deux couches IG réelles et l'horizon physique `T`, un vrai couplage
atteint les infima centrés et libres; la valeur centrée canonique est un
`IsLeast` parmi **toutes** les valeurs des profils CP éventuels de la classe.
Le résultat concerne une classe asymptotique; il ne classe pas les optima aux
petits `q`.

J'ai lu `AGENTS.md`, les états et la question de recherche actuels, la preuve
analytique `proofs/population_balancing_global.md`, les deux contre-revues
énergétique et CP du 13 octobre, puis les signatures et les passages décisifs
des sources Lean. La revue est locale et en lecture seule, hormis ce rapport.
Je n'ai ni modifié les preuves, ni exécuté de réseau, ni effectué un nouveau
rejeu Lean indépendant. Les deux certificats récents indiqués ci-dessous ont
été inspectés : source SHA concordante, code de retour zéro et journal de zéro
octet. Le rejeu global depuis le jalon 026 et l'audit transitif des axiomes
sont des contrôles distincts, encore à enregistrer par le responsable du
jalon; ce rapport ne les présume pas.

## Sources et compilation constatées

Tous les chemins Lean de cette table sont relatifs à
`formal/degree_six/DegreeSix/`.

| Source | SHA-256 relu | Preuve de compilation disponible |
| --- | --- | --- |
| `GeneralPBGeneral.lean` | `fd9c6dcf16824bc89e61a581bf1bccce0a7a0415479aec5df15517b47d756599` | `general_return_attempt_1791879493725527826_DegreeSix_GeneralPBGeneral.json`, code 0, journal vide |
| `GeneralPBFeasible.lean` | `5205750c0820b346221cd4d4389ddda688a9e2c91447c76a36f3d611f063f462` | `canonical_feasible_attempt_016.json`, code 0, journal vide |
| `GeneralPBReturnCentered.lean` | `15ded21deebfbe598d544da4d0e33b367cece797691c58e9a7576e91a02904a8` | certificat auteur antérieur, relu dans la contre-revue énergétique |
| `GeneralPBReturnAssembly.lean` | `d83857101c2420f478484b812563e8604e95ed94348c94987e780a5127b71a9a` | certificat auteur antérieur, relu dans la contre-revue énergétique |
| `GeneralPBReturnBlocks.lean` | `76d7457e40aeb9a8f4843c99f1f7d00fa17050f1119c80ee17ee153d042c5ffc` | gel antérieur, relu dans la contre-revue énergétique |
| `GeneralPBProfileEncoding.lean` | `bf0715813def0f70681ca25fa5e56aa2b1cfd04a83f1d3d264988e911ae97d5e` | certificat auteur antérieur |
| `GeneralPBModeSymmetry.lean` | `7298cac89d2a8b575e108dac22fb90409849c8c7c02d32c66b22fbf3b50e5a69` | certificat auteur antérieur |
| `GeneralPBCanonicalEnergy.lean` | `a711e8cb1cd335e64dc087f4cedc9a1464afe1b3f756dc88d6ea23fca37c38a3` | certificat auteur antérieur |
| `GeneralPBCanonicalPeriodicity.lean` | `ded921c41cceafd28c264c5d6bb3ef6310e1ecd91f2749f1e55e78054fa081d3` | certificat auteur antérieur |
| `GeneralPBMinimum.lean` | `8f9ff45c95f0f8b53f8b23c211b2eff6a5f116e0ebb96aeb9953ede38c9d59e5` | certificat auteur antérieur |
| `GeneralPBCanonicalCP.lean` | `076921b54bac4fd54ec504846d701bb9732a14eae0b667e38d8758c40cd136fe` | certificat auteur antérieur |

Les sources CP `GeneralCPBinary`, `GeneralCPLayers`, `GeneralCPProfiles`,
`GeneralCPAffineBounds`, `GeneralIGAffineDegrees`,
`GeneralIGIntegralDegrees` et `GeneralIGFractionalPeriodicity` sont restées
sur les sept empreintes du rapport
`general_pb_return_cp_review_20261013.md`. Le contrôle lexical local des
deux nouveaux modules n'a trouvé aucun `sorry`, `admit`, `axiom`, `unsafe` ou
`native_decide`. Ce contrôle lexical n'est pas un audit des axiomes transitifs.

## Chaîne logique auditée

1. **Vraie graine, vraie liste finie.** `PBEncoding.exists_ig_profile_encoding`
   extrait de n'importe quel témoin `IGProfileFeasible` les deux tenseurs
   naturels, les degrés individuels `D`, leurs bornes `D≤q+side.val`, les
   comptes et les moments. Les catégories sont exactement
   `Σ side : Fin 2, Fin (q+side.val+1)`, sur les labels originaux. La version
   `PBReturn.ig_profile_return_sum` compare alors la véritable énergie
   étiquetée de ce même profil source à celle du quotient équilibré. Elle ne
   suppose ni énergie finie, ni profil source déjà canonique, ni chaîne de
   mouvements choisie d'avance. Ce retour existe même pour une graine à
   petit `q`; l'identification canonique ci-après utilise le seuil explicite.

2. **Retour énergétique exact.** `original_to_quotient` forme les populations
   rationnelles du vrai encodage, équilibre les moments hauts entiers par
   mélanges, efface les dénominateurs, réalise un clone entier, équilibre les
   degrés dans les blocs bas/hauts, puis quotient par le facteur `s>0`.
   La même partition et la même chaîne de mouvements fournissent les bornes,
   les sommes et la comparaison. L'égalité
   `s * F(quotient) = F(clone)` et l'annulation dans `EReal` évitent toute
   soustraction de valeurs infinies. L'invariance de support sous permutation
   est une hypothèse du lemme générique; elle est prouvée pour `igAllowed`
   dans `PBFeasible.ig_allowed_mode_permutation`.

3. **Même témoin canonique.** À `q0≥2*m*T`, `ig_profile_to_canonical`
   applique le retour au vrai profil, identifie le quotient par permutation
   de modes et bijections de labels à un `gcan : Fin T → Fin m → Fin 4`, et
   transporte à la fois les charges et la vraie inégalité d'énergie.
   `GeneralPBCanonicalCP.ig_balanced_quotient_cp_seed` tire la réalisation
   entière du **même** quotient : les bornes des degrés proviennent du retour,
   les intégralités et les deux centrages des comptes `K,J` et du critère CP.
   Aucune faisabilité canonique n'est reçue comme hypothèse. Le support des
   deux couches est celui de `igAllowed`, à poids haut `k` et `k+1`.

4. **Même profil sur la classe.** `P>0`, `s<P` et l'intégralité de
   `P*lowSlope0`, `P*highSlope0` sont explicites dans
   `canonical_isLeast_eventual_centered_class`. La graine `q0%P=s` et
   `ig_profile_eventually_of_feasible_seed` donnent un `Q` tel que le
   **même** `canonicalSide gcan` et la **même** charge canonique sont CP à
   tout `q'≥Q` de la classe. `canonical_profile_persistent_parameters`
   prouve en plus, pour tout `q'≥2*m*T` du même résidu, l'égalité des deux
   fractions des degrés et des marques entières `K,J`, donc les quatre
   comptes canoniques du même `gcan`. Le seuil et la non-vacuité de la classe
   sont assurés par `exists_large_residue`; aucune périodicité minimale
   n'est revendiquée.

5. **Tous les concurrents et vrai centrage.** `eventualClassValues` et
   `eventualCenteredClassValues` quantifient un tableau de côtés et une charge
   arbitraires avec `r` hauts par mode et CP éventuelle; il n'y a pas de
   grille bornée ni de liste de profils fixée. Pour chaque concurrent, la
   preuve choisit son propre indice suffisamment grand, applique le retour,
   puis `canonical_energy_residue` identifie exactement les valeurs
   canoniques de cet indice et de `q0`, y compris `+∞`. Le centrage de la
   charge source est déduit de sa vraie faisabilité CP à un grand indice.
   Le centrage canonique est déduit des comptes. Les modes et labels sont
   non vides, les pentes de couches somment à 1, et l'horizon est au moins
   `T`; `centered_partial_energy_eq_labeled` transporte donc l'`IsLeast`
   aux véritables infima sur potentiels séparément centrés. Ce n'est pas
   une égalité de valeurs posée comme axiome de l'assemblage.

6. **Raccord physique et atteinte.** `PBFeasible.ig_labeled_feasible`
   construit, pour tout tableau de côtés admis, un vrai couplage réel
   `LabeledFeasible` sur les deux supports IG. Il multiplie les quatre
   pentes rationnelles par la période positive
   `T*(m−r)*T*r`, réalise les marges entières des deux couches par CP,
   puis divise les poids par cette période; les couches de masse nulle
   restent admises. `ig_physical_canonical_minimum` instancie le support
   `igAllowed` et l'horizon `T`. Le théorème d'atteinte
   `exists_centered_minimizing_coupling` produit un `B` effectivement
   faisable qui atteint simultanément l'infimum centré et, après l'égalité
   de centrage, l'infimum libre. Le résultat donne en outre CP à `q0`, CP
   éventuelle et `IsLeast` de la classe pour le même `gcan`. Le corollaire
   `ig_physical_minimum_of_nonempty_class` extrait la graine depuis une
   classe éventuelle non vide; il n'exige pas de graine ni de couplage en
   hypothèse.

7. **Norme annoncée.** `canonical_quadratic_sum_ig` et les conclusions
   `ig_physical_canonical_minimum` calculent la vraie somme sur tous les
   `T*m` labels :

       ΣₜΣᵢ δcan(t,i)² = T[(m−r) fL(1−fL) + r fH(1−fH)] = N0.

   Les identités de `K` et `J`, leurs bornes et les quatre comptes sont
   dérivés des vraies masses et du moment haut; le résultat ne présuppose
   pas les comptes canoniques du profil source. Les fractions nulles et les
   côtés/couches absents restent inclus dans les lemmes employés.

## Portée du verdict

Le `IsLeast` est un minimum dans `EReal`. L'existence d'un couplage
minimisant est prouvée, mais sa valeur n'est pas affirmée finie pour tout
paramètre. L'énoncé n'établit ni unicité du profil ou du couplage, ni
rationalité globale, ni classement des optima à `q` fini. La dilation
`sm` est un instrument de comparaison mathématique et le retour exact
revient à `m` labels; aucun simulateur causal à mémoire `sm` n'est
introduit. Le contrat causal opérationnel et spectral IG pour tous
`m,T,r` hors D6, NP53 intégral et le rattrapage des autres affirmations
historiques restent des obligations séparées. La nouveauté et la priorité
historiques ne sont pas établies : aucun audit précis des sources primaires
externes proches n'a été fait dans cette revue.

**Conclusion de revue :** aucune lacune mathématique ou hypothèse finale
circulaire repérée dans les signatures et les mécanismes relus sous ces
empreintes. Cette conclusion porte sur la correspondance Lean de PB.1/FCL-140
et les compilations ciblées constatées; elle ne remplace ni le rejeu global
frais ni son audit d'axiomes.
