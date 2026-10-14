# Contre-revue indépendante — racine GH.4 et masses finies

13 octobre 2026. Relecture **en lecture seule** des sources compilées,
des snapshots et des journaux. Aucun fichier Lean n'a été modifié pour
cette contre-revue.

## Sources et état

| Source | SHA-256 gelé | Dernier essai, code retour |
|---|---|---|
| `GeneralTensorGHRoot.lean` | `7aa1756f5cd70658e8dee69cd6aa85b98faadd16c3da29fd467e854c16ae5754` | `gh_root_attempt_1791887397114522262_DegreeSix_GeneralTensorGHRoot.json`, `0` |
| `GeneralTensorGHFiniteMasses.lean` | `1774f9b41c64e5d61864434e649f702e501c4a921a656b7a60cb659cc44bc3e5` | `gh_finite_attempt_1791887604163951610_DegreeSix_GeneralTensorGHFiniteMasses.json`, `0` |
| `GeneralTensorScalarReference.lean`, dépendance examinée | `e6a2a57280026a209dd1a246a407e66b2cd04be3e286ee94b402824223f1e94d` | construction CP et certificat de vraie norme |

Les deux essais finaux ont un journal vide, un snapshot de même SHA que
la source et `source_unchanged_during_compilation=true`. Les cinq essais
de la racine et les six essais des masses finies sont conservés en
triplets source, log, JSON, échecs compris. Aucun `sorry`, `admit`,
`native_decide` ni axiome nouveau n'apparaît dans ces deux modules.

## Vérifications de bord et de logique

* `finiteGHN=m*q+r`, `finiteGHH=r*(q+1)`, `finiteGHK=T*H/n`,
  `finiteGHB=T*H%n`, `finiteGHA=n-b` reprennent exactement la division
  euclidienne de GH.2. Avec `r<m` et `q>0`, `H<n`; donc `k<T`. Avec `n>0`,
  `b<n` et `a>0`, tandis que `b=0` reste permis. `finite_gh_mass_sum` et
  `finite_gh_high_incidence` utilisent `Nat.div_add_mod` et vérifient
  `a+b=n`, `k*a+(k+1)*b=T*H` sans cas séparé omis.
* La racine n'est pas postulée. `finite_gh_stationarity_one` déduit des
  deux identités de masse `ghStationarity ... 1=T*(m-r)*r>0` ;
  `gh_root_exists_gt_one` construit un point explicite
  `M=1+l*T*(a+b)` où le polynôme est négatif et applique la continuité.
  Le point renvoyé est strictement supérieur à `1`. Le théorème de
  négativité à droite d'une racine positive donne ensuite l'unicité.
* Les arguments de signe couvrent `k=0` : le facteur `k*a` peut s'annuler,
  mais le facteur droit `(T-k)*a` reste positif et la borne stricte se
  fonde sur `T≥2`, `a>0`. Ils couvrent `k=T−1` : le coefficient
  `(T-k-1)*b` peut s'annuler, tandis que `(T-k)*a=a>0`. Ils couvrent
  `b=0` : aucune preuve ne réclame `b>0`, et la couche haute vide a degré
  et masse nuls. À titre de vérification arithmétique de cas admissibles,
  `(m,T,r,q)=(5,2,1,1)` donne `k=0`, `b=4`, tandis que
  `(2,3,1,1)` donne `k=T−1=2`, `b=0`.
* `finite_gh_total_margin_formulas` divise uniquement par `T`, `r` et
  `m-r`, tous strictement positifs. Ses deux égalités donnent les marges
  basses `q` et hautes `q+1`, y compris quand `b=0`. Le théorème final
  `finite_gh_cp_reference` demande exactement `m,T≥2`, `q≥1` et
  `0<r<m`; aucun seuil caché `q≥2mT` ni hypothèse de stationnarité dans
  sa signature. La stationnarité GH.4 est **une conclusion**.

## Normalisation et portée du certificat CP

`GeneralTensorScalarReference.exists_scaled_two_layers` invoque le vrai
théorème de calendrier entier `GeneralCP.exists_two_layers` pour les deux
couches de masses `S*a` et `S*b`, avec
`S=cpScale T high=T*lowSize high*highSize high>0`. Le tenseur candidat
est `(A0+A1)/S` cellule par cellule. Les preuves de masse et de degrés
annulent exactement ce facteur ; cette division construit une entrée
**réelle rationnelle**, sans revendiquer une entrée entière ou le critère
GH.5. `two_layer_norm_eq_scalar` utilise `weighted_norm_le` sur tous les
potentiels de modes indépendants, plus le test scalaire admissible, pour
prouver l'égalité avec la **vraie** norme, pas seulement une borne de
Rayleigh. La stationnarité nécessaire à cette égalité est fournie par
`finite_gh_root`.

Conclusion de la contre-revue : les quatre cas ciblés et la portée
`q≥1` sont couverts par les hypothèses et appels inspectés ; aucune
lacune de bord n'a été repérée dans ces deux modules compilés. Ce constat
n'est ni une classification de tous les minimiseurs, ni un théorème de
réalisation entière non renormalisée, ni un audit de nouveauté ou de
priorité. La validation globale G030 demeure une étape distincte.
