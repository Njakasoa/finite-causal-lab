# Audit primaire54 — borne uniforme de degré

11 octobre2026. Audit ciblé, aucune priorité historique établie.

## Prémisse directement utilisée

Nie–Ranestad, *Algebraic degree of polynomial optimization*,
[arXiv0802.1233v1](https://arxiv.org/pdf/0802.1233), proposition2.1,
théorème2.2 et corollaire2.5, pp5–8, lus directement. Le théorème donne
le nombre générique de points critiques ; la borne non générique indiquée
exige un système critique de dimension zéro. Pour un objectif quadratique
et a égalités quadratiques en k variables, la formule devient
2^a binom(k,a). Le manuscrit auteur
[version longue](https://mathweb.ucsd.edu/~njw/PUBLICPAPERS/polyoptdeg_siopt5.pdf)
confirme la restriction de dimension zéro dans son argument de perturbation.

DG54 n'invente pas ce comptage. Il justifie séparément le passage aux
minima dégénérés par une perturbation rationnelle unique du maximum de
quadratiques, une compacité uniforme des minimiseurs et la spécialisation
d'un annihilateur sur Q(epsilon). Le nombre32 est une substitution dans
la formule classique après la réduction IG à quatre variables. La borne64
intermédiaire gardait inutilement la variable d'épigraphe.

## Textes proches, portée de la lecture

Lindberg–Monin–Rose, *The algebraic degree of sparse polynomial optimization*,
[arXiv2308.07765](https://arxiv.org/abs/2308.07765), résumé primaire lu :
comptage des points critiques par volumes mixtes et géométrie torique.
Cela suggère des raffinements de degré liés à la sparsité. Aucun résultat
spécifique de ce texte n'est utilisé dans DG54 sans lecture de ses hypothèses.

Dressler et al., *Algebraic optimization of sequential decision problems*,
[arXiv2211.09439](https://arxiv.org/abs/2211.09439), résumé primaire lu :
optimisation de politiques stationnaires stochastiques de POMDP, récompense
à long terme et formulation quadratique sous observations déterministes.
Ce contrat diffère de l'encodeur/transducteur uniforme IG à horizon fini.
Le lien «décision séquentielle et degré algébrique» est donc déjà étudié ;
aucune nouveauté générale dans ce rapprochement n'est revendiquée.

Les deux PDF ont été ouverts comme pistes pour un audit plus profond.
Les détails non lus ne sont pas des prémisses. Requêtes : minimax quadratic
algebraic degree ; optimal design algebraic degree c-optimal ; polynomial
optimization degeneracy perturbation. Les résultats de moteur ne prouvent
pas l'absence d'antériorité. Aucune priorité spécifique ni portée majeure
externe n'est encore établie.
