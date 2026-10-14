# Modèle causal général — Sol Max — 14 octobre 2026

## Portée compilée

Trois fichiers neufs, sans modification de source préexistante :

- `GeneralCausalModel.lean` : 22 déclarations publiques de tête ; machine
  unique, préparation lue une fois, état comme seule mémoire persistante,
  horloge externe, action avant observation, préfixes récursifs, transcript,
  préparations mélangées, source idéale et politiques déterministes.
- `GeneralCausalExecution.lean` : 17 déclarations ; coefficient réel du
  préfixe constant, identité des sommes de chemins avant/arrière et pont
  `constant_transcript_probability` vers le suffixe de root. Aucun chemin
  caché n'est omis. `toThreeRound` et les deux égalités de lois transcript et
  préparation à T=3 sont prouvées par `rfl`.
- `GeneralCausalControlledCalendar.lean` : 19 déclarations ; une machine
  contrôlée commune à tous labels et toutes politiques. L'induction donne
  la domination ponctuelle de tout vrai transcript idéal par le produit
  de succès du calendrier, puis la borne TV pour toute politique adaptative
  randomisée. Ni support du calendrier ni injectivité de réponse ne sont
  requis pour cette borne supérieure.

Le modèle et le pont du mot constant admettent T=0. La construction contrôlée
demande explicitement T>0 pour son premier état calendaire. Ces résultats sont
des preuves Lean compilées de sommes finies réelles ; aucune découverte
numérique, grille, postulat de succès ou nouvelle affirmation d'antériorité
n'intervient.

## Compilations gelées

Commande commune, depuis le dépôt :

```
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_causal_horizon_20261014/compile.py DegreeSix.<Module> --tag model_sol
```

Le lanceur impose `lean -j2`, au plus 540 secondes et archive source, journal,
commande, durée, code retour et empreintes. Aucune source n'a changé pendant
sa compilation. Huit essais conservés : quatre échecs, une réussite avec deux
arguments simp inutiles, puis les trois réussites finales sans avertissement.

| Module | Essai final | Durée | SHA-256 source |
|---|---|---:|---|
| GeneralCausalModel | 1791933757627175939 | 2.969 s | b0900f7e3c35f365917aa61103c306be3b922c5850ebe1ca5b3ca27a28db17bc |
| GeneralCausalExecution | 1791933992809766086 | 3.921 s | 363f939f4bee7aeba859450239d3da5cbfc3351247e52b7cc84c7d6e8bd4106f |
| GeneralCausalControlledCalendar | 1791934340095768140 | 4.421 s | 5aedca39f696a6753766e5f05aa95d81b8e9d1b5f32be7c3b8c6c8885ae0f820 |

Les échecs documentent une simplification prématurée du noyau idéal, la
portée des commentaires Lean autour de `omit`, des noms `bind`/`pure`
ambigus après imports et l'ordre des sommes/conditions. Les corrections
spécifient les prédécesseurs sélectionnés et les lemmes de positivité ; elles
ne changent pas le contrat scientifique.

## Interfaces utiles à la synthèse

`prefixLaw M π i k hk` porte le joint histoire/état. `prefixTimes k hk`
est la liste chronologique canonique, reliée à `List.finRange T` au terminal.
`bind_advance_weight` expose exactement la probabilité de l'action à un
historique fixé multipliée par la somme des états prédécesseurs.

`controlled_prefix_domination` conserve la branche où la proposition fraîche
égale la préparation. Son état courant vaut `f k i` tant que k<T, puis le
seul état terminal choisi. D'autres propositions donnant la même observation
peuvent seulement augmenter la masse réelle, d'où l'absence d'hypothèse
d'injectivité dans ce résultat.

## Obligations séparées

La synthèse minimax générale, les identifications des constantes, la revue
indépendante et l'intégration au prochain certificat global restent sous
responsabilité de root/Luna. Le présent sous-lot ne modifie ni goal partagé,
ni registre, ni STATE, ni manuscrit. Aucun commit, push, contact, publication,
appel Claude ou nouvelle licence.

## Second jalon : identifications exactes D6/général

Deux fichiers supplémentaires créés à la demande de root et compilés :

- `GeneralCausalD6Bridge.lean` : 11 déclarations. `fromThreeRound` inverse
  exactement `toThreeRound`. La bijection porte sur toutes les machines,
  pas seulement une sous-famille calendaire. Les lois et erreurs, vrais
  supremums et vrais infimums opérationnels D6/général sont égaux pour
  chaque entier naturel q, q=0 inclus.
- `GeneralTensorD6Identification.lean` : 26 déclarations. La bijection
  `Fin 3 → Fin 16` vers le triple historique transporte chaque cellule
  sans quotient. Les domaines indépendants l3 sont égaux par `rfl` ;
  évaluations, suprema normiques signés, masses, marges, casts, domaines
  et minima entiers/relaxés sont exactement identifiés pour tous q.
  L'égalité à la référence scalaire historique conserve explicitement
  son seuil q≥6. Au même seuil, les masses finies sont exactement
  k=1, A=2q−10, B=14q+20 et les fonctions scalaires sont identiques sur
  tout z réel. La pente est celle déjà prouvée dans
  `scalar_parameters_d6`, et gamma=c²/32 conserve la normalisation D6.

| Module | Essai final | Durée | SHA-256 source |
|---|---|---:|---|
| GeneralCausalD6Bridge | 1791934519880573397 | 2.718 s | 002c17f33863784f4f013b538b158230adf7c7ead4829c58244c16b0ebc79cc3 |
| GeneralTensorD6Identification | 1791934912779180935 | 3.069 s | eae30bcd3141092ac6fb409663b9b007317a2dc6b522b995d80952d040952faa |

Total final : cinq modules, 95 déclarations publiques de tête, derniers
journaux tous vides. Treize essais archivés, dont cinq échecs et deux
réussites intermédiaires avec avertissements ensuite corrigés. Chaque
compilation dure moins de cinq secondes, sous le verrou commun et avec
deux threads. Les sources sont toutes inchangées pendant chaque essai.

Aucune égalité entre constantes de classes arithmétiques distinctes,
aucune minimalité de période et aucune nouveauté historique ne résultent
de ces identifications. La synthèse des limites opérationnelles et le
prochain certificat restent séparés de ce sous-lot. Tous les cinq fichiers
sources sont maintenant stables pour la revue indépendante et l'intégration.
