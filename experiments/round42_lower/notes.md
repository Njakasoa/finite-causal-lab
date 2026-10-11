# Tour 42 — supports inférieurs π0/p00

Base lue : `8126c3c`, propre. Propriété exclusive de ce dossier et de
`proofs/lower_support_obstruction.md` ; les lots ≤41 restent gelés.
README, STATE et RESEARCH_QUESTION ont été relus avant le travail.

Objectif : vérifier exhaustivement si les coefficients négatifs de
Pcrit sont limités à l'indice terminal lambda=1, puis rechercher une
factorisation ou un certificat séparé du polynôme Pcrit(1). Les quatre
relaxations nécessaires ont 4+4 cartes pour π0 et 20+14 pour p00.
Une découverte de signe sur 780 profils entiers reste un diagnostic.

Tous les résultats seront distingués : preuve analytique, reconstruction
exacte et tentatives échouées. Aucun argument de grille, flottant ou
inversibilité implicite ne sera admis. Les sous-supports, populations,
stricte positivité et D=0 doivent être traités explicitement.

Contraintes : Python standard/Fraction ; un calcul actif à la fois ;
alarme au plus 540 secondes par expérience ; aucun sous-agent.

## Commandes initiales

- Lecture de `AGENTS.md`, `README.md`, `STATE.md`,
  `RESEARCH_QUESTION.md` ; `git status --short` vide et HEAD `8126c3c`.

## Reconstruction, échecs et changement de piste

Toutes les commandes suivantes sont locales, Python standard/Fraction,
un seul calcul actif chez cet agent, alarme530s. Les rapports conservent
paramètres, coefficients négatifs, empreintes et bornes rationnelles.

```bash
python3 experiments/round42_lower/endpoint_inspect.py
python3 experiments/round42_lower/critical_indices.py
python3 experiments/round42_lower/endpoint_subdivision.py --event zero --max-depth 8 --max-nodes 128
python3 experiments/round42_lower/integer_perturbation.py
python3 experiments/round42_lower/lower_interval_probe.py
python3 experiments/round42_lower/residual_bound_probe.py
python3 experiments/round42_lower/build.py --all
python3 experiments/round42_lower/upper_endpoint_probe.py --upgrade
python3 experiments/round42_lower/check.py --all
```

Inspection terminale : π0 possède le facteur exact(1−αS)², mais cela
ne suffit pas au signe. La subdivision ciblée trouve une vraie valeur
négative de C(1) sur chacun des8simplexesπ0, surc=0. Ce résultat réfute
le signe terminal sur la relaxation fermée ; il ne donne alors aucun
profil physique àc>0. Les1559coefficients négatifs du certificat
complet sont tous jλ=6 ; aucune tranche intérieure négative.

La perturbation fixée(28k,56k−1,15k,2k,−1), k=1,2,4, puis trois
contrôles s=+1 issus du second témoin, donne six profils entiers dans
les domaines nécessaires, C(0)>0>C(1), chacun avec une seule racine
Sturm intérieure. Les cinq résidus reconstruits s'annulent exactement
à ces racines, maisν>1 et quatre masses dures sont négatives. Le
profil(28,55,15,2,−1) est une vraie classeIG, Q≡1380mod2310 ; les
contrôles s=+1 sont exclus IG par parité. Aucun scan de noyaux.

Root a ajouté indépendamment un contre-exemple p00 issu de la famille
Claude, puis vérifié exactement les deux signes C<0 àλ<1 et leurs
classes calendriers. La conjecture forte de signe est donc réfutée
sur chacun des deux domaines nécessaires IG, sans selle admissible.

Partition motivée : C>0 sur[0,1/2] passe sur42cartes. Le premier
rapport contrôlait l'intérieur et le bord inférieur seulement ; cette
limite a été signalée avant gel. `upper_endpoint_probe.py` ajoute
explicitement la substitutionλ=1/2, l'inverse Bernstein et toutes les
faces nulles. Le constructeur final et le checker incluent ce bord.

Les deux essais complémentaires Rz−2ρδ et Rz−2αSδ sur[1/2,1] ne
possèdent pas la représentation Bernstein positive tentée, sur aucune
des42cartes. La validité de ces obstructions suffisantes est analytique,
mais les essais échoués ne prouvent ni signe négatif ni existence de
racine admissible. Aucune répétition à paramètres identiques.

Le constructeur complet a pris212,932s, hors audit terminal distinct.
Le checker indépendant réutilise une reconstruction par domaine pour
24mutations, sans reconstruire le modèle pour chaque mutation. Après
ce contrôle, seuls prose et inventaire pourront changer avant le gel.

Le premier `check.py --all` a rejeté la sérialisation des couples de
coefficients négatifs : tuples en mémoire, listes après décodage JSON.
`serialization_failure.json` conserve l'échec. Le helper est corrigé
pour produire des listes dès l'origine ; les coefficients et les
fichiers certificats existants restent identiques. Le contrôle complet
est relancé après cette correction de conteneur.

Contrôle final indépendant PASS en215,976s : domainesπ0s−22,703s,
π0s+10,948s,p00s−120,412s,p00s+61,906s. Tous les coefficients, les
deux inverses, les faces nulles, la tranche j=0 et les deux extrémités
du demi-intervalle sont reconstruits depuis
le modèle39 ;96mutations rejetées. Le constructeur et les certificats
emploient le modèle40. Après ce résultat, aucune modification scientifique
n'est apportée : seulement la présente documentation et le manifeste.

## Portée du jalon

LP42 donne une racine critique éventuelle unique, simple, nécessairement
λ>1/2 et C(1)<0 ; LD42 ferme D=0 sur ces supports. Les autres masses,
la dominance et les conditions duales à cette racine restent à traiter.
Pas de nouvelle exclusion de support ni de rationalité générale.
