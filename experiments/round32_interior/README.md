# Lot32 — clone intérieur prescrit

Une seule classe nouvelle : m32,T3,r20,q19, clone×4 de SA m8,r5,q19.
Preuve : `proofs/interior_corner_dilation.md`.

Depuis la racine :

```
python3 -B experiments/round32_interior/reproduce.py
```

Le certificat donne un vrai minimum GLOBAL via PB : E41/16,
C83025/16777216, potentiel unique p=(45/128)δ, tous contrastes égaux.
Le dual complet impose V à tous les couplages optimaux du profil canonique.
Une direction positive explicite prolonge le témoin pour s=4+3n,
m=8s,r=5s,q≡19mod45 : E41s/64, même C.

Le checker est indépendant du constructeur et du solveur, en Python
standard/Fraction. La découverte flottante et ses limites sont conservées.
Pas de seconde instance, pas de scan, pas de sous-agent, pas de commit.
