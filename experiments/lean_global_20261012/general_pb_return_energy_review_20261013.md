**Contre-revue énergétique PB — 13 octobre 2026. Rapport provisoire.**
`GeneralPBReturnBlocks`, `GeneralPBReturnAssembly`,
`GeneralPBReturnCentered` et l'encodage des profils ont été relus sur
leurs empreintes compilées ci-dessous. La chaîne générique complète
depuis la source jusqu'au quotient est favorable. Les raccords génériques
de symétrie, d'énergie canonique et d'infimum centré sont également relus ;
la spécialisation IG/CP finale et la périodicité canonique attendent
encore leurs sources et empreintes finales.
Aucune clôture de PB général n'est prononcée à ce stade.

Cette revue est effectuée en lecture seule, sans compilation nouvelle,
sans réseau et sans modification des sources. Le rapport CP final
`general_pb_return_cp_review_20261013.md` reste inchangé. Seul le présent
rapport distinct est créé ou actualisé par le relecteur. Les compilations
mentionnées sont les compilations archivées des auteurs, et non un rejeu
effectué par le relecteur.

| Source | Empreinte observée | État de revue |
| --- | --- | --- |
| `GeneralPBReturnBlocks.lean` | `76d7457e40aeb9a8f4843c99f1f7d00fa17050f1119c80ee17ee153d042c5ffc` | Gel provisoire confirmé par l'auteur ; relecture favorable |
| `GeneralPBReturnAssembly.lean` | `d83857101c2420f478484b812563e8604e95ed94348c94987e780a5127b71a9a` | Certificat existant `general_return_attempt_1791877183551383092`, code0, journal vide ; relecture favorable |
| `GeneralPBReturnCentered.lean` | `a7ef8b5701de8906ee2969573cac958250128d80d826370916e4fe7040a9f3ae` | Certificat existant `general_return_attempt_1791877286259121885`, code0, journal vide ; relecture favorable |
| `GeneralPBProfileEncoding.lean` | `bf0715813def0f70681ca25fa5e56aa2b1cfd04a83f1d3d264988e911ae97d5e` | Certificat existant `attempt_512`, code0, journal vide ; relecture favorable |
| `GeneralPBModeSymmetry.lean` | `7298cac89d2a8b575e108dac22fb90409849c8c7c02d32c66b22fbf3b50e5a69` | Certificat existant `attempt_514`, code0, journal vide ; relecture favorable |
| `GeneralPBCanonicalEnergy.lean` | `a711e8cb1cd335e64dc087f4cedc9a1464afe1b3f756dc88d6ea23fca37c38a3` | Certificat existant `attempt_517`, code0, journal vide ; relecture favorable |
| Spécialisation IG/CP et périodicité canonique | Pas encore gelées | En attente |

**Le profil et les témoins réellement utilisés.**

Dans `integral_population_return`, une seule partition
`g : Mode → Fin(s*m) → Category` est produite à partir des comptes entiers
`k`. Le même `g` définit la partition par côté `gs=side∘g`, les degrés
initiaux `D=degree∘g`, puis un seul profil équilibré `E` avec sa chaîne
`Blocks.Moves`. Cette chaîne sert simultanément à l'inégalité de la vraie
énergie, à la conservation des sommes de degrés dans chaque bloc
mode/côté et à l'identification du quotient. Le théorème ne juxtapose
pas deux existences indépendantes d'un profil « bon pour l'énergie » et
d'un profil « bon pour les comptes ».

Le raffinement des catégories est effectivement oublié avant BR : le
lemme `labeled_partial_energy_refine` établit l'égalité des deux problèmes
étiquetés, puis `exists_balanced_profile_energy` est appliqué à `gs`,
avec `blockKey gs=(mode,side)`. Il ne reste donc pas limité aux anciennes
fibres de charge ou de degré, ce qui empêcherait l'équilibrage recherché.
L'offset est commun à chaque côté ; la charge initiale est raccordée par
l'hypothèse explicite `charge c=degree c−offset(side c)`. Les étapes BR
conservent cet offset et transfèrent des degrés entiers.

Les comptes de blocs et leurs sommes sont calculés à partir de la même
partition `g`, par `category_side_count`/`category_side_degree` et les
comptes `hg`. Les sommes après BR sont obtenues de la même chaîne
`hmoves`, via `block_degree_sum_moves`. Le quotient reçoit ces sommes
entières `Q`, plutôt qu'une hypothèse disant déjà que le clone serait
une répétition d'un profil original.

`balanced_integral_data` construit sur le même témoin `K,p,s,k` les
sommes hautes naturelles équilibrées, la population rationnelle
intermédiaire, le facteur entier positif et la population entière
réalisée. Les sommes de population, les comptes de côtés et les sommes
totales de degrés sont des moments communs effectivement conservés.
La borne `K t≤a` est démontrée par la nonnégativité de la somme basse de
`p`; elle n'est pas posée pour pouvoir écrire `a−K t`. Les moments
bas et hauts du clone sont donc exactement `s*(a−K t)` et `s*K t`.
L'homogénéité `EReal` et la première phase de mélange fournissent
ensuite `F(k)≤s*F(source)` ; aucune comparaison d'énergie finale n'est
parmi les hypothèses.

**Retour exact, réplication et valeurs infinies.**

`balanced_blocks_equiv` construit, pour chaque mode, les bijections de
chacun de ses vrais blocs avec `Fin(r c) × Fin s`. Le résultat existant
`GeneralBlockQuotient.balanced_clone_equiv` s'applique aux cardinalités
`s*r c`, sommes `s*Q t c` et degrés équilibrés. Les bijections sont
assemblées en `f_t : A ≃ Fin m × Fin s`. Elles préservent à la fois le
côté et chaque degré. Les blocs vides et catégories absentes n'exigent
aucun représentant ; leur somme entière est nécessairement nulle.

`balanced_blocks_return` réutilise ces mêmes `f_t` pour identifier les
charges du clone à celles du quotient répété. Il combine l'invariance
de la vraie énergie sous bijections de labels indépendantes par mode et
la réplication, donnant une égalité dans `EReal` :

    s * F(quotient) = F(clone équilibré).

Le résultat générique de réindexation encode explicitement les charges
étiquetées dépendant du mode par les catégories `(mode,label)`. Il ne
suppose pas que le profil source soit invariant par permutation. Les
égalités population/étiquetée utilisées comprennent les fibres absentes,
ensembles faisables vides et énergies infinies. Elles gardent les
hypothèses nécessaires : somme des pentes égale1 pour chaque côté et
horizon≥1.

Le retour exact et le transport de bornes supposent explicitement `s>0`.
Dans le transport de bornes, cette hypothèse fournit une vraie copie
`0 : Fin s` à laquelle appliquer la bijection inverse. Le lemme générique
de réplication admet aussi `s=0`, mais aucune annulation n'est faite dans
ce cas.

`cancel_positive_replication` multiplie une inégalité
`s*x≤s*y` par le réel fini positif `1/s`, établit exactement son produit
avec `s` égal1, puis utilise l'associativité. Il ne passe pas à
`EReal.toReal` et ne suppose ni `x`, ni `y` finis. Le cas `+∞` est donc
conservé, sans soustraction `∞−∞`. Les énergies concernées sont de vrais
infima de vrais suprema ; aucun certificat supérieur fini n'est supposé
pour justifier leur comparaison.

**Les bornes viennent de la source encodée.**

`quotient_profile_bounds` transporte toute borne entière dépendant du
côté depuis le même profil équilibré `E` et la même identification
clone/quotient. Le résultat ne suppose aucune propriété CP ou
canonicalité du quotient. Dans `original_to_quotient`, les bornes de
`E` proviennent des bornes de ses catégories initiales par la même
chaîne `hEmoves` et `Blocks.moves_bounds`. La version finale de
l'encodage reçoit toute graine CP et construit la liste exacte
`Σs:Fin2, Fin(q+s.val+1)` ; `category_degree_bound` démontre la borne
universelle sur cette liste. L'hypothèse de bornes universelles dans le
théorème générique est donc instanciable, même pour les catégories
absentes. Le point d'interface signalé sur l'ancienne surliste
`Fin2×Fin(q+2)` a été corrigé par cette définition exacte, sans exclure
un profil source.

`original_to_quotient` dérive les populations rationnelles initiales des
comptes du vrai `g` source, appelle `balanced_integral_data`, puis
`integral_population_return` avec ce même `K,p,s,k`. Les bornes de son
même `E` sont transportées au quotient. Pour un côté vide, la somme
`s*Q=0` et `s>0` donnent `Q=0`, ce qui autorise le calcul de la somme
des degrés du quotient sur ce côté. Ni les comptes ni les moments
retournés ne sont supposés comme propriété d'un profil déjà canonique.
Enfin la preuve enchaîne réellement

    s*F(quotient) = F(E) ≤ F(k) ≤ s*F(source),

puis annule `s`. Le tableau source est raccordé à son vrai problème
étiqueté par l'égalité population/étiquetée et le raffinement par côté.

**La liste finie provient de toute graine CP.**

`GeneralPBProfileEncoding.exists_ig_profile_encoding` reçoit uniquement
un profil quelconque et son vrai témoin `IGProfileFeasible`. Il extrait
les tenseurs naturels `A0,A1`, prend `a=tensorMass A0` et
`D=tensorMargin A0`, puis déduit de leurs marges complémentaires la borne
individuelle `D≤q+side.val`. Cette borne implique `D<q+side.val+1` et produit la
liste finie de catégories, la partition `g` sur les mêmes labels
`Fin m`, l'égalité des degrés, l'égalité des charges, la masse de chaque
mode et le moment haut global `k*a`.

La taille de la liste dépend de l'indice de la graine réelle ; elle ne
vient ni d'une recherche bornée, ni d'une restriction a priori des
profils concurrents. Aucun seuil `q≥2*m*T`, énergie finie, support
connexe, symétrie ou nombre de valeurs de charge n'est supposé dans
cette extraction. Le terme `igOffset` utilise les vrais degrés relaxés
à cet indice, et l'égalité de la charge utilise la vraie marge entière
du tenseur source. Chaque catégorie, occupée ou absente, satisfait la
borne physique de son côté par sa définition ; aucune borne sur une
catégorie invalide n'est demandée au témoin CP.

**Symétrie de modes et énergie du profil canonique.**

`GeneralPBModeSymmetry.partial_energy_mode_permutation` démontre
l'égalité des vrais infima par deux transports inverses de certificats.
L'invariance du support est une hypothèse explicite, quantifiée sur
toutes les permutations de modes. L'orientation de `permPopulation`
(`n(π t)`) est cohérente avec celles de `cellPermutation`, des poids et
de l'inverse `π.symm`. Le passage étiqueté conserve les charges avec
leurs catégories ; il ne suppose pas une symétrie du profil concurrent.
Les critères de certificat caractérisent aussi les infima infinis,
donc aucun minimum atteint ou borne supérieure finie n'est ajouté.

`GeneralPBCanonicalEnergy.profile_identification_energy` combine cette
symétrie avec les bijections indépendantes de labels pour le témoin
effectif `gcan(π t)(e_t i)=g(t,i)`. Les contraintes de faisabilité et les
charges sont toutes deux transportées. Son corollaire concret
`quotient_identification_energy` raccorde les charges du quotient à la
charge canonique par les égalités de catégories et de degrés déjà
construites dans `GeneralPBCanonicalProfile`; il ne déclare pas l'égalité
d'énergie comme une définition du quotient.

**Vrai raccord au supremum centré.**

Le même module définit `centeredPartialEnergy` comme l'infimum sur le
même sous-type de vrais couplages faisables que `labeledPartialEnergy`,
avec le supremum restreint aux potentiels centrés. Le lemme
`centered_partial_energy_eq_labeled` suppose explicitement modes et
labels non vides, charges centrées par mode, sommes de pentes unitaires
et horizon≥cardMode. Chaque couplage fournit alors sa normalisation
réelle ; l'égalité de ses deux suprema est démontrée par le résultat
gelé de centrage. `iInf_congr` transporte ensuite cette égalité à
l'infimum, y compris si le sous-type faisable est vide ou si l'énergie
vaut `+∞`. Aucune égalité centré/libre n'est supposée à la place de sa
preuve. La spécialisation finale doit encore instancier effectivement
ces hypothèses pour les profils source et canonique.

**Contrôles encore ouverts avant verdict final.** La chaîne générique
source→quotient est relue. L'invariance du support sous permutations de
modes est explicitement supposée dans ce résultat générique ; elle
doit être démontrée pour les deux couches IG dans la spécialisation.
L'identification canonique et le transport générique de l'énergie après
tri des modes sont relus ; leur instanciation IG complète, avec la
périodicité du même profil, reste à relire sur ses sources finales.

Pour le raccord aux potentiels centrés, les résultats gelés de
`GeneralLabeledCentering` exigent modes et labels non vides, charges
centrées séparément par mode, marges totales unitaires et
horizon≥cardMode. Le résultat final sur `Fin T`/`Fin m` doit démontrer
ces conditions ; il ne doit pas supposer l'égalité entre les deux
énergies comme substitut au raccord. Le nom de fichier
`GeneralPBReturnCentered` ne constitue pas cette preuve : à l'empreinte
relue, `original_to_quotient` compare les infima `labeledPartialEnergy`
non restreints ; le véritable lemme centré est celui de
`GeneralPBCanonicalEnergy` décrit ci-dessus.

L'admissibilité éventuelle du même profil canonique doit ensuite être
une conclusion depuis les degrés entiers bornés du quotient et les
deux centrages, en utilisant le vrai iff CP et la périodicité des
fractions. Une hypothèse recevant directement un profil canonique déjà
CP, une chaîne BR déjà identifiée à celui-ci ou une comparaison
d'énergie finale ne fermerait pas les obligations encore ouvertes.
