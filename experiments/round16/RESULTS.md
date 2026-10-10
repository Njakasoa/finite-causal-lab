# Coefficients exacts de l’écart entier : limite générale et formule fermée

10 octobre 2026, quinzième jalon local, boucle seize.

[IG](../../proofs/integer_gap_limit.md) établit une limite de
q³(M_q−lambda_q) dans chaque classe d’une période explicite, pour tout
m,T,r fixé. Elle minimise une énergie de Laplacien sur une liste finie
de profils entiers réellement réalisables et un polytope de degrés.
La valeur est positive dans chaque classe obstructive et nulle dans
les classes d’atteinte de GH. Les limites déconnectées sont incluses
par minoration et régularisation, sans supposer une égalité locale fausse.

[CG](../../proofs/commensurate_integer_gap.md) calcule cette constante
pour toute la famille m|Tr : k=Tr/m, f={k(T−k−1)/T},

    q³(M_q−lambda_q) → f(1−f)/(2T²).

La limite porte sur TOUS q. Si f=0, GH est exactement atteint dès le
régime stabilisé q>k(T−k−1)/T. Sinon, en notant C la constante, le
déficit relatif de succès est équivalent à TC/q⁴, et le déficit absolu
à TC/q^(T+4). Les noyaux sont optimisés ; aucune précision équivalente
n’est automatiquement attribuée à des poids rationnels arbitraires.

Le contrat conserve UN encodeur et UN transducteur communs à toutes
préparations et politiques adaptatives, action avant observation,
interface modulaire i+u, m états persistants et temps externe. Aucun
registre ou aléa persistant extérieur n’est fourni.

## Contrôles finis indépendants

| Contrôle | Résultat |
|---|---:|
| Énergies quadratiques finies | 5 |
| Direction de noyau à pente positive | 1 |
| Multisets supérieurs m3,T3,r1 exhaustifs | 21 |
| Constantes principales recalculées | 9/320, 1/128, 1/81 |
| Constructions commensurables | 20 |
| Cellules dominantes | 103 |
| Cellules des graines | 170 |
| Sommets des constructions | 556 |
| Branches f0 / M impair / M pair tau pair / M pair tau impair | 3 / 8 / 3 / 6 |
| Nouveaux tests ciblés | 25 + 28 PASS |

Les [contrôles quadratiques](../round16_counterexamples/RESULTS.md)
conservent trois obstructions : énergie infinie malgré un profil borné ;
vraie constante 27/320 contre énergie locale 27/640 sur une somme
directe ; profil appartenant au bon réseau mais irréalisable. Les
altérations coordonnées ont aussi révélé des omissions du premier
checker : sommes de groupes, réseaux entiers et types non scalaires.
Ces défauts ont été corrigés et leurs régressions sont conservées.

Les [constructions commensurables](../round16_commensurate/RESULTS.md)
comptent simultanément les indices hauts et les sommets marqués, corrigent
la parité et réalisent exactement les degrés des deux couches. Le
vérificateur recalcule les graines, marges et L_B delta=T delta. Les
deux vérificateurs ne chargent aucun constructeur ni src ; ils partagent
uniquement les validateurs JSON, fractions et cellules.

Une graine A0 et son incrément entier B ne sont pas annoncés optimaux
asymptotiquement sans régularisation. Les preuves universelles et les
identités finies restent deux niveaux distincts de garantie.

## Reproduction et provenance

```bash
python3 -B -m experiments.round16.reproduce
python3 -B reproduce.py
```

Le premier lancement a utilisé `--report experiments/round16/reproduction.json`,
qui refuse l’écrasement. Il a réussi en 0,102 secondes. Les trois
certificats/archives d’échecs régénérés ont des octets identiques ; les
manifestes ne diffèrent que par les durées. Sept sources et quatorze
archives sont protégées par SHA256. Un seul calcul à la fois, limite
590 secondes par reproduction, Python3.12.3 standard, aucune recherche
flottante ni graine aléatoire.

Certificat quadratique :
`33e936a4f889370d6b7381420e33f598d5bd9e7399906135698196ac49fc9b87`.
Certificat commensurable :
`30ce063239e46a9b7b071499f9ccb48c588e821304da0ae9f8ba31080c545d10`.

L’[audit primaire](../../literature/round16.md) attribue la c-optimalité
contrainte, la périodicité de faisabilité et l’équilibrage scalaire aux
textes connus. Aucun passage couvrant les identifications IG/CG n’a été
trouvé dans ce corpus borné ; cela n’établit ni nouveauté ni percée majeure.
Plusieurs relectures internes, aucune formalisation compilée ni expertise
externe. La validation globale a réussi : **309 tests en 49,493 secondes**,
puis toutes les reproductions exactes, pour **119,033 secondes** au total.
Journal : `reports/round16_validation.log`.
