**Contre-revue CP/IG générale — 13 octobre 2026. Statut final : favorable
sur les sept empreintes gelées ci-dessous.** Le préfixe compilé014 de
`GeneralCPProfiles` est conservé octet pour octet ; les deux corollaires
ajoutés et compilés016 ont été relus séparément. Aucune lacune mathématique
n'a été repérée. Cette revue ne prononce pas la clôture de PB général.

La revue a été faite en lecture seule, sans compilation nouvelle ni réseau.
Seul ce rapport est créé ou modifié par le relecteur. Les deux sources
`GeneralPBCanonicalIdentification` et `GeneralPBCanonicalProfile` restent
gelées. Les certificats de compilation cités sont ceux déjà produits par
les auteurs ; une inspection des signatures n'est pas présentée comme un
nouveau rejeu de Lean, ni comme un audit d'antériorité.

**Périmètre et empreintes constatées.** Les chemins de la première colonne
sont relatifs à `formal/degree_six/DegreeSix/`.

| Source | SHA-256 relu | Certificat déjà existant |
| --- | --- | --- |
| `GeneralCPBinary.lean` | `014d113d57398faaba8d352880b071e0e7345dce9d8a8eb49b0b29ea0b70fac9` | `general_cp_attempt_003`, code0, journal vide |
| `GeneralCPLayers.lean` | `dbf733564a2a7fd7a95b2d7d5146096ad58f0bb34f4e7d31a5ae87db438cc82e` | `general_cp_attempt_006`, code0, journal vide |
| `GeneralCPProfiles.lean` | `d9d6e8110312bd338a342c9c0a8697abab22aa0dbce602c0304e2e0ed815897b` | `general_cp_attempt_016`, code0, journal vide |
| `GeneralCPAffineBounds.lean` | `5b899e45878e758662961b0dd5c8441b893c9989e322cd77c13f89f0852432ef` | `attempt_504`, code0, journal vide |
| `GeneralIGAffineDegrees.lean` | `fde27670bad8ba2930b231ce3e3dcd026222fb9c34a119848f6602043f2bb0c1` | `attempt_506`, code0, journal vide |
| `GeneralIGIntegralDegrees.lean` | `54d5da3f93de5a442345b1090ff2e0428016a3613d86822f7796ffc456f80548` | `attempt_508`, code0, journal vide |
| `GeneralIGFractionalPeriodicity.lean` | `a985e5886fb2b72109fcecd5c5ac91af7371f9921729afcd9765f12b3ab25818` | `attempt_509`, code0, journal vide |

Tous ces certificats déclarent `lake env lean -j2 -T4000000`, une limite de
540s et une empreinte de source concordant avec la source relue. Les trois
certificats CP déclarent en outre le verrou partagé et son acquisition.
Les recherches locales dans les sept sources n'ont trouvé ni `sorry`,
`admit`, nouvel `axiom`, `unsafe`, `native_decide`, ni hypothèse cachée
`Nonempty`/`Inhabited`. Ce contrôle lexical ne remplace pas l'audit des
axiomes transitifs prévu dans le certificat global.

**Quantificateurs et réalisation entière.**

1. `GeneralCPBinary.exists_binary_schedule` quantifie sur un type fini
   arbitraire de modes. Il réalise exactement les nombres naturels `H t`
   par `Fin N` colonnes binaires, sous `H t ≤ N` et `∑H=j*N`.
   La preuve est une induction entière sur `N`. La première colonne est
   choisie entre les modes pleins et les modes positifs ; aucun arrondi,
   solveur ou tirage aléatoire n'intervient. Le raffinement vers les labels
   utilise `FiniteAssignment.exists_refined_assignment`, dont les seules
   hypothèses sont les égalités de cardinalités des fibres de types.

2. `GeneralCPLayers.layer_realizable_iff` caractérise un vrai tenseur
   `NaturalTensor Mode Label`, masse `N`, support exactement dans le poids
   haut `j`, et marges `d`. Les conditions nécessaires et suffisantes sont
   les sommes de marges par mode et le moment haut global. Le calendrier
   construit est compté avec multiplicité pour produire les cellules
   naturelles. Aucun passage d'un couplage réel à un couplage entier n'est
   supposé.

3. `central_realizable_iff` traite séparément les deux couches `k` et
   `k+1`. Les identités de masse et de moment du tableau total sont des
   hypothèses explicites. Le complément `total-d` est naturel grâce à la
   borne `d≤total` ; ses sommes et son moment sont ensuite démontrés.
   Aucune connexité du support, positivité cellulaire ou présence des deux
   types n'est requise.

4. `GeneralCPProfiles.real_degrees_feasible_iff` conserve les conditions
   `IntegerValued D`, `0≤D≤total` avant la construction. La conversion de
   `D` en marges naturelles est justifiée par son intégralité et sa
   nonnégativité, sans plancher. `IGProfileFeasible` utilise les vraies
   masses `finiteLowerMass`/`finiteUpperMass`, la vraie couche `layerIndex`
   et les marges totales individuelles `q+side.val`. Son objet est la
   faisabilité tensorielle entière ; le contrat causal, les préparations,
   l'ordre action/observation et les mémoires ne sont pas redémontrés ici.

**Équivalence CP éventuelle, sans réalisation initiale supposée.**

Le théorème `ig_profile_eventually_realizable_iff` du préfixe014
(`GeneralCPProfiles.lean:381`) fixe `m,T,r,P,s`, le tableau de types `side`
et un même profil réel `δ`, puis affirme

    (∃Q, ∀q≥Q, q%P=s → IGProfileFeasible(m,T,r,q,side,δ))
       ↔ centrages + intégralités au résidu + bornes persistantes.

Il suppose `m,T≥2`, `0<r<m`, exactement `r` labels hauts par mode,
`P>0`, `s<P` et l'intégralité de `P` fois chaque pente. Ces conditions
rendent la classe de résidus non vide et non bornée. L'intégralité au
résidu porte sur `u*s+v`, même si `s` est inférieur au seuil physique ;
la propagation affine est une identité arithmétique, et aucune
réalisabilité de l'indice `s` n'est demandée.

Le sens suffisant utilise un seuil commun sur le type fini de sommets,
le seuil `2*m*T` pour rendre naturelles les vraies masses, puis le critère
CP fini pour chaque `q` admissible. Il ne comporte aucune hypothèse de
couplage ou de graine réalisable. Le sens nécessaire construit un indice
`q≥max(Q,2*m*T)` avec `exists_large_residue`, applique à cet indice la
faisabilité déjà impliquée par le membre gauche, et en déduit les
centrages, l'intégralité au résidu et les deux bornes persistantes. Cet
indice est une conséquence de l'hypothèse éventuelle, sans circularité.

Le théorème unidirectionnel `ig_profile_eventually_realizable` n'exige
pas `P>0` ni `s<P`. Son assertion reste logiquement valide sur une classe
vide ; il ne doit pas être utilisé seul pour affirmer la non-vacuité.
Le véritable iff impose précisément ces deux conditions.

Les deux corollaires finaux ne changent pas cet iff. Dans
`ig_profile_eventually_of_degree_seed` (`GeneralCPProfiles.lean:533`),
l'indice `q0` fournit seulement des degrés entiers dans leurs bornes et
les deux centrages. Aucune faisabilité tensorielle de cet indice n'est
supposée. `P>0` et `q0%P=s` impliquent `s<P` ; l'intégralité et les bornes
persistantes sont propagées par les lemmes déjà relus. L'indice `q0` n'a
pas besoin d'être au-dessus de `2*m*T`.

`ig_profile_eventually_of_feasible_seed`
(`GeneralCPProfiles.lean:560`) est un corollaire distinct qui reçoit
explicitement une réalisation à `q0`. Ses vrais tenseurs naturels donnent
la nonnégativité des deux masses à cet indice, même si celui-ci est sous
le seuil commun suffisant. Le critère CP fini en extrait les données du
corollaire précédent. Il n'utilise pas de réalisation supposée dans une
preuve de suffisance censée s'en passer ; sa dépendance à une réalisation
initiale est exactement celle de sa signature.

**Cas limites contrôlés.**

| Cas | Vérification et portée |
| --- | --- |
| `Mode` vide, lemmes CP génériques | Aucune sélection d'un mode n'est effectuée sans élément disponible. Le moment `0=j*N` force `j=0` si `N>0`. Le type des cellules est alors celui des fonctions sur le type vide, et un tenseur de masse positive est correctement possible pour la couche0. |
| `Label` vide, `Mode` non vide | Les sommes de marges par mode imposent `N=0`. La construction est sur `Fin0`, sans représentant artificiel. Si les deux types sont vides, les identités de moment continuent de déterminer les masses compatibles. |
| `N=0`, `a=0` ou `b=0` | Les calendriers vides et tenseurs nuls sont admis ; aucun raisonnement ne divise par ces masses. Les indices de couches restent libres lorsque la masse correspondante est nulle. |
| Types hauts ou bas absents | Le raffinement utilise les égalités de fibres, y compris les fibres vides. La spécialisation IG exige séparément `0<r<m`, mais les lemmes CP génériques ne l'imposent pas. |
| `k=0` | La pente haute inférieure et son offset sont nuls. `zero_index_high_charges` combine la borne persistante non négative avec la somme haute nulle pour obtenir les charges hautes nulles ; il ne les suppose pas. |
| `k=T−1` | La pente basse inférieure vaut1 et son offset0. `last_index_low_charges` combine la borne supérieure persistante, le centrage de chaque mode et le centrage haut global pour obtenir les charges basses nulles. |
| `h=0` | `zero_remainder_vertex_slopes` affirme les deux pentes inférieures égales à1. Il n'affirme aucune charge nulle. Les offsets et les charges restent présents dans `igVertexIntercept`. |
| Pente0 | La condition persistante est `0≤v`. La preuve affine ne divise par la pente que dans la branche où elle est strictement positive. |
| Pente1 | La condition persistante est `v≤side.val`. Elle ne remplace pas `v` par0 et ne transforme pas cette borne en annulation des charges. |
| Fractions0 | Les formules et les preuves de périodicité ne divisent jamais par une fraction. La comparaison de deux fractions dans `[0,1)` inclut0 et force seulement leur différence entière à être nulle. |
| Période0, identité locale | `affine_integer_residue_iff` et `affine_difference_integer_of_residue` restent valides : l'égalité des résidus impose alors l'égalité des indices. Aucun caractère non borné n'est tiré de cette situation. |

**Raccord aux formules IG et périodicité.**

Les soustractions des masses, pentes et offsets sont faites dans `ℝ`.
`lowSize=m−r` est raccordé à sa différence réelle sous `r<m`. Les
formules de masse et d'incidence totale sont des identités démontrées ;
les masses naturelles sont obtenues à partir de leurs expressions
entières signées et du seuil commun de nonnégativité. Les dénominateurs
`T`, `r` et `m−r` ne sont annulés qu'avec leurs hypothèses de positivité.

`sufficient_degree_period` donne une période positive suffisante
`T*(m−r)*T*r`, sans prétendre qu'elle soit minimale. Les preuves utilisent
la divisibilité des deux dénominateurs de pente, sans exiger de pente
strictement comprise entre0 et1.

`GeneralIGFractionalPeriodicity.relaxed_degree_fractions_residue` garde
explicitement les deux indices `q,q'≥2*m*T`, les deux conditions
d'intégralité de `P*uL,P*uH` et l'égalité des résidus. La preuve démontre
d'abord une différence entière des degrés affines, puis une différence
entière des fractions strictement comprise entre−1 et1. Les
hypothèses de nonnégativité protègent l'usage du plancher naturel. La
variante par périodes divisibles ne cache pas cette restriction aux
indices assez grands. Les noms « seed » dans les commentaires ne sont
pas des hypothèses de faisabilité tensorielle dans ces signatures.

**Conclusion de la revue et obligations d'assemblage.** Aucune lacune réelle
n'a été repérée dans les signatures ou mécanismes mathématiques relus.
Le gel final016 de `GeneralCPProfiles` a été confirmé par son auteur ;
l'empreinte a été relue sur le fichier courant et son certificat existant.
Le préfixe014 avant la fermeture du namespace a été comparé directement
au fichier final : ses25823octets sont inchangés. Les deux derniers
corollaires ont été relus sous l'empreinte finale du tableau.

Les composants CP relus ne prouvent pas à eux seuls PB général. Le retour
doit encore assembler la descente de populations, la dilation et
l'équilibrage des blocs, le retour exact aux labels d'origine et le
transport de la vraie valeur étendue d'énergie. Pour conclure
l'admissibilité éventuelle du même profil canonique, l'assemblage doit
appliquer l'iff avec les intégralités, centrages et bornes persistantes
effectivement dérivés du quotient ; la seule existence séparée d'un
profil aux comptes canoniques ne suffit pas. La stabilité des fractions
dans la classe relie les données canoniques aux différents indices,
mais ne dispense d'aucune de ces hypothèses. Aucune conclusion de
priorité historique, de rationalité universelle ou de mémoire causale
supplémentaire n'est attachée à cette revue.
