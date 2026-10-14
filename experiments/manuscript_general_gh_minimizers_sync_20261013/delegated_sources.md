# Sources Lean G031 reliées au manuscrit 0.7-local

13 octobre 2026. Ce relevé est distinct de la source TeX et du rapport
PDF. Les neuf sources ci-dessous ont été produites et compilées dans
leurs lots Lean respectifs. Le manuscrit les cite ou les utilise par
leurs déclarations auditées ; ce lot éditorial ne les modifie pas.

| Source `formal/degree_six/DegreeSix/` | SHA-256 G031 | Rôle |
|---|---|---|
| `GeneralTensorGHBounds.lean` | `3e21ca9295eb2bd18cf14fec7aef34ff0d85c82e2502827ca4e452077076c91c` | `q<λ<q+1` |
| `GeneralTensorPositiveStationarity.lean` | `8fb9cc3966a6d66465825c1587014a3b72d261bfcdc6865683700ca470760b36` | Variation de toutes les coordonnées positives |
| `GeneralTensorStrictChord.lean` | `b86fef71ddc12080681d95cf5b625bf003e4c390b9a7d32151d3550b2f2c5ecb` | Sécante stricte et support |
| `GeneralTensorGHMinimizerEquality.lean` | `76b10a76c2be92f2b2e9aa45e952e089886d4bb8dfb7a218bae7bd3c7a8cab6b` | Groupes hauts par mode, chaîne d'égalité |
| `GeneralTensorGHMarginRigidity.lean` | `9b5934699ca139a0f3380c56fa7a6a8c00e55191d23518cc9de666e56902e867` | Marges individuelles `q/q+1` |
| `GeneralTensorRowLayers.lean` | `0f91165f61dbd60a135147d7d86f747a8f26d229b8aed94330c03595ad1bbb49` | Masses et marges des couches par mode |
| `GeneralTensorRowLayerCertificate.lean` | `521fcabc4be28b775f7d848abf93a82dc7f094a21c26b938af83af4ea63820c4` | Suffisance via vraie norme |
| `GeneralTensorGHMinimizers.lean` | `1fa4f19fb885e4b6d59ec68275c34dac5bc7e9dec075377c4037864d21cd5470` | Nécessité et équivalence finale FCL-061 |
| `GeneralGHMinimizersAudit.lean` | `017461e54218ea0d66cc8da37c8a177963853b7cc2bc0d48048f5b4f8d56da95` | Audit des signatures et axiomes |

Provenance acceptée :
`experiments/lean_global_20261012/validation_031/verification.json`,
SHA-256 `c8b42f60850bcd0db2b3aa9cd33cd64019b600ffcbff4107160d6b0e1b0924f9`.
Le script `prepare.py` réassure les empreintes ci-dessus contre le
rapport G031 avant la synchronisation finale. La relecture scientifique
et bibliographique reste une tâche séparée de cet audit formel.
