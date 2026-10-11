Session du12octobre2026, Sol6.1Max, feuille constructive71. Propriété
exclusive experiments/round71_construct ; lecture README/STATE/RQ/AGENTS
et des rapports70 avant calcul. Aucun sous-agent supplémentaire, réseau,
installation ou Claude. Un seul calcul simultané dans cette feuille,
stdlib/Fraction ; alarm540s pour chaque pilote et chaque checker.

L'objectif était de transformer l'observation bornée70 « exposition
violée etθ<0 » en obstruction uniforme, ou de conserver un contre-exemple
relaxé exposé. La coordination réservait A≥2,k1/4 à la racine et la
reparamétrisation θ=qζ à la feuille analytique. Cette feuille traite
les combinaisons et certificats de signes pour A=1,k2/3.

Commandes historiques, chacune produisant une nouvelle archive :

```bash
python3 -B -m experiments.round71_construct.exposure_pilot --output experiments/round71_construct/exposure_pilot.json
python3 -B -m experiments.round71_construct.compatibility_pilot --output experiments/round71_construct/compatibility_pilot.json
python3 -B -m experiments.round71_construct.elimination_pilot --output experiments/round71_construct/elimination_pilot.json
python3 -B -m experiments.round71_construct.separator_candidates --output experiments/round71_construct/separator_candidates.json
python3 -B -m experiments.round71_construct.curate --output experiments/round71_construct/certificate.json
python3 -B -m experiments.round71_construct.check --output experiments/round71_construct/verification.json
```

Les journaux homonymes conservent les statuts et les paramètres exacts.
Les trois premiers pilotes durent respectivement0,677s,0,714s,2,593s.
La curation des trois témoins dure3,536s ; le premier checker canonique
PASS dure0,448s. Aucun échec de signe, intervalle LP ou ancienne sortie
n'est supprimé ni réécrit.

Les petits témoins définitifs sont (μ,ν)=(10000,1),(0,1),(0,7), sur les
trois boîtes du certificat. Ils remplacent le premier témoin LP k3
compliqué, conservé dans elimination_pilot.json. Ils ne proviennent
d'aucune optimisation flottante. Les choix et la correction de couverture
k2 sont détaillés dans audit.md.

Certificat canonique SHA256 :

    e5fd6d2654cef626e1b82eb303966409274cbe8121632baefde5353c3f6d3aba

Les deux textes finaux contre-relus portent les empreintes

    pure_line_integer_profile_reduction.md :
      660fc99494f7c9fd1b041c76872c089d51fe30415dc25513b0ddea3c99a3026b
    pure_line_last_card_obstruction.md :
      9cd06e6bf0381acd150e7e97397c4ba43f3e5786f25389b738f6c92c47c9a74f

Le rejeu terminal utilise exclusivement une sortie temporaire :

```bash
python3 -B -m experiments.round71_construct.check --output /tmp/round71_construct_terminal.json
```

terminal_reproduction.json conserve son résultat, sa durée et la comparaison
avec verification.json hors elapsed_seconds. Aucune archive ni aucun
journal de découverte n'est réécrit par cette reproduction. Le manifeste
final réunit les fichiers de la feuille et les dépendances scientifiques
gelées ; les six fichiers de suivi racine mutables en sont exclus. Le GEL
explicite favorable intervient après les replays canoniques et les
contre-revues favorables, sans annoncer de formalisation compilée ni
nouveauté historique.
