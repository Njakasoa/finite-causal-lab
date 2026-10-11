# Tour 46 — région stationnaire rationnelle

Base `3f836bda8f157b0b4ce01e126cf3effc68bfdf0b`, propre au départ.
Propriété de ce dossier et de `proofs/middle_stationarity_region.md`.
Les lots jusqu'à 45 restent gelés. Python standard et `Fraction`, un
seul calcul actif, alarme au plus 540 s. Aucun nouveau sous-agent.

Contrat : T3, k1, huit populations entières strictement positives,
c=2 l−r>0, h=2 r−l>0, motif dur 1000/P10, support doux contenu dans
p10/A<B, x=w=X>max(z, u)>0, 0<λ=z/X<ν=u/X<1. Deux triangles,
s±1 ; haut/s− déjà exclu par MP45. Les conventions d'interface,
préparations et mémoires restent celles de RESEARCH_QUESTION.md.

## Domaine défini avant les calculs

Poser k=(p+q)/(3 q)∈(1/2, 1) et v=k/(1+k)=(p+q)/(p+4 q).
ST et MC imposent ν≥k(1−λ), donc ν>v lorsque λ<ν. Le domaine fermé
relaxé est le quadrilatère

    (λ, ν)=(0, k), (0, 1), (1, 1), (v, v).

À ν fixé, λ est dans [max(0, 1−ν/k), ν]. Une forme affine en λ est
déterminée par trois bords :

- λ=0, ν∈[k, 1] ;
- λ=ν, ν∈[v, 1] ;
- ν=k(1−λ), ν∈[v, k].

Les paramétrisations rationnelles Z∈[0, 1] sont

    bord 0 : λ=0, ν=[p+q+(2 q−p)Z]/(3 q),
    bord diagonal : λ=ν=[p+q+3 qZ]/(p+4 q),
    bord ST : λ=(p+q)(1−Z)/(p+4 q),
              ν=(p+q)[3 q+(p+q)Z]/[3 q(p+4 q)].

Les dénominateurs sont strictement positifs aux vrais profils. La
couverture est analytique, sans grille ni modification des domaines
de marges. Les trois domaines restants sont ceux du catalogue 39.

Première cible : Fθ=Θ−2αSτβ, qui doit être inférieur ou égal à zéro.
Ensuite seulement, selon le résultat : Fη=−ηnum, également inférieur
ou égal à zéro au vrai candidat. Les deux sont affines en λ. Aucun
inverse de Ψ, aucun polynôme critique C et aucune unicité LP42.

Root traite les rangées restantes ; Claude reçoit une mission distincte.
Un échec de représentation Bernstein sera conservé comme tel, sans
conclusion d'existence ou d'impossibilité.

## Résultat MS46 et commandes effectivement exécutées

`python3 experiments/round46_planar/probe_boundaries.py --target theta`
a défini puis testé les trois seuls bords motivés par ST. Résultat en
2, 777 s, conservé dans `boundary_theta.json` :

- bas/s− : 17 cartes communes aux trois bords, indices 5, 6, 7, 8 et 17 à 29 ;
- bas/s+ : aucune carte commune ;
- haut/s+ : 11 cartes communes, indices 7 à 17.

Les deux premières cartes bas/s− supplémentaires 9, 10 passent les bords 0
et ST mais échouent au bord diagonal. Aucune conclusion sur les racines.
Aucun essai η supplémentaire ni autre balayage n'est effectué ici.

`python3 experiments/round46_planar/build_certificate.py` construit le
certificat déterministe des 28 cartes choisies : 84 bords, 81 060 coefficients.
`python3 experiments/round46_planar/check_certificate.py` reconstruit la
forme depuis le modèle 40 et les substitutions explicites, sans importer
le modèle de comptes ni le constructeur. PASS final en 5, 664 s : 51 010
coefficients positifs, 30 050 nuls, 14 identités de bord, 7 812 tests de faces,
168 extrémités strictes et 20 mutations rejetées. Le renforcement explicite
des extrémités a justifié une seconde exécution, après le premier PASS
en 5, 652 s. Le certificat est `region_certificate.json` et le rapport
`verification.json`. Aucun contrôle supplémentaire n'est lancé ensuite.

La preuve est `proofs/middle_stationarity_region.md`. Dix cartes haut/s+
7 à 16 étendent les signes exploratoires 45 en imposant le bon domaine
ν≥k au bord λ=0. Les autres régions certifiées avaient déjà des signes
exploratoires favorables, sans contrôle indépendant dédié. Aucune phase
entière nouvelle, 36 cas signés toujours ouverts.

## Revue demandée de Claude 46

`python3 experiments/round46_planar/audit_claude.py` vérifie T0 seul :
328 identités génériques, dont les matrices libres, le polygone P et Q1/Q2
sur les quatre domaines. Le premier script comportait `1 / 2`, `s / 3`
et `-s / 3` ; sa sortie PASS n'était pas un contrôle exact et a été
rejetée. Source et sortie sont archivées dans `failures/`. Correction en
`Fraction` et contrôle du type de tous les coefficients : PASS en 9, 135 s.
Aucune des recherches T1 à T4 n'est déclenchée. La revue analytique
`claude_review.md` distingue les identités exécutées des conséquences
conditionnelles PSD/PD, de la monotonie non stricte et des coupes strictes.

Deux lectures de noms supposés ont échoué, code 2, sans donnée supposée :
`experiments/round44_claude/sol_review.md` et
`proofs/middle_reverse_obstruction.md`. Les vrais chemins ont été localisés
avec `rg --files` ; MR46 est `proofs/middle_reverse_region.md`.
La revue `reverse_review.md` est favorable après lecture de cette preuve
et du rapport root 6325 coefficients/dix mutations. Aucun calcul en doublon.

Le lanceur root `experiments/round46/reproduce.py` reproduit les quatre
contrôles scientifiques nouveaux dans un dossier temporaire. Sur instruction
root, aucun second replay local n'est effectué après les PASS ci-dessus.
Les suivis STATE/RQ/registre, l'inventaire global et le commit restent à root.
