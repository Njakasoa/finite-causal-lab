# Revue initiale de portée — tables contingentes et graines privées mesurables

Date : 14 octobre 2026. Cette note vérifie la portée mathématique proposée pour réduire un mélange privé de tables contingentes à une politique comportementale unique, puis pour étendre cette réduction à un seed mesurable indépendant. C’est une revue analytique préliminaire : aucune preuve de ce lot n’est compilée et aucune nouveauté ou priorité n’est établie.

## Modèle à figer

Fixer un horizon fini `T`, des ensembles finis `A`, `O`, `L`, `S`, avec `A` non vide. À la ronde `t`, l’histoire publique est `h_t ∈ H_t := (A × O)^t`. Elle contient les actions et observations passées, donc le testeur a rappel parfait de ses actions. Le nœud de décision est `(t,h_t)` avec `t<T`; l’ensemble `N` de ces nœuds est fini. Une table déterministe est une fonction totale `d : N → A`, et `D := A^N`.

Le simulateur est une machine causale `M=(E,(Q_t)_{t<T})`. L’encodeur échantillonne l’état initial suivant `E(s_0|i)` après le choix du label `i`. Le testeur choisit `a_t` à partir de `h_t` avant la ronde. Ensuite le simulateur tire conjointement l’observation et l’état suivant selon `Q_t(y_t,s_{t+1}|s_t,a_t)`. `S` est toute la mémoire persistante du simulateur; le seed privé du testeur n’est ni une coordonnée de `S`, ni un argument de `E` ou de `Q_t`. Les tirages du simulateur après l’état initial sont frais conditionnellement à ces noyaux. La politique du testeur ne reçoit ni `i` ni l’état caché `s_t`.

La préparation `ρ` est une loi normalisée sur `L`, identique pour le simulateur réel et l’idéal, indépendante du seed du testeur et de la randomisation du simulateur. La loi de mélange `μ` sur `D` est une vraie distribution : `μ(d)≥0` et `∑_{d∈D} μ(d)=1`. Cette normalisation est requise pour `W(ε)=1` et pour l’initialisation de la récurrence de réalisation. Dans la réponse Claude, la phrase « seules `A` non vide et `μ≥0` » décrit au plus les identités locales `V≤W` et `W·π=V`; elle ne remplace pas `μ∈Δ(D)` pour l’énoncé complet.

Les noyaux `Q_t` doivent rester joints en `(y,s')`. Séparer les marges d’observation et d’état ajouterait une indépendance qui n’appartient pas au modèle. Les normalisations de `ρ`, `E` et des `Q_t` sont nécessaires pour parler de vraies lois de probabilité; la factorisation algébrique des poids, prise seule, n’utilise que des poids non négatifs.

## Task A — une politique comportementale valable avant le simulateur

Pour `h=((a_0,y_0),…,(a_{k-1},y_{k-1}))`, noter `h_j` son préfixe de longueur `j`, et définir récursivement

`C(ε)=D`, `C(h·(a,y))={d∈C(h) : d(k,h)=a}`.

Poser

`W_μ(h)=∑_{d∈C(h)} μ(d)` et `V_μ(h,a)=∑_{d∈C(h), d(k,h)=a} μ(d)`.

Pour un choix fixé `a₀∈A`, définir `π_μ(a|h)=V_μ(h,a)/W_μ(h)` si `W_μ(h)>0`, et `π_μ(a|h)=1[a=a₀]` sinon. La définition directe de `V` est nécessaire : si `O=∅`, le prochain historique n’existe pas, alors que la somme sur les tables compatibles au nœud courant est encore définie.

La partition finie de `C(h)` par l’action au nœud donne `∑_a V_μ(h,a)=W_μ(h)` et, par non-négativité, `0≤V_μ(h,a)≤W_μ(h)`. Donc `π_μ(·|h)` est normalisée. L’identité division-free `W_μ(h)π_μ(a|h)=V_μ(h,a)` vaut aussi lorsque `W_μ(h)=0`, puisque alors `V_μ(h,a)=0`. Enfin `W_μ(h·(a,y))=V_μ(h,a)`, indépendamment de `y`.

Pour rendre le cœur de preuve explicite, introduire le poids d’environnement `G_{M,i}(h,s_k)` obtenu en forçant les actions indiquées par `h` et en multipliant les noyaux joints du simulateur. Ce n’est pas une loi conditionnelle sur `h`. Pour une politique `p`, son poids de réalisation est `R_p(h)=∏_{j<k}p(a_j|h_j)`. Une récurrence sur `k` donne

`P^p_{M,i}(h,s_k)=R_p(h)·G_{M,i}(h,s_k)`.

Pour une table `d`, `R_d(h)=1[d∈C(h)]`; par conséquent

`∑_d μ(d)P^d_{M,i}(h,s_k)=W_μ(h)G_{M,i}(h,s_k)`.

L’identité `W_μ(h)π_μ(a|h)=V_μ(h,a)` puis `W_μ(h·(a,y))=V_μ(h,a)` donnent, par induction depuis `W_μ(ε)=1`, `R_{π_μ}(h)=W_μ(h)`. Ainsi, pour chaque préfixe, label et état du simulateur,

`P^{π_μ}_{M,i}(h,s_k)=∑_d μ(d)P^d_{M,i}(h,s_k)`.

Cette égalité est plus forte que l’égalité de la seule loi du transcript. Elle s’étend à toute préparation `ρ` par somme sur `i`. Comme `π_μ` ne dépend que de `μ`, du nœud et de `a₀`, la même politique précède et sert simultanément `M`, la machine idéale, tout label et toute préparation admissible.

Cas limites à garder dans les définitions : à `T=0`, `N=∅`, `D` est singleton et `π` n’a aucun choix; une histoire de poids nul utilise la branche `a₀`; aucune positivité stricte des lignes n’est supposée. Si `O=∅`, les identités finies restent algébriquement formulables avec `V` direct; pour `T>0`, un noyau stochastique normalisé vers `O×S` n’existe pas lorsque `S` est non vide, donc l’instance probabiliste correspondante est vide.

## Task B — chaque politique comportementale vient d’un mélange de tables

Pour toute politique normalisée `π(a|t,h)`, poser

`μ_π(d)=∏_{(t,h)∈N} π(d(t,h)|t,h)`.

La somme sur toutes les tables se factorise en `∏_{(t,h)∈N}∑_{a∈A}π(a|t,h)=1`; le produit vide vaut `1`. La contrainte `d∈C(h)` porte seulement sur les nœuds `(j,h_j)` pour `j<k`. Ces nœuds ont des temps différents, donc la mise à jour d’une coordonnée n’affecte pas les autres contraintes. En sommant les coordonnées non contraintes, on obtient

`μ_π(C(h))=∏_{j<k}π(a_j|h_j)=R_π(h)`.

Aucune probabilité de choix ne doit être strictement positive. La factorisation d’environnement prouve ensuite l’égalité des lois de préfixe et de transcript entre `π` et le mélange `μ_π`, pour toutes les machines et préparations du modèle.

Cela donne une égalité de classes de lois : mélanges finis de tables et politiques comportementales se représentent mutuellement pour ce modèle à rappel parfait. Cela ne signifie pas que les deux stratégies sont le même objet aléatoire ni que leurs espaces d’échantillonnage coïncident.

## Extension à un seed privé mesurable

Soit `(Ω,𝓕,P)` un espace de probabilité. Pour chaque nœud fini `n∈N`, supposer l’action de table `δ_n:Ω→A` mesurable. La table `δ(ω)∈D` est alors mesurable : chaque fibre `δ⁻¹({d})` est l’intersection finie des événements `δ_n=d(n)`. La loi image `λ(d)=P(δ=d)` est normalisée. Aucune hypothèse standard-borélienne sur `Ω` n’est nécessaire pour cette projection finie.

La loi effective du seed doit être comprise avant de la remplacer par `λ`. Pour un chemin complet `x=(i,s_0,…,s_T,a_0,y_0,…,a_{T-1},y_{T-1})`, son poids conditionnel réel est

`κ(ω,x)=ρ(i) E(s_0|i) ∏_{t<T} 1[a_t=δ_{(t,h_t)}(ω)] Q_t(y_t,s_{t+1}|s_t,a_t)`.

Le processus réel est la mesure jointe sur le seed et le chemin définie par `P(dω)κ(ω,x)` (avec somme sur l’espace fini des chemins). Sous les normalisations des lois, `κ(ω,·)` somme à `1`; sa mesurabilité vient de la dépendance par la table finie. En intégrant sur `ω` et en partitionnant par les fibres `δ⁻¹({d})`, la marginale du label, de l’état et du transcript devient le mélange `∑_d λ(d)P^d`. La Task A fournit alors la même `π_λ` pour le simulateur réel et l’idéal.

Cette dernière égalité est une égalité après marginalisation du seed. La loi réelle vit sur `Ω×X`; la somme finie sur `D` est un alias exact de cette marginale, et la loi de politique comportementale n’a pas de coordonnée `Ω`. Il ne faut pas présenter ces trois espaces comme identiques. Un seed corrélé à `i` produit en général des lois `λ_i` différentes et ne permet pas cette politique label-aveugle commune. Un seed lu par `E` ou `Q_t` change la factorisation. Les actions antérieures doivent rester observées dans `h`.

La conversion d’un processus avec mémoire privée mise à jour vers cette forme demande une preuve séparée. Si toute sa randomisation peut être fixée dans un seed mesurable indépendant et si l’action à chaque histoire contrefactuelle est une fonction mesurable de ce seed, on obtient une table mesurable. Pour des noyaux arbitraires de mise à jour sur espaces de mémoire généraux, soit prouver une réduction au niveau des lois, soit indiquer les conditions de représentation utilisées; ne pas étendre automatiquement le théorème des tables à ces processus.

## Conséquence minimax et frontière de portée

Pour toute machine fixée `M` et préparation `ρ`, l’égalité universelle de lois donne la même erreur TV de transcript pour le mélange, la politique `π_μ` et le seed indépendant après projection. Elle préserve donc les valeurs dans l’ordre

`inf_M sup_ρ sup_testeur TV(L_{M,ρ},L_{M*,ρ})`,

avec `M` choisi avant le testeur. Elle n’autorise pas à permuter ces quantificateurs. Pour une majoration d’erreur uniforme sur les tables, la convexité de TV suffit; la réduction universelle est nécessaire pour transporter les lois elles-mêmes ou une borne qui dépend de la politique.

G042 compile déjà une récursion à seed initial fini et une égalité des valeurs worst-case/minimax pour les classes finies étudiées. `GeneralCausalFiniteSeed.lean` mélange les lois conditionnelles par seed; `GeneralCausalFiniteSeedMinimax.lean` en déduit les valeurs pour tout nombre fini de seeds. Ces arguments n’introduisent pas la construction `π_μ` commune à toutes les machines. `FiniteMeasureProjection.lean` compile une projection générique d’une mesure vers un domaine fini à fibres mesurables, et `MeasurableSeededTester.lean` établit une identité d’intégrale et une borne TV dans le modèle D6 à trois rondes. La réduction générale des lois de préfixe avec état caché vers une unique politique comportementale, et son raccord pour tout horizon au seed mesurable, restent à compiler. Le certificat G042 marque `universal_behavioral_realization_formalized`, `arbitrary_measurable_seed_pushforward_formalized`, `private_updated_memory_representation_formalized` et `general_private_seed_reduction_closed` à `false`.

Plan de preuve Lean à auditer : (1) modèle causal et factorisation `P=R·G`; (2) consistance récursive `C`, sommes `W,V`, normalisation et identité `W·π=V`; (3) récurrence `R_{π_μ}=W` et égalité des lois jointes préfixe/état; (4) produit `μ_π` et calcul de sa masse sur `C(h)`; (5) projection mesurable finie, loi jointe réelle sur seed et chemins, puis égalité intégrale avec le mélange; (6) transfert TV et minimax en gardant l’ordre des quantificateurs. Les noms d’API Lean de la consultation Claude sont des suggestions, pas des identifiants vérifiés. Ce lot n’a lancé aucune compilation.

## État de preuve, sources et conservation

La consultation Claude est archivée sous `experiments/claude_private_tester_seed_abstract_20261014/` : prompt SHA-256 `1461c27ce20164f2d5d2cfca0c02a7e7d783f0dca9fc17a4a3c146877826bfe9`, réponse `53497ca914439770a0f115f6fa93be0d586818266ee977492b91839520d636fc`, contre-revue root `8fd65c649866a829ab8e88dd78dc346ab0a328547ecc51c324cdbf83a0ca8c36`, revue Luna antérieure `ba68ac661e26a563420eb224a4753506ba2f825d18cc5caa6091afaa16266a8c`. Les deux revues relèvent correctement la normalisation de `μ` et la frontière entre preuve analytique et preuve compilée. Les fichiers originaux sont laissés intacts.

La réponse invoque Kuhn (1953), Aumann (1964) et l’absence de nouveauté; ces allusions bibliographiques n’ont pas été vérifiées sur les textes primaires. Aucune conclusion de priorité, d’antériorité ou de nouveauté n’est retenue. Aucun calcul numérique n’a été effectué.

Le baseline G042 du présent lot et `registry_before.json` restent les snapshots de référence, en lecture seule. Leur préparation et la revue physique séparée sont consignées dans `baseline.json`, `pre_scope_physical_audit.json` et `pre_scope_physical_audit_followup.json`. Le reçu initial avait quatre différences par rapport aux anciens hash des documents d’état; le suivi démontre que les quatre octets antérieurs restent dans `integration_baseline` et que les versions actuelles correspondent au reçu final G042. Les objets, snapshots, logs, générateurs, dépendances, archives, notes, revues et le PDF 0.18 sont documentés dans ces reçus. `pdfinfo` n’est pas disponible; le PDF courant correspond octet par octet au hash certifié, et les 43 pages sont attestées par le certificat du manuscrit.
