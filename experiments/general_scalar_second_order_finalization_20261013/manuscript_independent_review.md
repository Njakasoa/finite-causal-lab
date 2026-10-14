# Contre-revue indépendante du manuscrit 0.11

Date : 13 octobre 2026  
Résultat : **concordance documentaire confirmée**, sans défaut matériel de portée repéré.

Cette revue porte sur les artefacts documentaires figés, leur certificat et les pages PDF indiquées. Elle ne relance ni compilation ni vérificateur mathématique et ne modifie aucun fichier du lot manuscrit.

## Identité et certificat

Les empreintes SHA-256 recalculées correspondent aux valeurs attendues :

- source `manuscripts/degree_six/main_v0_11.tex` : `e91e26d1bd9a1ae8ab5759f16af38e6ac11aaf297752ed712e25e3fad40b651a` ;
- PDF `manuscripts/degree_six/main_v0_11.pdf` : `1d26bb55e879e442e83145b62029b62ed538f5ab1ed4f6cbec2ee25a88874862` ;
- certificat `experiments/manuscript_general_scalar_second_order_sync_20261013/verification.json` : `b4429084117bc928762bf461dbf5becda0d7e64c226ebf056f40c0b09802596e`.

Le certificat annonce 30 pages, 14 énoncés mathématiques, 13 preuves et 15 références préservés. Ses 104 identifiants Lean audités se répartissent en 95 identifiants antérieurs et 9 ajouts G035. Il compte 381 modules, 2456 déclarations auditées, 42 nouvelles déclarations et 8 modules recompilés. Les 18 artefacts manuscrits antérieurs et les 33 artefacts de vérification conservés sont identifiés par empreinte. Les 666 entrées gelées de G034 restent référencées comme provenance.

La compilation consignée a rendu le code 0 avec la source inchangée pendant la compilation. Les références sont résolues, aucun caractère manquant ni texte hors page n’est signalé. L’empreinte de validation Lean G035 donnée par le certificat est `195e01e3496238ae0bbd49a0d063b33f2016d6f260f7da3f711976c1cf78b69c`. Le certificat maintient `goal_complete=false` et `novelty_established=false` ; son statut de registre précise que la version est locale et non soumise.

## Portée mathématique relue

La page de statut et les sections de couverture distinguent correctement les résultats tensoriels des conclusions causales. Pour un format fixé `m,T ≥ 2`, `0 < r < m`, la borne scalaire s’applique à `q ≥ 2mT` et donne le développement de la vraie valeur relaxée

\[
\lambda_q=q+\frac rm+\frac{g^2}{2Vq}+O(q^{-2}),\qquad V>0,
\]

avec la borne explicite `19 m² T⁸ 4^T / q²` dans le résultat formalisé. Pour le cas D6, les paramètres rapportés sont `g=45/64`, `V=2` et la correction `2025/16384`. Le texte ne présente pas l’expansion comme uniforme en format : les paramètres sont fixés, et le seuil de la borne entière inclut séparément le seuil `Q₀` de G033 et `2mT`.

Le résultat entier concerne le vrai minimum sur tous les tenseurs naturels de masse `mq+r`, sans restriction initiale de support ou de marges. Le transfert utilise bien `0 ≤ M_q−λ_q ≤ C/q³` au-delà de `Q₀`; il donne la même correction d’ordre `q^{-1}` aux **valeurs minimales**, avec constante `19m²T⁸4^T+C` et seuil `max(Q₀,2mT)`. Le manuscrit ne prétend pas en déduire une convergence des tenseurs minimiseurs ni une limite de l’écart `q³(M_q−λ_q)`.

La partie IG reste conditionnelle. La construction emploie le même groupe haut dans chaque mode et fournit une période suffisante, sans en revendiquer la minimalité. Les rayons récupérés exigent une vraie graine centrale explicite ; l’autre wrapper exige en outre une référence rationnelle faisable. Le cas `h=0` est correctement distingué : l’incrément canonique n’ajoute pas de masse proportionnelle à `q` dans la couche haute, tandis que la graine peut conserver la masse finie `r(T−k)`. Le texte ne dit donc pas que cette couche disparaît des tenseurs de départ.

Les formulations de FCL-073 et FCL-075, du pont causal général, de la limite énergétique des vrais minima par classe, des faces singulières et de l’existence générale des graines restent explicitement partielles ou ouvertes. Aucun passage ne transforme la consultation bibliographique ciblée en preuve de nouveauté. Cette frontière est cohérente entre la page de statut, la table G035 et la section « Frontière de la formalisation et antériorité ».

## Contrôle visuel et remarque éditoriale

Les pages 1, 18 et 24–27 ont été inspectées. La page 1 rend lisiblement le titre, le résumé, le statut et les définitions de la relaxation ; les pages 24–27 montrent la table G035, les hypothèses IG et les limites ouvertes sans troncature apparente. La composition reste lisible malgré les noms Lean longs dans la table.

Le journal de compilation conserve un débordement horizontal mineur (3,97 pt) et quelques lignes bibliographiques sous-remplies. Ce sont des avertissements typographiques, non des erreurs de compilation ou de portée ; ils ne masquent pas les énoncés contrôlés dans les pages examinées.

Conclusion de cette contre-revue documentaire : le certificat et le PDF concordent avec les empreintes annoncées, et la présentation de G035 conserve les hypothèses de format fixé, de seuil, de graine et de résultat portant sur les valeurs. Aucune clôture de FCL-073, FCL-075, de la cible générale ou du goal n’est justifiée par le manuscrit 0.11.
