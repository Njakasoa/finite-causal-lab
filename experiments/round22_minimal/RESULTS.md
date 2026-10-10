# Round22 — fermeture exacte d'une face au profil minimal

Ce lot établit le lemme MF et son critère conditionnel de rationalité dans
`proofs/minimal_profile_face.md`. Il ne prouve pas que tous les profils de
norme minimale possèdent un optimum sur la face de variance minimale.
Aucune nouveauté historique, portée majeure ou formalisation compilée n'est
annoncée ; le critère de circuits n'a pas fait l'objet d'un audit primaire propre.

Le cas m24,T12,r5,q≡74 modulo95 est fermé EXACTEMENT à profil fixé :

    min_(B∈P) E(B,delta)=min_(B∈F) E(B,delta)=22447514/22539019,
    N=1068/95, D_AC=12816/9025, V_min=71336/9025.

La vraie face a16orbites sur24 et dimension4. Ses quatre quadratiques de
circuit partagent la forme linéaire x0−x1−x3+x4. Imposer sa nullité permet de
résoudre un système KKT rationnel. Un témoin de13orbites atteint la borne ;
un témoin strictement intérieur aux16orbites a tous ses poids au moins2/5.
Le dual complet couvre les24orbites, donc tous les tenseurs de P, sans
restriction aux concurrents symétriques. Le coefficient opérationnel à CE
profil vaut101294406925/688278891631104 après IG et CP (graine à q644).
Il ne s'agit pas d'une constante globale démontrée sur les autres profils.

Le lemme général sépare trois étapes : annulation des circuits sur un
sous-espace rationnel, compatibilité d'un potentiel avec un primal de face,
puis dual sur toutes les orbites. La factorisation seule ne suffit pas.
Le critère de rationalité suppose qu'un optimum est intérieur à sa face et
qu'une base de circuits de cette face se factorise en formes linéaires sur Q.
Il couvre les Laplaciens singuliers, mais n'établit pas la rationalité générale
ni l'existence d'une constante irrationnelle.

## Certificat et reproduction

`closure_exact.json` est le certificat final. `closure.json` conserve le
prototype précédent, avant ajout du dual de variance et du témoin intérieur.
`closure_reproduced.json` reproduit le certificat final à l'octet près.
Le SHA256 du certificat final est
c9c9efd4280b4cb50b2458c54b6988f21d71e296d42df4f4e9ea703722e351b7.

Commandes exécutées depuis la racine, un seul calcul à la fois :

```bash
python3 -B experiments/round22_minimal/close_circuits.py experiments/round22_minimal/proper_extended.jsonl experiments/round22_minimal/closure_exact.json --limit 1
python3 -B experiments/round22_minimal/verify_closure.py experiments/round22_minimal/closure_exact.json
python3 -B experiments/round22_minimal/close_circuits.py experiments/round22_minimal/proper_extended.jsonl experiments/round22_minimal/closure_reproduced.json --limit 1
cmp experiments/round22_minimal/closure_exact.json experiments/round22_minimal/closure_reproduced.json
```

Le constructeur refuse les fichiers existants : reproduire vers un nouveau
chemin pour conserver ces archives. Construction0,058s ; vérification0,019s
lors du premier contrôle. Les durées exactes sont conservées dans les journaux.
Le vérificateur indépendant n'importe aucun constructeur, solveur ou optimiseur.
Il reconstruit les orbites, degrés, profils, dimensions et factorisations ;
il contrôle les primal/duaux en Fraction, y compris le cas singulier par une
solution explicite de Lx=delta. `audit.json` conserve le contrôle positif et
le rejet de huit altérations : énergie, potentiel, deux duaux, facteur,
orbit manquante, profil et face.

## Découverte bornée et échecs conservés

- `extreme_scan.jsonl` :60profils très asymétriques,60optimisations ; variance
  constante sur P, donc F=P. Aucune fuite. Version `extreme_search_v1.py`.
- `proper_scan.jsonl` :70profils avec au moins deux modes variables ; tous
  atteignent la borne scalaire. Version `extreme_search_v2.py`.
- `proper_extended.jsonl` :227profils examinés,30optimisations sur une face
  propre ; aucune fuite certifiée. Version actuelle `extreme_search.py`.
  Les30oracles complets et de face coïncident au dernier potentiel exact testé,
  mais leurs intervalles non nuls ne prouvent pas l'égalité des minima.

Les domaines de génération m<=24,T<=12 et les profils sélectionnés sont
bornés et ciblés sur l'asymétrie ; ils ne couvrent pas tous les profils de
ces paramètres, encore moins tous les noyaux du problème initial. Les poids
numériques servent à la découverte. Les certificats finaux utilisent seulement
Fraction. Aucun échec technique de solveur n'a été archivé dans les30cas.

Commandes de découverte, chaque processus avec alarme590s :

```bash
python3 -B experiments/round22_minimal/extreme_search_v1.py experiments/round22_minimal/extreme_scan.jsonl --max-m 20 --max-T 10 --case-limit 60
python3 -B experiments/round22_minimal/extreme_search_v2.py experiments/round22_minimal/proper_scan.jsonl --max-m 24 --max-T 12 --case-limit 70 --iterations 100
python3 -B experiments/round22_minimal/extreme_search.py experiments/round22_minimal/proper_extended.jsonl --max-m 24 --max-T 12 --case-limit 30 --iterations 100
python3 -B experiments/round22_minimal/factor_circuits.py experiments/round22_minimal/proper_extended.jsonl
```

Temps successifs4,610s,11,837s et23,672s ; journaux homonymes `.log`.
Aucun processus de calcul ne reste lancé. Les versions successives et les
archives sont conservées, ainsi que leurs empreintes dans `manifest.json`.

## Notes de session et revue complémentaire

La piste initiale cherchait une polarisation universelle à profil minimal.
L'asymétrie modale seule a d'abord produit des faces triviales, puis des faces
propres dont les résidus numériques n'ont fourni aucune fuite. L'analyse des
circuits a fermé un cas par une identité exacte ; aucun transport universel
n'a été obtenu et aucune impossibilité générale n'est inférée de cette recherche.

La lecture de `proofs/block_profile_reduction.md` n'a révélé aucune erreur :
convexité conjointe, équilibrage entier, conservation CP et translation par
P_deg sont cohérents. L'audit communiqué au parent confirme aussi la compression
PSD à≤4Tcatégories et≤4^Torbites après BR, avec charge Kdelta et traitement
d'image inclus. L'algébricité de degré borné par T découle de l'élimination
quantificateurs sous ces dimensions fixes ; l'audit des sources et la preuve
complète de cette conséquence restent dans le lot du parent.

Ce sous-agent n'a écrit que `proofs/minimal_profile_face.md` et
`experiments/round22_minimal/*`. README,STATE,registre et notes globales sont
laissés au parent. Pas de commit, push, publication, contact, paiement ou licence.
