# Contre-revue P01H49 — Sol6.1Max

**Avis favorable, sans correction scientifique requise.** Lecture intégrale
de`proofs/p01_high_obstruction.md`,`independent_model.py`,`check.py`,
`audit_margins.py` etdu modèle de comptes. Les rapports de coefficients,
identités,marges etgéométrie concordent avec le contrat. Cette revue ne
modifie aucune source oucertificat.

Le support p01/A<B haut est correctement distingué deCL41/A>B : cubes
110,101,011 etlignes20,01,11. Les six masses fermées du texte satisfont
les six marges ;le terme de ligne11 est−6+2α+4ρ+2αS+2ρS,etcelui de
ligne01 estson complément àαS. Le modèlecopié45 paramètreexplicitement
l'événementp01 etla phase8. Les deux signes utilisentαS=α−sp,ρS=ρ+sq,
ainsi quev0=6α+3ρ−2sp+sq−3 ;aucun signebas/s− n'estcodéen dur.

Le raccord sans inversion estcorrect. L'adjugée donne
D(X,Z)=3T(NX,NZ) etvnum=Dv/(3T),valable aussi pourD=0. Multiplier la
stationnarité complète parD/(3T) donneRy=θτNX,Ru=θτNZ,
Rw=−(θ+η)τNX. D'oùCν=2(NZ Ry−NX Ru)=0. SiD=0,lesnumérateurs et
résidus sontnuls ;aucun cas singulier n'estomis.

Les correcteurs sontexactement les signes physiques annoncés :

    Q11=NX(−Rw−v0τNX)=−τNX²(v0−θ−η),
    Q001=−NX(2αSτNX−Ry)=−τNX²(2αS−θ).

τ>0 etles deux masses dures sontnon négatives,doncQ11,Q001≤0 pourtout
signe deNX. Aucun contrôleNZ>0,PD oudivision parune masse n'estnécessaire.
Masses nulles,NX=0 etD=0 restentcouverts. La constanteκ estnon négative
sur chaque carte ;des constantes différentes selon les cartes sont
licites,puisque chaque inégalité de stationnarité estnécessaire partout.

La sélection couvre exactement les17cartes géométriques :s−[0,3,4,5,10]
parCν seul,s−[1,2,6,11,12]par3Q11/2,s−[7,8,9]par4Q001,
s+[0,1,2,3]par10Q001. Les domaines exacts ont13et4simplexes ;les phases
contenues sont7,8,9. Les sélections ne sautent donc aucune carte ouface.
ST etλ<ν donnentν>T/(p+4q)>1/3,cequi justifie l'intervalle utilisé.

La division parT estexacte etstrictement positive aux vraies tailles.
Le degré enν est6 pourCν etQ001,7pourQ11 ;la correction de l'assertion
degree7 universelle estconservée dansfailures/ etn'altère aucun coefficient.
Le nombre de bases estcohérent :5×47880+12×41895=742140. L'inverse
polynomiale etles17évaluations rationnelles contrôlent les deux échelles
positives. Les527faces paramétriques sonténumérées ;chaque face nulle
maximale imposep=0,q=0,2p=q ou2q=p,doncesthors contrat.

Les valeurs28/19 et11/8 portent surlesinégalités de coefficients de la
représentation(17,7) pourQ11 aux cartes7,8,9. Elles ne sontpas une preuve
d'absence de toutscalaire pourune positivité polynomiale abstraite. Le
contexte du texte conserve correctement cette portée de diagnostic ;la
preuve finale repose seulement surles certificats continus effectivement
vérifiés etsurles signes physiques des masses.

Le checker reconstruit les36identités depuis les comptes45,etcompare
chaque carte sélectionnée aux constructeurs40 distincts. Il n'importe
ni lemodèle40,ni reverse46. Pascaldirect,inverse,normalisations etfaces
sontreconstruits ;les10mutations modifient desdonnées scientifiques du
contrat sauvegardé. Les24identités supplémentaires deaudit_margins.py
contrôlent les six masses douces etles directions duresθ,η pourles deux
signes ;les rangéesy,u,w concordent donc aussi avec les comptes de cellules.

Reproductions non destructives de cette revue :

```bash
python3 experiments/round49_p01_high/audit_margins.py --output /tmp/p01h49_sol_margin_verification.json
python3 experiments/round49_p01_high/check_domains.py --output /tmp/p01h49_sol_domain_verification.json
```

PASS0,036s et2,700s :24identités de marges/directions,17simplexes,
132faces géométriques,195chaînes,4mutations. Le rapport complet du checker
indépendant aétéexaminé sans nouvelle exécution de ses166,115s :
742140coefficients,555474positifs,186666nuls,527faces,36identités,
17évaluations et10mutations. Aucune découverte flottante n'estutilisée.

Le résultat porte surle supportcontenu strictλ<ν. Les colonnes
supplémentaires àla collision complèteλ=ν restenthors contrat,comme
explicitement annoncé. Le complémentTP39 conserve cette restriction.
Aucune rationalité générale,priorité historique ouformalisation compilée
n'estdéduite de cette exclusion régionale.
