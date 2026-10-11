# Commandes42 — audit des supports bas

```bash
python3 -B experiments/round42/check_domains.py
python3 -B experiments/round42/check_determinant.py
```

Couverture nécessaire :4domaines,42simplexes,240faces,402chaînesorientées ;
4mutations rejetées. Déterminant :69300coefficients reconstruits depuis
le modèle39 et la conversion combinatoire directe ; facesnulles et
λ=0 contrôlés. D/(p+q)>0 sur[0,1), taillesfinies et c,h>0. Cela exclut
D=0 dans ces supports, mais pas la singularité deΨ4 ni les sellesglobales.

Claude42 : un seul appelOpus5.5High, effort high, plafond1800s ;
tâche mathématique autonome, aucun fichier joint. RevueSol6.1Max
enparallèle, auplus4processus de calcul, un calculroot àlafois.

```bash
python3 -B experiments/round42/lower_physical_combination.py --event zero
```

Essai complémentaire unique : Pcrit+κD d0(NU−NX), κ≥0.
Le premier lancement a échoué sur l’import de extreme_gap_cut ; chemin
du module40 ajouté, aucun fichier40 modifié. Le calcul exact est borné
à550s. Un échec ne réfute ni le signe terminal ni l’exclusion physique.

## Contrats, classes IG et réfutation exacte

```bash
python3 -B experiments/round42/check_contract.py
python3 -B experiments/round42/ig_profile_class.py --verify
python3 -B experiments/round42/ig_profile_class.py --profile 28 55 15 2 -1
python3 -B experiments/round42/check_p00_ig_endpoint.py --scale 10
python3 -B experiments/round42/check_p00_ig_endpoint.py --scale 1000
python3 -B experiments/round42/check_sign_counterexamples.py
python3 -B experiments/round42_claude/check_candidates.py
```

Le rapport n10 p00_ig_endpoint.json est issu de la première invocation
ad hoc, avant extraction du script paramétré ; il conserve son format
initial. n1000 est produit par le script. Le checker final indépendant39
vérifie les deux profils, leurs calendriers et deux valeurs deλ.

## Tentatives négatives conservées

```bash
python3 -B experiments/round42/multiplier_zero_faces.py
python3 -B experiments/round42/lower_hweighted_combination.py --event zero
python3 -B experiments/round42/lower_gap_tail.py --event zero
python3 -B experiments/round42/lower_gap_tail.py --event p00
python3 -B experiments/round42/lower_theta_bound.py --event zero
```

Constante et pondérationh : une carteπ0sur8certifiée ; gap de queue :
7cartes sur42 ; borne de masseπ0 : une sur8. Ces chiffres caractérisent
les représentations tentées, pas une classification des points physiques.
La conjecture de signe est réfutée par des valeurs exactes séparées.
Tous les calculs sont bornés individuellement sous600s. Le seul appel
Claude dispose de1800s suivant l’instruction de l’utilisateur.

## Dernière piste motivée : passage du gap par zéro

```bash
python3 -B experiments/round42/lower_boundary_energy.py --event zero
```

Poser G=NU−NX, S=K00+2K01+K11, ds=d0+d1,
L=2ds′S−dsS′. Quatre identités génériques sont contrôlées pour s± :
NS=Dds²+G² et C S²=D²ds L+2GG′DS−G²(DS)′.
Une positivité de dsL à G=0, combinée à C(1)<0⇒G(1)>0,
pourrait exploiter l’unicité de la racine. Ces deux implications restent
à prouver. La tentative suffisante L>0 sur tout[1/2,1) ne se certifie
que sur une carteπ0sur8 ; ds etS sont certifiés sur8sur8. Aucun
nouvel essai p00 aveugle n’est lancé. Ce résultat ne ferme aucune selle.
