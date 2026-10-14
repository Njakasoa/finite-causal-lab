# Contre-revue indépendante du pipeline G032

13 octobre 2026. Revue statique des scripts gelés `generate_audit.py`
(SHA-256 `eda6b5fdc5504762c3418465dff473fe67a92ac4071d707b24d72cc1503a31d6`),
`prepare_scope.py` (`8374e7930b27ea3b947f260151825ae3ac5112098e53f4bc818ee680719e76c8`)
et `verify.py` (`84d1e2b5320ceab6cb6b1eccce6c80a11e4ad7a025ce3cf52af14527c57c8366`).
Lecture du certificat achevé, sans exécuter le générateur, Lean ou le rejeu.

Le socle G031 est identifié par le rapport SHA-256
`c8b42f60850bcd0db2b3aa9cd33cd64019b600ffcbff4107160d6b0e1b0924f9` :
340 modules, 2 162 déclarations auditées, 554 entrées de provenance et
38 contrôles de génération. Le registre avant lot est épinglé par
`862cf14a0ae181320315d48f0eca4393352fc4e8c04fe02d8efca1d0ae686421`.

`generate_audit.py` fixe les quatre modules domaine entier, arithmétique,
construction et minimum ; le tri suit leurs imports et refuse un cycle.
Il relève les `theorem` et `lemma` des espaces de noms explicites, refuse
les doublons, génère `#check @...` et `#print axioms ...`, puis exige en
mode `--check` l'égalité textuelle de l'audit. `prepare_scope.py` exige
ces quatre sources, huit notes de portée ou revues distinctes et dix
théorèmes essentiels, dont la complémentarité des divisibilités et le
critère binaire `m=2`. Les définitions ne sont pas des déclarations
nommément auditées ; elles restent contrôlées à travers les théorèmes
qui les utilisent.

Chaque essai de développement possède les trois fichiers source Lean,
journal et JSON avec empreintes croisées. Le manifeste doit couvrir
**exactement tous** les triplets présents et son décompte est recalculé
dans `verify.development()`. Le certificat G032 recense 24 essais,
14 succès, 10 échecs ou délais et 72 fichiers, sans effacer les échecs.
Les cinq modules courants doivent chacun avoir un essai réussi sur la
source exacte, sans avertissement ni erreur, avec délai fixé à 540 s.

`verify.py` protège les 554 entrées G031 avec leurs copies, les 340 objets
et journaux certifiés, 4 976 fichiers historiques, les manuscrits 0.2–0.7
et le HEAD. Il contrôle Lean et neuf dépendances épinglées. Le générateur
historique dynamique est rejoué à partir de son instantané G028 ; les
38 contrôles anciens plus le nouvel audit donnent 39 contrôles. Le rejeu
compile fraîchement quatre modules de preuve et un audit, avec `-j2`,
un seul processus Lean à la fois, et admet seulement `propext`,
`Classical.choice` et `Quot.sound` dans les 19 nouveaux contrôles d'axiomes.
Les empreintes des sources, `.olean`, journaux et métadonnées sont
vérifiées. Le verrou `flock` reste externe à `verify.py` et appartient à
la commande de lancement.

Le contrôle autonome compare maintenant **tout** le champ
`general_gh_integer_scope` du rapport à `scope.json`, et son champ
`remaining_obligations` à la liste du scope. Le défaut relevé dans une
version préparatoire est ainsi corrigé avant certification. La portée
consignée demeure tensorielle : critère nécessaire et suffisant GH.5,
réalisation naturelle, écart strict, couches complémentaires et cas
binaire sur `m,T≥2`, `q≥1`, `0<r<m`. `full_claim_closed` est faux : le
transducteur causal général et le succès robuste restent ouverts.

Le certificat accepté `validation_032/verification.json` a SHA-256
`8fdc96e4abe0cfba4f24ad331280fa93b836b7e2ca84d981e807cea3a1de1392`,
statut `PASS_LEAN_GENERAL_GH_INTEGER_ATTAINMENT` : 345 modules,
2 181 déclarations auditées, 19 nouvelles, cinq fraîchement recompilés,
340 objets et 554 entrées G031 conservés, 39 contrôles de génération,
neuf dépendances, 44,393 s rapportées. Ces compteurs proviennent du
JSON accepté. La revue n'a pas été un rejeu indépendant ; aucun bloquant
de portée ou de provenance n'a été relevé dans les scripts gelés.
