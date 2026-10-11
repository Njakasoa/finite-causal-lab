# Session68 — stationnarité uniforme et cartes54/55

Base : bbcd97a5af2470184062a4ba95b036a8eebb8989, branchecodex/first-milestone.
Objectif majeur actif ; ce lot n'est pas une percée majeure extérieure.
Langue française, Python standard, fractions rationnelles,≤4processus de
calcul simultanés et plafond540s pour chaque expérience Python. Pas de push.

## Construction et revue

Root reconstruit r=M0V par différentiation de l'énergie scalaire. Sol6.1Max
reconstruit indépendamment les matrices catégorielles, les marges affines,
les14numérateurs et les covecteurs CO. Les22contextes signés54/55/114/115
concordent coefficient par coefficient. La revue a annoncé explicitement
GEL68 après PASS22contextes/308masses en9,891s ; son manifeste n'est lu
qu'ensuite. Aucun théorème d'alignement ou d'exclusion dans ce sous-lot seul.

Un second agent Sol6.1Max contrôle la couverture54/55 et reconstruit
transformations affines et coefficients Bernstein par une route combinatoire
indépendante, sans solveur ni constructeur historique Bernstein. Aucun Astra.

## Commandes et découvertes bornées

Les journaux JSON conservent tous les paramètres, cellules, multiplicateurs
et échecs. Les commandes ci-dessous reproduisent les paramètres archivés ;
les options `--output` explicitent aussi les chemins des pilotes qui avaient
utilisé le nom de sortie par défaut. `probe.py` refuse d'écraser un résultat
préexistant ; les sorties de découverte ne sont pas relancées à la clôture.

```bash
python3 -B -m experiments.round68.probe --indices 54 55 --max-cells 1 --output experiments/round68/pilot_54_55.json
python3 -B -m experiments.round68.probe --indices 114 115 --max-cells 1 --output experiments/round68/pilot_114_115.json
python3 -B -m experiments.round68.probe --indices 114 115 --family above10 --exact-co --max-cells 1 --output experiments/round68/pilot_exact_above10.json
python3 -B -m experiments.round68.probe --indices 54 55 --exact-co --max-cells 10000 --output experiments/round68/cover54_55_exact.json
python3 -B -m experiments.round68.probe --indices 114 --family exclude_above10 --exact-co --max-cells 10000 --output experiments/round68/cover114_below_exact.json
python3 -B -m experiments.round68.probe --indices 115 --family exclude_above10 --exact-co --max-cells 10000 --output experiments/round68/cover115_below_exact.json
python3 -B -m experiments.round68.probe --indices 114 115 --family above10 --exact-co --a-low-co --max-cells 1 --output experiments/round68/pilot_A_low_above10.json
python3 -B -m experiments.round68.curate
python3 -B -m experiments.round68.check
```

Les sorties initiales précèdent le déplacement de `sources` dans
`inequalities.py` ; aucune formule ni sortie historique n'est changée.
Les cellules54/55 sont toutes strictes40+5+1+20=66. Le checker racine
valide217800positions,174063positifs,268faces toutes physiquement exclues,
aucune exception arithmétique. Tous les d après les14masses sont nuls.

Le diagnostic114 horshard10,t>1 couvre175cellules en271,764s ;174 sont
strictes selon l'ancre simple utilisée. La cellule6 du contexte114−,10,t<1
garde des faces singleton non résolues par chaque témoin choisi séparément.
Ce n'est pas une contre-preuve. Pour115 horshard10,t>1,115cellules ont
des témoins stricts en156,019s. Ces diagnostics n'ont pas leur contre-audit
de certificat indépendant et ne clôturent pas114/115. Les pilotes hard10,
t>1 restent en échec pour114± et115+ ;115− passe sur son unique cellule.
Ajouter la moyenneAlow ne ferme pas les trois pilotes résistants.

## Claude et approbation

Le seul prompt préparé est experiments/round68_claude/prompt_prepared.md.
Modèle demandé : Claude Opus5.5High, délai3600s, sans outils ni documents
supplémentaires. Le lancement a été rejeté par le contrôle automatique :
l'autorisation générale d'utiliser Claude ne couvre pas, selon ce contrôle,
le nouveau contenu interne précis. Un accord explicite sur ce fichier a été
demandé ; aucun processus ni résultat Claude68 n'existe au jalon.
L'ancienne consigne sans limite n'est plus la préférence active.

Le prompt reste inchangé pendant la demande d'accord. Si l'accord arrive
après le gel68, le lanceur accepte `--output-directory` vers un nouveau
dossier de journaux pour préserver ces archives ; le fichier envoyé reste
exactement le prompt68 approuvé. Aucun envoi sans réponse affirmative.

## Limites et suite

Après validation finale de54/55, restent114/115 pures ligne,42mixtes,
158sans circuit, le raccord global et les populations absentes. H0∪H1
reste ouvert, borne32 et degré maximal certifié6 inchangés. Aucune
formalisation compilée ni nouveauté externe n'est annoncée.
