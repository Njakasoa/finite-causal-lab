# Une comparaison de compagnons hauts échoue sur un transport optimal

Statut : contre-exemple rationnel exact à une implication locale proposée,
contre-revue root favorable.
Il ne réfute pas H0∪H1 et ne donne pas un optimum énergétique. Conserver
le contrat IG/CP/PB de marginal_reductions.md.

## Implication examinée

Sur hard10,t>1, les compagnons durs du contraste AH ont étendueX, d'où
ΔAH,hard≥−X. Le singleton haut SH a compagnon0 lorsqu'il est marqué et
X ou2X lorsqu'il ne l'est pas, doncΔSH,hard≤−X. Les pentes hautes des
deux groupes sont les mêmes. Si l'on avait également
ΔAH,soft≥ΔSH,soft dans chaque transport optimal de ces supports, CO.1
donneraitw≤z, en contradiction avecw>X>z.

La seconde comparaison est fausse, y compris pour un profil CP et un
transport optimal strictement positif sur toutes les colonnes considérées.
Elle ne peut pas être ajoutée comme contrainte nécessaire aux certificats.

## Témoin exact

Prendre la carte114 et

    (l,r,a0,b0,s)=(8,15,1,11,−1), c=1,h=22,
    populations=(7,1,4,11 ;6,2,5,10),
    Q≡137(mod180), a=3/5, t=101/100, y/X=16/25,
    θ=1/15, φ=1/60.

Les deux congruences AR52 se réduisent àQ≡5(mod12) etQ≡2(mod45),
d'où la classe annoncée. L'exposition faible1<t≤1+a−a² est respectée,
de même que la borne CO nécessaire t≤143/120. Ces deux conditions ne
remplacent pas les équations CO complètes.

Les masses dures100,010,001,011 ;10,20,01 sont

    1/10, 7/5, 13/30, 1/15 ;4/15,1/15,2/3.

Les masses douces100,101,110 ;01,10,11,20 sont

    5/12, 4/3, 1/4 ;1/12,11/15,1/6,1/60.

Les quatorze masses sont strictement positives. Elles satisfont les six
marges de chaque couche, contrôlées aussi par les identités autonomes de
check.py. Elles se relèvent uniformément sur les cellules étiquetées du
profil ; le résultat n'utilise aucune collision de catégories absentes.

Pour l'exposition, travailler àX=1 et utiliser les six coordonnées des
colonnes de marges indiquées dans check.py. Le coût est le carré de la
somme des potentiels de la cellule. Les deux minorants linéaires sont

    λhard=(−194/625,−2,3,231/125,30201/10000,231/125),
    λsoft=(−674/625,574/625,87/25,35249/10000,327/125,327/125).

Le contrôleur vérifie λ·col≤coût sur les14orbites de chaque couche,
avec égalité exactement sur les sept colonnes prescrites. Les sept autres
slacks sont strictement positifs. La faisabilité et ces minorants prouvent
l'optimalité des deux transports au potentiel fixé. Une homothétie du
potentiel parX>0 et des minorants parX² conserve cette exposition ; on
peut satisfaire les seules bornes CO.2 en choisissantX petit. Cela ne
garantit aucune équation CO.1.

## Moyennes et défaut de stationnarité

En unités deX, les différences conditionnelles exactes sont

| Couche | AH | SH |
|---|---|---|
| dure | −57/88 | −6/5 |
| douce | −959/1760 | −3/8 |

Donc la comparaison dure tient, tandis que

    ΔAH,soft/X−ΔSH,soft/X=−299/1760<0.

La moyenne AH compte une occurrence haute par cube et deux occurrences
par ligne douce. Omettre cette multiplicité donnerait des moyennes fausses.
`counterexample.py` reconstruit ces comptes directement à partir de chaque
cellule ; il ne charge ni matrice de moments ni checker historique.

Pour ce couplage précis, CO.1 demanderait simultanément

    X*(17297/9900)=1, X*(181/75)=1.

Les deux coefficients utilisent les pentes hautes1/45 et44/45. Ils sont
distincts : aucun X ne rend ce couplage stationnaire. Cette constatation
porte sur les masses θ,φ affichées ; elle n'exclut pas toute la face en
faisant varier ses masses. Le témoin montre pourquoi une comparaison
couche par couche ne peut remplacer la stationnarité complète.

## Reproduction

```bash
python3 -B -m experiments.round69_analytic.counterexample --output /tmp/round69-counterexample.json
```

Sortie archivée : counterexample_verification.json. Le rejeu vérifie CP,
populations, quatorze masses positives, vingt-huit slacks, quatorze tensions,
moyennes conditionnelles et incompatibilité des deux équations d'échelle.
La recherche exploratoire antérieure est conservée dans companion_probe.py
et companion_diagnostic.json. Son absence de contre-exemple sur114+ ou115+
n'est pas une preuve, et n'est pas intégrée aux conclusions.
