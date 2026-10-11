# Tour47 — profils exacts dans la région encore ouverte

Les quatre diagnostics utilisent les équations physiques gelées39, l'isolation
Sturm exacte et la reconstruction CRT42. Ils ne remplacent pas une preuve sur
le simplexe. Commandes exécutées depuis la racine, Python3 standard :

```
python3 -B experiments/round47/profile_probe.py
python3 -B experiments/round47/profile_probe.py --profile 31 32 7 23 1 --output experiments/round47/profile_n10.json
python3 -B experiments/round47/profile_probe.py --profile 301 302 97 203 1 --output experiments/round47/profile_n100.json
python3 -B experiments/round47/profile_probe.py --profile 3001 3002 997 2003 1 --output experiments/round47/profile_n1000.json
```

Chaque profil est dans l'intérieur du simplexe1 bas/s+ et possède une classe
IG réalisée. Chacun donne zéro racine du polynôme critique dans(0,1).
Cela exclut seulement ces quatre profils sous le contrat de branche ; aucune
rationalité générale, aucune nouveauté historique n'est affirmée.

## Motivation arithmétique de la famille

Pour n pair≥10, poser(l,r,a,b,s)=(3n+1,3n+2,n−3,2n+3,+1).
Toutes les huit populations sont positives, c=3n>0 et h=3n+3>0.
Sur les sommets[0,1,2,4,5] du domaine39, les cinq poids barycentriques
ont le dénominateur L=(3n+1)(3n+2) et les numérateurs

    7n−2, 15n, 14n+28, 18n+18, 9n²−45n−42.

Ils somment àL et sont strictement positifs pour n≥10. Leur combinaison
reconstruit exactement(α,ρ,p,q)=(a/l,b/r,1/l,1/r). La famille tend vers
V5=(1/3,2/3,0,0), une direction non représentée dans les anciens profils44.

Un calendrier IG explicite est Q=(45n+24)/2. Pour A=cQ−r, les identités

    2A−(3a−1)=3l(15n+2),
    A−(3b+1)=3r(15n−4)/2

montrent que frac(2A/(3l))=(3a−1)/(3l) et
frac(A/(3r))=(3b+1)/(3r), toutes deux dans(0,1). La parité de n rend les
quotients entiers. La famille est donc arithmétiquement réalisée ; cela ne
prouve ni stationnarité ni optimalité. Seuls n=10,100,1000 ont été soumis au
diagnostic critique ci-dessus. Aucun signe critique universel en n n'est établi.

## Couverture conditionnelle

Le catalogue45 contient seulement deux cas signés encore ouverts dont les
supports sont contenus dans cette branche et son complément :
(1000,A<B,low,6,+1) et(1110,A<B,high,6,−1).
Une fermeture complète ferait donc passer36 à34, et non32. Ce changement
reste conditionnel à une preuve ; aucun statut du catalogue n'est modifié.

Incident d'environnement conservé : le premier appel de calcul de couverture
utilisait `python`, absent (code127) ; repris avec `python3`, sans changement
scientifique ni transmission externe.
