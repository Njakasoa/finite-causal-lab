# Revue consolidée de la boucle seize

10 octobre 2026, base317b5de. Relectures internes distinctes, preuves
analytiques et vérificateurs rationnels ; aucune compilation formelle,
expertise externe ou conclusion de priorité.

IG démontre la limite par classe arithmétique sans supposer les
concurrents connexes. Les profils sont finis par ES/EL, puis bornés
explicitement par L_B<=TI. La liste impose une graine, pas seulement
un réseau. La récupération entière couvre toute la classe ; les faces
singulières sont approchées par des points connexes. Les revues IV, VC
et integer_gap_limit_review documentent les constantes et les étapes.

CG donne la formule fermée f(1−f)/(2T²) sous m|Tr. La revue complète
par root, l’agent d’antériorité et l’agent de contre-exemples n’a identifié
aucun défaut. Les deux comptes par ligne, les totaux d’intersections,
l’alternance de parité, q0=D+1 et les fenêtres de colonnes sont vérifiés.
La récupération avec l’incrément B entier couvre tous q ; epsilon reste
fixé avant la limite. Voir commensurate_integer_gap_review.md.

Les contre-exemples aux extensions naïves sont conservés, notamment
27/640 au point uniforme contre 27/320 pour la vraie somme directe.
Les fautes du premier checker, repérées par altérations coordonnées,
sont décrites dans experiments/round16_counterexamples/RESULTS.md.
Après correction, 25 tests quadratiques passent en0,088s ; 28 tests
commensurables passent en0,228s. Les tests des graines altèrent aussi
les cellules en conservant les marges, pour vérifier les contraintes
de couches indépendamment. Les deux checkers ont été relus sans défaut
restant identifié ; ils ne chargent pas les constructeurs.

La reproduction round16 régénère toutes les archives dans des dossiers
temporaires, compare leurs octets et vérifie les manifestes hors durées.
Elle protège également la dépendance de parseurs partagée par les deux
checkers. La revue du runner n’a identifié aucun problème. Le premier
lancement indépendant a réussi en 0,102 s. La validation globale a ensuite
réussi : 309 tests en 49,493 s, toutes les reproductions exactes, durée
totale 119,033 s. Journal : `reports/round16_validation.log`.

L’audit compare Ginsburg–Spanier1966, Sagnol2011, Li–Qi–Yu2013,
Haus2015 et Bellini–Karaşan–Pınar2016. Le programme continu et certains
outils arithmétiques sont couverts ; l’identification entière n’est pas
couverte par les passages lus. Aucune absence générale d’antécédent
n’est affirmée. L’objectif majeur reste actif.

## Versions finales des preuves examinées

- `proofs/integer_gap_limit.md` : `129905ebefb16db3e833e334585b4e06d02089d831f98726e24cf64387240227`
- `proofs/integer_gap_variational_construction.md` : `661b67dc28c873e5e1c2c5a7ba6b490876a5003f5c344ab64877b558e3063974`
- `proofs/integer_gap_variational_counterexamples.md` : `92cd6a3740855aa4f692ebb57f9ba981f99441a34b618a13f5b3f6ba677c5b2b`
- `proofs/commensurate_integer_gap.md` : `06641b861d6ddc2ac6838ec8c8a0e9ae26d427e7f9bf1b00171efce9a1f53748`


Contrôle de forme final : `git diff --cached --check` a signalé quatre
lignes vides supplémentaires à la fin de `round16_commensurate/RESULTS.md`,
`round16_commensurate/build.py`, `commensurate_integer_gap.md` et
`integer_gap_variational_construction.md` (dans leurs répertoires respectifs).
Les octets de ces sources et preuves déjà empreintés ont été conservés.
Il ne s’agit pas d’un échec de test ou de reproduction. Le contrôle des
autres erreurs d’espacement exclut explicitement `blank-at-eof`.
