# Paramètres scalaires : portée compilée

Le module neuf `GeneralTensorScalarParameters.lean` dérive, pour m>0, T≥2 et 0<r<m, la positivité de

```text
N = m[(m−h)k(T−k) + h(k+1)(T−k−1)],
k = floor(Tr/m), h = Tr mod m.
```

Les soustractions de cette définition sont naturelles. La preuve traite k=0 séparément et couvre h=0 et k=T−1. Lean démontre ensuite l’identité réelle

```text
N = T²r(m−r) − h(m−h),
V = N/m² = T²(r/m)(1−r/m) − (h/m)(1−h/m) > 0,
g = Tr(m−r)/m² = T(r/m)(1−r/m) > 0.
```

Les paramètres c=g/V et g²/(2V) sont donc strictement positifs. Le calcul exact m=16,T=3,r=10 retrouve V=2, g=45/64, c=45/128 et g²/(2V)=2025/16384.

Il s’agit d’identités de paramètres et de signes. **Ce module ne démontre pas** que c est la limite de q(z−1), ni l’expansion du vrai minimum relaxé ou entier. Ces obligations FCL-073 restent distinctes. La conversion de h/m en la partie fractionnaire historique de Tr/m utilise l’identité de division déjà compilée ; aucune uniformité en T variable n’est ajoutée.

Essai final sans avertissement : `scalar_parameters_attempt_1791905314158168014_DegreeSix_GeneralTensorScalarParameters`, retour0,3.874s,timeout540s,threads2. SHA source/snapshot `741b1895f0e215705d5bf57b6cb4c83bbd2d396830c6b3791bbb4014c4aeafb5`, journal vide SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Les essais précédents, y compris l’erreur de réduction de définition et les avertissements de tactiques inutiles, sont conservés.
