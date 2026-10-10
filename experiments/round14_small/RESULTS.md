# Reproduction des petits témoins rationnels

10 octobre 2026. Reproduction déterministe des choix déjà utilisés dans la preuve
globale, sans prétendre disposer d'une archive antérieure de leur découverte.
Tous les arrondis sont exacts, avec égalités à mi-distance vers l'entier pair.

108 essais conservés, dont 101 échecs.
Les échelles10,30,50,100,300,1000 précèdent un parcours indépendant des
échelles1..150, interrompu au premier succès. Tous les produits et masses
de blocs sont archivés, y compris pour les essais échoués.

| q | Première échelle gagnante | X,C,Y |
|---:|---:|---|
| 2 | 29 | 28,29,33 |
| 3 | 67 | 66,67,73 |

Les trois témoins q=1,2,3 de la preuve sont recalculés depuis les cellules
du calendrier u=0 ; toutes les fractions et multiplications croisées du
tableau sont vérifiées exactement. Les tests autonomes ne chargent pas ce constructeur.

SHA256 : `489c18cdf893c5b7d5dedb369f2e22dc4e33caa718b424e734a17b23cdc73039`.
Durée : 0.021223 s.

Reproduction dans un répertoire neuf :

```bash
python3 experiments/round14_small/derive.py --output-dir /tmp/finite-causal-round14-small
```
