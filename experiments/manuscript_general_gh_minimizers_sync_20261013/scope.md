# Manuscrit 0.7-local : portée de la synchronisation GH

13 octobre 2026. La source
`manuscripts/degree_six/main_v0_7.tex` est générée depuis la version
0.6 gelée par `prepare.py validation_031`, après un brouillon distinct
`prepare.py --draft`. Le brouillon et la source synchronisée ont chacun
leur instantané `.tex`, `console.log` et `preparation.json` dans
`prepare_attempt001` et `prepare_attempt002`. La version 0.6 porte
l'empreinte SHA-256
`db99a2b9aaa192355d699c55ed1fef73ec3e485d15489dfc6a0d5b92178230a5` ;
la source 0.7 synchronisée porte
`4b47297358007af9149fd4ab83ffb907dbbeb222f3d8c4befe4ff40c832ad34c`.
Les versions 0.2 à 0.6 et leurs PDF restent inchangés.

Le rapport Lean accepté G031 est
`experiments/lean_global_20261012/validation_031/verification.json`,
SHA-256 `c8b42f60850bcd0db2b3aa9cd33cd64019b600ffcbff4107160d6b0e1b0924f9`,
statut `PASS_LEAN_GENERAL_GH_ALL_MINIMIZERS`. Le générateur vérifie le
chaînage avec G030, les 331 objets compilés et 526 entrées antérieurs,
340 modules, 2162 déclarations auditées dont 57 nouvelles, 9 nouveaux
modules fraîchement compilés, 38 contrôles de génération, 9 dépendances,
ainsi que les empreintes des neuf nouvelles sources. La carte TeX cite
neuf nouveaux identifiants Lean présents dans l'audit des axiomes.

Seules la carte de couverture et les paragraphes de statut/formalisation
sont actualisés. Les 14 énoncés mathématiques, 13 environnements de
preuve et 15 références bibliographiques de 0.6 restent textuellement
identiques, contrôle effectué par `protected_parts` dans `prepare.py` et
repris dans `verify.py`. Les labels et renvois TeX sont aussi contrôlés.

La nouvelle portée est FCL-061 : pour `m,T≥2`, `q≥1`, `0<r<m`, la vraie
norme tensorielle à modes indépendants sur les tenseurs réels non
négatifs de masse `m*q+r` et à marges naturelles a un minimum dont
**tous** les minimiseurs sont caractérisés dans les deux sens. Les
groupes hauts de taille `r` peuvent dépendre du mode. L'équilibre des
marges `q/q+1`, le support sur les couches `k/k+1`, les masses finies et
les quatre degrés uniformes par couche sont des conclusions nécessaires
et des conditions suffisantes. Ils ne sont pas supposés pour un
minimiseur de départ. La borne stricte `q<λ<q+1` et la stationnarité
dérivée pour chaque coordonnée d'un maximiseur positif sont citées avec
leurs signatures propres. Les cas `b=0`, `k=0`, `k=T−1` sont couverts.

Cette portée reste tensorielle et réelle. Le résultat PB FCL-140 est
clos seulement dans le cadre asymptotique éventuellement CP de G028.
GH.5 entier/FCL-062, FCL-071/072, la réduction causale IG générale,
NP53.3–6, la réalisation du degré minimal du témoin, les hypothèses de
hauteur, le rayon et Presburger, et l'audit d'antériorité restent
ouverts. La version 0.7 est un document local, non soumis ni publié.

`compile_wsl.py` exige la source déterministe synchronisée et utilise
le binaire WSL Tectonic épinglé avec `--untrusted --only-cached`, un
timeout de 540 secondes, cache local et instantané de chaque essai.
`verify.py` exige ensuite une relecture manuscrite distincte, vérifie
source, noms Lean, PDF, références, caractères, bornes des pages et
empreintes, puis produit le certificat PDF et les métadonnées de
registre **sans actualiser le registre lui-même**.
