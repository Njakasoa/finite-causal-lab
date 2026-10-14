# Avancement et frontières après G031

13 octobre 2026. Le certificat global G031, statut
`PASS_LEAN_GENERAL_GH_ALL_MINIMIZERS`, clôt FCL-061 **dans la
relaxation tensorielle réelle** : pour `m,T≥2`, `q≥1`, `0<r<m`, il
caractérise dans les deux sens tous les minimiseurs non négatifs de
masse `m*q+r` à marges naturelles, avec groupes hauts choisis
indépendamment par mode. La nécessité déduit les marges `q/q+1`, le
support `k/k+1`, les masses euclidiennes et les quatre degrés de couche
sans les supposer. La suffisance utilise la vraie norme sur les modes
indépendants. Les bornes `q<λ<q+1`, la stationnarité dérivée pour chaque
coordonnée d'un maximiseur positif et les bords `b=0`, `k=0`, `k=T−1`
sont inclus. Le rapport accepté conserve les 331 objets compilés et
526 entrées G030 ; il totalise 340 modules, 2162 déclarations auditées,
57 nouvelles, 9 modules recompilés, 38 commandes de génération et
9 dépendances.

Le résultat PB canonique FCL-140 demeure celui de G028 : minimum sur
les profils admissibles d'une classe asymptotique **éventuellement CP**
avec ses hypothèses de graine et de résidu. G031 ne transforme pas ce
résultat en classification de tous les profils à petit `q`.

Restent ouverts dans la formalisation Lean de ce lot :

- GH.5 entier / FCL-062, sa construction arithmétique et les valeurs
  opérationnelles dans les classes obstructives ;
- FCL-071/072 et le raccord causal IG général, y compris l'encodage et
  la réalisation du transducteur commun ;
- NP53.3–6, la réalisation du degré minimal du témoin arithmétique,
  les hypothèses de hauteur, les rayons entiers et Presburger ;
- l'audit de priorité auprès des textes primaires proches, y compris
  les sources encore inaccessibles ou seulement parcourues en partie.

Le manuscrit 0.7-local ajoute la carte de couverture G031 sans modifier
les 14 énoncés, 13 preuves et 15 références de 0.6. Le PDF local est
compilé hors ligne sous Tectonic épinglé. La relecture indépendante et
le certificat PDF final sont traités séparément ; aucune soumission ou
publication n'est revendiquée ici.
