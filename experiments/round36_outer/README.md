# Lot36 outer — fermeture de HO

Base de85af7573048ce8b7cb2818cefe99ca4e7bf3ae.
Propriété : ce répertoire et `proofs/outer_hard_stationarity.md` seulement.
Python standard, fractions exactes ; aucun sous-agent, appel externe,
solveur flottant ou scan de classes.

HO ferme la branche couche1 dure1000, μ1≤1,ν>0,w>0, avec P2 faisable.
Le couplage invariant est entièrement paramétré par τ. Sa couche1
connectée assure l’inversibilité partout dans l’intervalle strict. Un
critère global nécessaire et suffisant combine l’unique potentiel Mτ⁻¹b,
les contrastes stricts et xy+zu=0. L’énergie est soit constante sans point
dur, soit strictement convexe ; un test exact de dérivée au bord exclut
alors toute la branche. Aucun autre support n’est couvert implicitement.

Reproduction séquentielle depuis la racine :

```sh
python3 -B experiments/round36_outer/reproduce.py
```

`build.py` construit un certificat universel de comptes, moments et coûts
réduits. `check.py` n’importe aucun autre fichier du dépôt : il reconstruit
les coûts CARRÉS complets, ajuste ses propres duals affines à partir des
colonnes tendues, puis compare leurs écarts aux données. Il certifie leur
positivité par Bernstein en z/x,u/x et coefficients de w/x>0. Il contrôle
aussi les marges affines, rangs, noyaux, connexion et trois faisceaux
abstraits à bord singulier, et rejette vingt mutations.

Les faisceaux singuliers ne sont pas des classes IG. Les cibles m13r5q39
et son miroir, calculées par root, ne sont pas recalculées ici.
`review_v_projection.md` contient une vérification analytique distincte
du système Woodbury de root et la preuve de positivité universelle de M4
rare/rare ; elle ne démontre pas la localisation globale sur V.

Chaque commande est limitée à580s, et un seul calcul enfant tourne à la
fois. Le manifeste exclut sa propre empreinte et les journaux de replay.
Les preuves analytiques restent distinctes des contrôles finis et des
certificats d’identités ; aucune formalisation compilée ni nouveauté
historique n’est annoncée.
