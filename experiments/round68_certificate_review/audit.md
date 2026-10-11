# Contre-audit68 du certificat54±/55± — favorable et gelé

Le contrôle final exact passe en21,881s sur le certificat exporté
`experiments/round68/certificate.json`. Les66cellules ont217800positions de
coefficients Bernstein, dont174063strictement positives et43737nulles.
Les66empreintes rationnelles concordent avec celles du contrôle racine ;
`comparison.json` conserve ce raccord séparément. Le checker scientifique
par défaut ne lit aucun rapport de vérification racine.

| Cas | Sommets | Facettes | Simplexes | Coefficients positifs | Faces exclues |
|---|---:|---:|---:|---:|---:|
|54−|24|12|40|109279|128|
|54+|9|7|5|10689|46|
|55−|5|5|1|1677|14|
|55+|16|9|20|52418|80|

Les268faces sans ancre sont toutes physiquement vides : p, q, 2p−q ou
2q−p est identiquement nul. Les3824autres faces ont une ancre positive
explicite. Aucune exception de profil non entier ou nonCP n'est utilisée.

## Contrat et quantificateurs

Le résultat concerne IG/CP/PB àT=3, huit populations entières positives,
hard1000 strict et exactement une paire dure utilisable, avec les sept
colonnes douces54/55 tendues pour un même dual. Il porte sur les couplages
limites ; aucun optimum de noyau à taille finie n'est déduit. Fixer m,r,T
et la classe CP avant la limite enq_IG. Le q du checker vaut1/r.

L'interface conserve UN encodeur/transducteur pour TOUTES les préparations
et politiques adaptatives : action avant observation, label initial reçu
par le seul encodeur, m états persistants avant et après émission, horloge
externe, aucune graine persistante extérieure gratuite. Les mémoires du
contrôleur et de l'enregistreur ne sont pas compressées dans ces m états.
Aucune convention causale n'est modifiée par cette obstruction algébrique.
Les références de travail README.md, STATE.md, RESEARCH_QUESTION.md et
AGENTS.md ont été consultées ; les fichiers de suivi restent hors gel.

Les quatre coordonnées de profil sont exactement(α,ρ,p,q), avecp=1/l,
q=1/r, αS=α−sp etρS=ρ+sq. Les variables restantes sonta=z/X=u/X et
 t=w/X. Ni un scan de profils ni une grille de noyaux ne remplacent les
quantificateurs universels ci-dessous.

## Domaine nécessaire et relecture de la preuve

La contrelecture de `proofs/pure_line_54_55_obstruction.md` est favorable.
Les cubes doux54/55 donnent t≤η≤1, avecη=εh+Lh*t+a(1−a). Il ne reste
avant CO que hard00,t≤a(1−a), et hard01,t≤1−a+a². Les autres contextes
ontη>1. Les hypothèses sur les sept colonnes tendues sont ici essentielles.

La borne historique CO donnea≥1/2 etX,w≤1/2. Pour le singleton haut,
les compagnons durs hard00/01 ont étendueX ; les doux ont étendue(1−a)X.
Avecβ1=(2q−p)/(3p)>0, β2=2(2p−q)/(3p)>0 etβ1+β2=1,

    1≤X[2t+β1+β2(1−a)]≤[2t+1−β2*a]/2.

Ainsi t≥1/2+β2*a/2>1/2, tandis que hard00 demanderaitt≤1/4. Ce contexte
est exclu, masses nulles comprises. Le contexte restant hard01 a

    V=(1,t−a²,a,a,t), 1/2≤a<1, 1/2≤t≤1−a+a².

Le stricta<1 vient deX>z=u ;a=1/2 et les deux endpoints en t sont conservés
dans la sur-couverture. Aucune égalitét=a² n'est utilisée. Le t=1 interdit
par une seconde paire dure ne peut intervenir dans cet intervalle poura<1.

La largeur1/2−a+a²=(a−1/2)²+1/4 est strictement positive. La substitution
exacte utilisée par le checker est

    a=(1+τ)/2, 0≤τ<1,
    t=1/2+(1+τ²)v/4, 0≤v≤1.

Elle couvre tout le domaine nécessaire et introduit seulement des
constantes rationnelles, aucun dénominateur de signe indéterminé.

## Reconstruction locale et dénominateurs

`algebra.py` reconstruit localement les masses fermées, les colonnes de
marges et les produits catégoriels. Il réutilise seulement la représentation
historique Poly ; aucun modèle historique ou constructeur Bernstein n'est
importé. Les masses fermées satisfont les six marges de chaque couche et
leurs directions satisfont les six équations homogènes. Les matrices
d'incidence ont chacune rang6 avec sept colonnes : les familles affichées
contiennent donc toutes les masses possibles du support fixé.

Les deux paramètres sont les masses réellesθ=hard cube011 etφ=soft ligne20,
avec leurs ancres de base nulles et directions+1. Le support et la direction
douce concordent avec l'archive SC51. Les vingt polynômes A,B,Nh,Ns,radial,
angular et les14numérateurs de masses concordent, par leurs empreintes,
avec les quatre reconstructions signées explicitement GEL68 de l'autre
agent. Aucun rapport mutable n'est lu pour ce contrôle : les quatre
empreintes gelées sont inscrites dans `algebra.py`.

Avec S=p+q, H=3S(2q−p)>0 etJ=3S(2p−q)>0,

    Dh V=H(a²,−1,−a,−a,1), Ds V=J(0,0,−a,a,0).

Les trois tangentesV,Va,Vt annulent ces directions. Le covecteurVt donne
C=cw+cy=p(1−ρS)(3ρ+sq)>0 etR=rw+ry. Pour s−, les populations imposent
ρ≥2q, donc3ρ−q≥5q>0 ; pour s+, ce facteur est positif immédiatement.
L'équationXR=3SC imposeR>0 etX=3SC/R. Les deux masses ont dénominateurs
HC et2aJC strictement positifs. Aucune matrice énergétique n'est inversée.

La combinaison évaluée sur chaque cellule est

    P=ε*angular+k*radial−Σ di Ni, ε∈{−1,+1}, di≥0.

Les deux compatibilités s'annulent au point stationnaire et les14numérateurs
Ni sont non négatifs, masses nulles comprises. AlorsP≤0. Le certificat
prouve au contraireP>0 sur tout profil physique de cette cellule. Les sept
multiplicateurs après les14masses sont tous exactement nuls dans les66
témoins ; les nouvelles bornes conditionnelles CO ne sont pas nécessaires
à cette contradiction. CO sert à la réduction du domaine précédente.
La singularité éventuelle de la matrice énergétique ne modifie aucun pas.

## Couverture géométrique exacte

Les contraintes de profils sont reconstruites depuis les masses locales,
par élimination exacte du seul paramètre libre de chaque couche : chaque
borne inférieure doit être au plus chaque borne supérieure, et les masses
de direction nulle restent non négatives. Les huit contraintes nécessaires
de populations etp,q,2p−q,2q−p≥0 sont ajoutées explicitement.

L'auditeur géométrique GEL64, également employé au jalon67, reçoit ces lignes
indépendantes. Il réénumère tous les sommets des deux systèmes, vérifie leur
égalité complète et les facettes, puis vérifie récursivement les chaînes
orientées positives des simplexes. Les systèmes sont bornés dans
[0,1]²×[0,1/3]² grâce aux populations. Cette vérification est plus forte
qu'une comparaison JSON avec le générateur de domaine66. Les quatre
polytopes ont dimension4 ; aucun simplexe dégénéré n'est rembourré.

## Route monômes→Bernstein indépendante

Le checker développe a et t directement par binomiaux. Pour chaque
coordonnée de profil, il développe la forme affine
v0_j+Σi(vi_j−v0_j)u_i par la formule multinomiale explicite, puis multiplie
ces développements. Les calculs entiers sont mis à une échelle commune
strictement positive. Aucune conversion affine historique n'est appelée.

Sur le simplexe de degréD=7 et les intervalles de degrésA=4,V=1, le
coefficient Bernstein d'un monômeu^k τ^r v^s, d'indice(β,j,e), vaut

    [Πi (βi)_ki /(D)_(Σki)] [(j)_r/(A)_r] [(e)_s/(V)_s].

Le symbole(n)_k désigne la factorielle décroissante. Le checker multiplie
parD! A! V!>0 pour rendre la conversion entière. Les indices barycentriques
complets sont(D−Σβi,β1,β2,β3,β4). Une seconde formule indépendante,
par sommes binomiales signées, redéveloppe toute la base Bernstein vers
les monômes : les66identités inverses complètes passent exactement.
Les342évaluations rationnelles supplémentaires ne servent que de contrôles
de cohérence ; la preuve ne repose pas sur ces points finis.

Tous les coefficients sont non négatifs. À chaque endpointv=0 ou1, chaque
face de profil non exclue possède un coefficient positif d'indiceτ=0 dont
le support barycentrique est contenu dans la face. Sa contribution est
strictement positive sur l'intérieur relatif de cette face pourτ<1 grâce
au facteur(1−τ)^4. La dépendance affine en v propage le signe strict aux
points entre endpoints. Les témoins d'ancrage sont archivés dans chaque
ligne de `verification.json`.

## Reproduction, provenance et corrections conservées

Depuis la racine du dépôt :

```bash
python3 -B -m experiments.round68_certificate_review.check --output /tmp/round68-independent.json
```

Cette commande lit l'export rationnel, son diagnostic d'origine pour
vérifier la fidélité de l'export, les sources Poly/SC51 et les auditeurs
historiques explicitement gelés. Elle n'appelle aucune découverte ou LP,
et ne dépend pas de `experiments/round68/verification.json`. Un seul
processus est utilisé ; le programme impose540s maximum. Le contrôle final
sans rapport racine a pris21,880828401s. `comparison.json` archive ensuite,
par lecture séparée des sorties, l'accord des66empreintes racine/locales.

Deux contrôles préparatoires ont été conservés : `diagnostic_verification.json`
(22,683280023s) et `paired_verification.json`(22,545330615s), avec leurs logs.
Ils avaient les mêmes chiffres exacts et coefficients, mais importaient le
modèle GEL68 via un module ancien qui importait transitivement les
constructeurs Bernstein. Ces constructeurs n'étaient jamais appelés.
Les champs de ces deux photographies affirmant « aucun import historique »
étaient donc trop forts et ne fondent pas le verdict d'indépendance final.
Ce défaut de provenance est corrigé par la reconstruction locale finale,
dont `sys.modules` confirme l'absence des modules historiques de conversion,
de découverte et de LP. Les sorties préparatoires restent conservées.

La première invocation exec avec le shell implicite a échoué(ENOENT), et
le recours node_repl a échoué sur l'URI Linux du cwd. Le shell explicite
/bin/bash avec login=false a ensuite permis tous les contrôles locaux.
Ces erreurs d'environnement n'ont pas produit de conclusion mathématique.
Aucun contre-exemple scientifique ou coefficient négatif n'a été trouvé
au cours de cet audit ; aucun scan complémentaire114/115 n'a été lancé.

La preuve analytique relue, les calculs exacts et la découverte diagnostique
restent des objets distincts. Aucune formalisation compilée ni nouvel audit
primaire de priorité n'est annoncé. La couverture généraleH0∪H1, les cartes
114/115, les familles mixtes, les supports sans circuit et les populations
absentes restent ouverts. La borne32 et le degré maximal certifié6 ne
changent pas. Aucun fichier extérieur au dossier réservé n'a été édité.
