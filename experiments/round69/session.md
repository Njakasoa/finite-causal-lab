# Session69 — cartes114/115, marges et résultants

Basec4871dd2b21220b7008a4121cf281432542c630c,
branchecodex/first-milestone. Objectif majeur actif, sans percée majeure établie.
README.md,STATE.md,RESEARCH_QUESTION.md et les instructions ont été lus.
Les expériences utilisent Python standard etFraction ; chaque calcul est
borné paralarm540s, au plus4processus de calcul. Aucun push ni publication.

Root lance trois contre-revues Sol6.1Max distinctes : analytique/marges,
construction active et résultants, couverture/coefficient indépendant.
Aucun Astra. Les agents préexistants sont réutilisés pour les deux premiers.
Le troisième est un nouvel agent Sol6.1Max avec contexte minimal explicite.
Le dépôt openai/math, audité précédemment par LunaMax, n'est pas relancé.

## Pilotes et échecs conservés

Une première commande `python` échoue car l'interpréteur n'existe pas ;
les expériences sont ensuite exécutées avecpython3. Aucune sortie antérieure
n'est écrasée. Commandes réellement utilisées :

```bash
python3 -m experiments.round69.integer_gap_probe --max-cells 1 --output experiments/round69/pilot_integer_gaps_first_cells.json
python3 -B -m experiments.round69.integer_gap_probe --max-cells 1 --a-segments 4 --output experiments/round69/pilot_integer_gaps_four_a_segments.json
python3 -B -m experiments.round69.curate_below
python3 -B -m experiments.round69.check_below
python3 -B -m experiments.round69.check_marginal_identities
python3 -B -m experiments.round69.check_diagonal_resultant
```

Le pilote ajoute les nécessités entières c,h≥1 sous forme
2q−p−pq≥0 et2p−q−pq≥0, puis teste1ou4intervalles angulaires.
Les trois cellules initiales n'ont aucun multiplicateur constant admissible.
La subdivision teste12sous-intervalles : certains deviennent coefficientiellement
faisables, sans certificat strict complet sur les trois cellules. Les endpoints
de subdivision restent à vérifier lorsqu'un résultat intérieur est positif.
Aucune impossibilité générale n'est déduite de ces diagnostics.
Pourhard10,t>1, a=(1+τ)/2 et t=1+2τSv/(3q) imposent0<τ<1,0<v≤1.
Le pilote distingue la stricte positivité intérieure et les endpoints de
subdivision ; aucun résultat positif incomplet n'est promu.

## Résultats exacts

Les diagnostics68 horshard10,t>1 deviennent290témoins sur14contextes.
La cellule6 de114−,10,t<1 est fermée en sommant deux témoins non négatifs
à défauts complémentaires d’ancrage àτ=0. Le coefficient angulaire vaut alors0,
ce qui reste compatible avec la contradiction stationnaire.

RootPASS :1133550positions,936124coefficients positifs,1102faces exclues,
aucune exception arithmétique ; quatre mutations rejetées en57,262s.
L'agent indépendant reconstruit les marges/matrices localement, sans import
transitif du constructeur Bernstein historique, puis vérifie la couverture,
les coefficients et leurs inversions. Les290empreintes doivent concorder
avant gel racine.

La somme marginale hard10+hard001+2soft011=2s q exclut115−.
Sur l=r, CP/marges éliminent114+ et115+ ;114− force
l=r=3n+1,a0=n,b0=2n+1,n≥1. Cette famille est réellement CP et possède
des14masses strictement positives, mais son résultant vaut
(64/27)p^6Q avec35coefficients stricts sur[0,1/4]×[1/2,1], minimum1701/64.
Les deux constructions exactes donnent la même empreinte des35coefficients :
31ceb84b59bf46cb9cc8286c5b6f5387410a50b3ca9a05638fb824c558305ba5.
La contradiction n'inverse ni pente en t ni matrice énergétique.

Le balayage borné de l'agent conserve5050profils positifs,1720CP,
3440cas,97marginaux et aucun candidat stationnaire. Les97résultants
ont cinq coefficients stricts, retrouvés indépendamment. Aucune extension
aveugle de la borne12 n'a été lancée. Les quatre quotients généraux
E=36*C*(p+q)*Q sont exacts, leur signe uniforme reste ouvert.

L'agent analytique réfute la comparaison locale AH_soft≥SH_soft sur un
profilCP à14masses positives et deux transports optimaux. La tentative
a=1/2 échoue àCO ; la version a=3/5 respecte la borne, sans stationnarité.
Les duaux, marges, charges et différences rationnelles sont conservés.

## Claude et portée

Claude Opus5.5High est prévu pour l'approfondissement, timeout3600s demandé
par l'utilisateur. L'envoi du seul prompt68 reste soumis à la question précise
ouverte après rejet automatique. Aucun accord nouveau ni appel69 ; aucun
contenu supplémentaire envoyé. Le prompt68 et les archives≤68 sont préservés.
Ce blocage d'envoi n'empêche pas le progrès local et ne bloque pas l'objectif.

Restent114±/115+ asymétriques,hard10,t>1, puis42mixtes,158sans circuit,
populations absentes et raccord global. H0∪H1 ouvert, borne32 et degré maximal
certifié6 inchangés. Pas de formalisation compilée ni nouvel audit primaire
permettant une revendication historique. Les415tests historiques inchangés
ne sont pas relancés ; seuls les replays scientifiques nécessaires69 le sont.

## Précision rédactionnelle avant gel racine

La première version proofs/pure_line_asymmetric_reduction.md avait déjà été
empreintée par le constructeur au GEL. Elle est conservée intégralement.
La version canonique proofs/pure_line_asymmetric_reduction_final.md précise
que les faces des deux témoins sont sans ancrage àτ=0 à chaque endpointv ;
elle ne suppose pas leur nullité pour toutτ. C’est la seule différence.
La somme a3300coefficients tous strictement positifs. Les sections marginales,
CP etrésultant sont identiques etleurs contre-revues restent applicables.

## Gels favorables reçus

Les trois agents ont annoncéGEL explicitement avant lecture des manifestes.
Le certificat indépendant est terminal en75,348s avec290inversions,1268
évaluations,16878faces ancrées et concordance des290empreintes/1102faces.
Les agents n'ont plus de calcul actif. Le raccord final rejoue septcheckers
en sorties temporaires ; les logs gelés ne sont pas réécrits.
