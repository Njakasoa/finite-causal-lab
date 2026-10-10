# finite-causal-lab

Un laboratoire exact sur la simplification des processus finis sous expériences
adaptatives : erreurs garanties, mémoire persistante et composition.

**Premier jalon obtenu le 10 octobre 2026. Aucune nouveauté établie.**
Preuves analytiques relues dans cette session, expériences rationnelles et
vérificateur séparé ; aucune formalisation Lean compilée et aucune publication.

## Reproduire

Python **3.12+**, bibliothèque standard uniquement ; aucune installation nécessaire :

```bash
python3 reproduce.py
```

La commande lance les tests, régénère dans un dossier temporaire le certificat,
compare ses octets à l'archive puis exécute le vérificateur indépendant. Un seul
processus enfant à la fois, limite de 600 secondes par commande. Les données
archivées ne sont pas écrasées. Versions, empreintes et mesures se trouvent dans
`experiments/results/run.json` et `reports/validation.log`.

Commandes individuelles :

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m experiments.run --output /tmp/finite-causal-results
python3 certificates/verify.py /tmp/finite-causal-results/certificate.json
```

## Résultat scientifique

La source émet un bit équitable X, puis répond à chaque action binaire u par
« u=X ». Elle mémorise X dans **deux états**. Pour un seul simulateur Q à
**un état**, commun à toutes les politiques adaptatives, l'infimum d'erreur TV
sur le transcript de T tours vaut, pour T>=2,

\[
\varepsilon_T=\frac12-\left(1-2^{-1/T}\right)^T.
\]

L'horloge est externe ; Q n'a ni accès à ses anciennes sorties ni graine
persistante gratuite. Sur les réels, le minimum est atteint. Sur les rationnels,
c'est un infimum non atteint, approché par les modèles certifiés. Deux états
permettent une simulation exacte. Si Q doit conserver exactement la première
marginale uniforme, son erreur minimale reste 1/2.

À T=2, les paramètres rationnels `p=2/3, x=3/4, y=1/4` donnent **5/12 < 1/2** :
conserver les marginales était une restriction injustifiée dans la conjecture
initiale. L'optimum `sqrt(2)-1` est déjà couvert par
[Aaronson et al. (2013), Eq.(19)](https://arxiv.org/pdf/1307.3953v2) et
[Ganardi (2022), Th.3.3](https://group.paterek.info/assets/phd_ganardi.pdf),
après réduction à l'approximation d'une loi diagonale par un produit.
La généralisation en T est démontrée ici ; son antériorité multipartite reste
incomplètement auditée. Elle n'est pas annoncée comme découverte.

| Horizon T | Infimum, valeur indicative | Statut numérique |
|---|---:|---|
| 2 | 0,41421356… | encadrement rationnel exact |
| 3 | 0,49122000… | encadrement rationnel exact |
| 4 | 0,49935920… | encadrement rationnel exact |
| 5 | 0,49996365… | encadrement rationnel exact |
| 6 | 0,49999831… | encadrement rationnel exact |

La preuve générale traite **tous** les noyaux à un état. Les cinq calculs
finis vérifient les approximants et leurs encadrements ; ils ne prouvent pas,
à eux seuls, l'optimisation universelle. Voir [la preuve](proofs/memory_minimax.md).

## Contrôles et composition

- Le contrôle a→a, b→c, c→b avec C(a)=C(b)=0, C(c)=1 reproduit le minimax
  **1/2 au prochain pas**, lorsque le prédicteur ignore le label de préparation.
- Identité, renommage, lumping exact, perte de corrélations, états inaccessibles,
  histoires nulles, randomisation, initialisation et post-sélection sont testés.
- **14 cas certifiés**, dont une famille où un feedback de deux états fait
  passer l'erreur ouverte de `2^(1-T)` à 1. Une garantie ouverte n'est donc
  pas préservée par un adaptateur causal arbitraire.
- **256 paires** de tables terminales binaires dans un espace précisément
  défini sont énumérées : **32 gains adaptatifs**, ratio maximal 2. Aucune
  minimalité sur tous les processus stochastiques n'est affirmée.

Le calcul exact est une DP sur masses sous-normalisées. Le vérificateur
réénumère l'arbre d'expériences et les chemins cachés sans importer cette DP.
La [sémantique](proofs/semantics.md) justifie les politiques déterministes,
le couplage local/global et le petit calcul de transformations. Les
[bornes de feedback](proofs/adaptivity.md) comptent séparément la mémoire
du contrôleur, de l'adaptateur et de l'enregistreur final.

## Lire et poursuivre

- [Question et quantificateurs](RESEARCH_QUESTION.md)
- [Sources](literature/sources.md), [matrice](literature/comparison.md),
  [sélection des trois candidats](literature/candidates.md),
  [audit OpenAI au commit fixé](literature/openai_audit.md)
- [Registre des affirmations](reports/claims.json),
  [revue mathématique et des certificats](reports/review.md),
  [revue bibliographique](reports/literature_review.md)
- [Rapport du jalon](reports/milestone.md), [état reprenable](STATE.md)

Le dépôt local est isolé du Git parent et n'a aucun distant. Aucune licence
de diffusion n'a été ajoutée : décision réservée au propriétaire. Le patch
du premier commit est généré dans `reports/first-milestone.patch` (hors suivi Git).
