# Contrôles exacts des constantes et des faces singulières

10 octobre 2026, base317b5de. Un processus, bibliothèque standard Python,
fractions exactes ; limite590s, durée0,00393s. Commande :

```text
python3 experiments/round16_counterexamples/build.py
```

Trois contrôles principaux produisent les valeurs rationnelles9/320
(m2,T3, classes obstructives modulo3),1/128 (m2,T4) et1/81
(m3,T3,r1). Le dernier utilise le théorème variationnel général pour
transformer un optimum quadratique déconnecté en optimum asymptotique.
Le certificat n'est pas une preuve autonome des théorèmes analytiques.

Le cas m3 énumère les21 multisets de deux cellules supérieures parmi six.
Les normes carrées des profils valent2 pour12 configurations,4 pour3,
et6 pour6. Une graine q1 est vérifiée exactement. Les Laplaciens des
limites et leurs équations stationnaires sont recalculés en fractions.

Deux contrôles finis supplémentaires donnent une frontière binaire T4
compatible (Phi1/128) et une somme directe m4,T3 où Phi27/640 est
strictement inférieur à la vraie constante27/320. Un contrôle divergent
binaire T4 présente une direction de noyau avec pente linéaire1/8>0.
La note `proofs/integer_gap_variational_counterexamples.md` précise les
arguments analytiques et les limites de ces calculs.

Aucune recherche flottante ni grille de noyaux n'a été utilisée, aucun
échec de calcul observé. Les assertions du générateur ne remplacent pas
le vérificateur séparé. Les paramètres et empreintes sont dans
`manifest.json`. Empreinte SHA256 de `certificate.json` :

```text
33e936a4f889370d6b7381420e33f598d5bd9e7399906135698196ac49fc9b87
```

Aucune originalité, expertise externe ou formalisation compilée annoncée.


## Relecture du vérificateur et tests de régression

Le vérificateur indépendant `certificates/integer_gap_limits.py` a été
relu intégralement. Avant la validation finale, la relecture a identifié
les défauts suivants ; root les a corrigés sans modifier le générateur
ni les octets de ce certificat :

- des contrôles non objets ou des indices de motifs non scalaires pouvaient
  produire AttributeError/TypeError au lieu du rejet ValueError prévu ;
- un profil binaire T4 coordonné, avec tous les écarts hauts égaux à1/2,
  conservait norme, stationnarité et Phi, mais violait la somme de degrés
  hauts centrés. Cette somme est maintenant contrôlée ;
- le profil haut (7/10,-1/10,-3/10,-3/10), avec direction correspondante
  (-11/80,1/16,3/80,3/80), conservait aussi les identités quadratiques et
  Phi1/128. Il est hors du réseau des degrés GH demi-entiers. Le réseau
  de chaque classe binaire est maintenant contrôlé ;
- dans la somme directe, remplacer eta=(1,-1,0) par(3/7,5/7,-8/7)
  préservait norme4, stationnarité et Phi27/640 sans pouvoir réaliser la
  séquence entière annoncée. Ce contrôle impose désormais le réseau entier.

Ces constats proviennent de la relecture et de corruptions coordonnées,
pas d'une erreur du certificat conservé. Les25tests de
`tests/test_integer_gap_limits.py` passent après correction en0,088s.
Ils vérifient l'archive entière et les corruptions de géométrie, masses de
couches, profils, directions, signes, graines, couverture, types et portée.
La couverture exacte est5contrôles finis dont3principaux,1contrôle
divergent et21motifs supérieurs. Aucun résultat de validation globale du
dépôt n'est anticipé ici ; aucune preuve analytique générale n'est
remplacée par ces tests.
