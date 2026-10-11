# Revue finale CL40

Base39 `a5f0afc`, fichiers≤39 préservés. La propriété du lot est limitée
à ce dossier et `proofs/central_line_events.md`. Aucun contact, push,
nouvelle dépendance ou calcul délégué n'a été effectué par cet agent.

CL40.1–2 donnent une reconstruction symbolique générale des huit masses
dures, avec un dénominateur linéaire commun positif, et l'identité
`Pcrit=2NU Ry−2NX Rz`. Les16 modèles de ligne p10/p01 ont été reconstruits
par différences de paires, puis comparés exactement à la matrice gelée39 :
112identités polynomiales PASS et144reconstructions rationnelles PASS
(`model_verification_all.json`, 80.91secondes). Ces points rationnels sont
des profils formels de contrôle, pas des témoins CP ni la preuve de signe.

CL40.3 exclut la selle globale T3,k1 à huit catégories entières positives,
c,h>0, x=w>max(z,u)>0, u≤z, quand le couplage dur est contenu dans1000/P10
et le doux dans le support fermé p10/A>B. Les masses nulles et D=0 sont
autorisés. Les phases7,8,9 et leurs sous-supports sont couverts. Le
complément porte sur p01/1110. La collision u=z n'est couverte que si
la cellule supplémentaire de l'autre paire douce est nulle ; la collision
active complète reste ouverte.

La partition est analytique : ST/CO imposent λ>1/3, puis Pcrit>0 sur
(1/3,1/2) et NU−NX>0 sur[1/2,1). Aucun multiplicateur n'est utilisé dans
le certificat final. Les faces nulles maximales sont toutes sur p=0,q=0,
2p=q ou2q=p, exclues par tailles finies,c/h>0. L'adjugée traite D=0.

Les4 domaines contiennent36simplexes. Le certificat compte1508220
coefficients critiques (degrés17×6) et47520coefficients de gap (7×3),
soit1555740coefficients rationnels exacts, tous non négatifs. Les
normalisations, facteurs positifs, identités inverses Bernstein et
restrictions à toutes les31faces de chaque carte sont contrôlés.
Les tables sont régénérées en entier ; leurs empreintes compactes sont
archivées, sans échantillonnage de coefficients ni noyaux.

| Domaine | Construction | Contrôle indépendant | Mutations |
|---|---:|---:|---:|
| s−, bas | 32.89s | PASS33.07s | 12rejetées |
| s−, haut | 49.31s | PASS49.60s | 12rejetées |
| s+, bas | 8.05s | PASS8.00s | 12rejetées |
| s+, haut | 27.03s | PASS28.29s | 12rejetées |

Le checker reconstruit les polynômes avec le modèle extérieur gelé39,
indépendant du constructeur par paires40. Les mutations concernent
version, domaine, bandeλ, empreinte de domaine, facteur positif, carte
manquante/dupliquée, empreinte de coefficients, normalisation, degré et
face nulle non exclue. Elles réutilisent une unique reconstruction exacte.
Les quatre contrôles sont PASS, soit48mutations de certificats rejetées.

L'audit root indépendant couvre les4 domaines et36simplexes par sommets
exhaustifs et chaînes orientées (`round40/domain_verification.json`,
4mutations). Il reconstruit directement les47520coefficients du gap et
les mêmes faces nulles (`round40/line_gap_verification.json`). Root a relu
CL40.3 favorablement, y compris u=z sous support contenu et D=0. Le
comptage root par inclusion (`round40/coverage_after.json`) donne20cas
signés supplémentaires exclus par CL40 après les marges et TP39/EG40 ;
72cas signés restent ouverts dans la classification hors collision.

Échecs préservés : l'ancienne coupureλ≥1/3 seule laisse des coefficients
fixes négatifs ; les huit correcteurs constants de masses sur[1/3,1]
n'ont pas fourni de témoin, dans les deux orientations de Pcrit.
Aucun de ces échecs ne réfute un signe ou ne construit une selle.
La première commande avec `python` a échoué car cet exécutable est absent ;
toutes les expériences suivantes utilisent `python3`. La première
reconstruction non simplifiée de masses est conservée (96.20secondes).

`manifest.json` gèle l'inventaire et les dépendances
gelées39. `reproduce.py` rejoue soit le baseline, soit un seul domaine,
avec rapports dans un chemin externe fourni par `--report`, stdoutJSON,
et bornes590/570secondes. Les3mutations d'inventaire du baseline sont
rejetées, soit51mutations pour ce lot central.
Aucun replay intégral supplémentaire n'est lancé par cet agent ; root
assure l'intégration et la validation40 ciblée partitionnée, distincte
d'une revalidation intégrale de tous les lots historiques.

Statut : PASS, gel du manifeste effectué après les contrôles. Résultat limité à CL40.3 ; aucune
rationalité centrale générale, selle IG irrationnelle, priorité historique
ou formalisation compilée annoncée.
