# Revue de la dixième boucle — constante entière exacte

10 octobre 2026. La question quantitative laissée ouverte par la boucle
neuf est résolue analytiquement dans toute dimension fixée. Cette avancée
reste une contribution candidate : aucune priorité mondiale ou importance
scientifique majeure n’est établie par les relectures et l’audit borné.

## Résultat et hypothèses

M(n,m) est le minimum de la norme opérateur sur les matrices entières non
négatives m×m de somme n. Fixer m et 0<r<m, écrire n=mq+r, puis poser

`g=min(r,m−r)`, `l=max(r,m−r)`,
`D=q+1` si r<m−r, `D=q` sinon, `F=2q+1−D`, `t=gD/l`.

La borne relâchée lambda est l’unique racine positive de
`z²−(F−t)z−Dt=0`. Sur une progression où `eta=gD mod l>0` est constant,
avec `k=min(eta,l−eta)`, le théorème donne

\[
q^3(M-\lambda)\longrightarrow
C_\eta=\frac{l^2 k(l-k)^2}{m^3(l^2-gk)}.
\]

La classe eta=0 reste un cas d’égalité entière déjà connu. Une construction
symétrique Cq atteint le même équivalent : son écart entier divisé par
l’écart optimal tend vers un. La preuve n’affirme pas qu’elle minimise
chaque instance finie. Elle démontre aussi que tous les minimiseurs ont
éventuellement leurs sous-degrés croisés floor(t)/ceil(t). Le seuil de
ce renforcement est existentiel ; le seuil explicite antérieur concerne
seulement l’équilibre des marges et le bloc g×g nul.

Le contrat opérationnel reste celui d’une source préparée en i, répondant
`y=i+u mod n` à chacun des deux tours. L’action précède l’observation.
Un seul encodeur E(s|i), puis les mêmes noyaux Q_t(y,s'|s,u), couvrent toutes
les lois de préparation et toutes les politiques adaptatives. Le label i
n’est lu que par E. Les m états avant et après émission comptent toute la
mémoire persistante du simulateur ; l’horloge est externe, sans graine
persistante extérieure. Le succès minimax est s=M^−2. Avec s_rel=lambda^−2,

`q⁴(1−s/s_rel)->2C_eta`, `q⁶(s_rel−s)->2C_eta`.

L’erreur TV est 1−s et tend vers un. Ces résultats ne donnent pas un gain
TV constant ni une formule pour T>=3 ou pour des processus arbitraires.

## Preuve et revue contradictoire

Texte général : `proofs/sharp_integer_gap_asymptotics.md`. Rédaction par
spectral_limits ; relectures intégrales par root, counterexamples et
literature. Aucune erreur identifiée dans ces revues internes. Dépendances
explicites : relaxation connue, majorant entier O(q^−3), équilibre éventuel
de tous les minimiseurs. Aucune formalisation compilée.

Le majorant borne les offsets de sous-degrés u,v dans un ensemble fini.
Après extraction, le bloc inférieur normalisé tend vers cP, où P est
bistochastique et c=1−g/l. L’intégralité des sommes u_i+v_j donne une borne
quadratique qui couvre aussi les offsets non équilibrés. Le test de Rayleigh
z+(tau/q)R atteint alors la minoration C_eta pour tous les concurrents,
y compris non symétriques et à limite réductible. Aucun inverse d’une
limite arbitraire n’est utilisé.

Deux arrondis cycliques construisent le majorant : le second relie les
deux classes d’offsets, puis place le degré restant sur une diagonale.
Sa non-négativité, les marges et le gap de la limite sont démontrés.
Le complément de Schur donne exactement C_eta pour ce témoin. La stricte
monotonie de la minoration en variance exclut ensuite tous les offsets
non équilibrés chez les minimiseurs éventuels.

La preuve retrouve 4/81 à trois états. Une dérivation indépendante à quatre
états, conservée dans `proofs/four_state_asymptotics.md`, donne 9/128 par
convexité et symétrisation d’une énergie inverse. Elle a été rédigée par
counterexamples et relue par root avant l’intégration de la formule générale.

## Antériorité

`literature/round10.md` localise les passages effectivement lus et compare
trois antécédents proches. Ben-Shimon–Eisner–Hoory 2026 couvre la relaxation
et ses égalités. Overton–Womersley 1995 documente le développement spectral
classique ; Ghosh–Boyd–Saberi 2008 documente l’énergie inverse convexe.
Ces outils restent attribués. Les passages audités ne donnent pas la
constante arithmétique ni sa réalisation entière.

Le texte de McKee 2018 a maintenant été obtenu sur une autre adresse
institutionnelle et ses preuves lues. Il traite de contractions changeant
la dimension, sans résoudre le minimum à dimension et masse fixées.
L’indisponibilité signalée en boucle neuf est donc levée. Deutsch–Neumann
1984 reste identifié par métadonnées seulement : aucun contenu de ses
théorèmes n’est supposé. L’absence de couverture exacte identifiée ne prouve
pas une nouveauté ; la priorité et la portée restent à évaluer.

## Vérification exacte exécutée

Les 16 paramètres et tous les résultats sont dans
`experiments/round10/RESULTS.md`. Les matrices de dimensions 3 à 10 incluent
les deux orientations d’offsets, les deux orientations de groupes et le
cas eta=l/2. Lambda et la norme sont encadrées sur des intervalles de
largeur exactement 2^−192. Il y a 85 mineurs dominants positifs et 16
déterminants inférieurs négatifs, sans nouveau domaine exhaustif ni optimum
fini ajouté.

Le générateur emploie des entiers, Fraction et Bareiss. Le vérificateur
séparé n’importe pas le générateur : il reconstruit les arrondis par des
différences de planchers et calcule les déterminants par élimination
rationnelle. Pour la borne inférieure L, det(LI−C)<=0 exclut L>lambda_max(C).
Pour la borne supérieure U, Sylvester rend UI−C positive définie. La
symétrie et la non-négativité donnent ||C||=lambda_max(C). Counterexamples
a relu ces critères, le programme et les tests, sans erreur identifiée.

Commandes exécutées :

```bash
python3 -B certificates/double_rounded_spectrum.py experiments/round10/certificate.json
python3 -B -m experiments.round10.reproduce --report experiments/round10/reproduction.json
python3 -B reproduce.py
```

La deuxième commande crée le manifeste une seule fois et refuse de
l’écraser. Pour le rejouer, omettre `--report` : les empreintes seront
vérifiées avant et après la régénération. La troisième inclut cette
reproduction avec contrôle de provenance.

**140 tests PASS en 8,078 s ; reproduction complète en 16,303 s.** Les 14
nouveaux tests incluent les cubiques indépendantes à trois états et 11
altérations rejetées. Journal `reports/round10_validation.log`. Génération
archivée 0,155 s, première reproduction indépendante 0,240 s. Un seul
processus enfant de calcul à la fois, chaque commande bornée à 600 s,
Python 3.12.3 standard, aucune dépendance ajoutée.

SHA256 du certificat de 59 265 octets :
`e6ea604776eb02e1e946883c383411972523e2dbc0d39917001049ee8eb379b8`.
Sources, commandes et archives sont empreintées dans le manifeste.
Les flottants des chronométrages ne servent à aucune preuve. La formule
de C_eta dans le certificat est une prédiction analytique contrôlée comme
expression ; les seize instances ne prouvent ni sa convergence universelle
ni leur optimalité finie.

## État de livraison

Registre FCL-049 à FCL-051, README, STATE, question et mémoire de session
mis à jour. Les 51 identifiants du registre sont uniques et ordonnés,
les 162 chemins de preuve existent et les empreintes de round10 sont
conformes au manifeste. `git diff --check` passe. Les anciennes preuves sont conservées et renvoient au résultat
plus précis. Noyau src et anciens certificats inchangés ; le lanceur central
inclut la nouvelle reproduction et son empreinte historique est actualisée.
Le patch local de ce jalon, `reports/ninth-milestone.patch`, est basé sur
7ed254b. Aucun push, publication, contact, paiement ou licence nouvelle.

La constante générale à T=2 n’est plus une question ouverte du labo.
La structure complète des minimiseurs, l’extension à T>=3 et la portée
scientifique de ces résultats restent ouvertes. L’objectif majeur demeure
actif ; ce jalon constitue un progrès et ne déclenche pas un statut bloqué.
