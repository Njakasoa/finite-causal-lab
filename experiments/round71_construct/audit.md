La feuille71_construct fournit une obstruction uniforme pour les deux
branches114− encore ouvertes après la réduction entière71 : A=a0=1,
k=r−b0∈{2,3}, hard10,t>1. Trois boîtes rationnelles portent2340coefficients
Bernstein strictement positifs. Les deux contre-audits indépendants
confirment les sources, les signes nécessaires, les facteurs, la couverture,
les coefficients et leurs inverses. Aucun résultat d'absence bornée du
jalon70 n'est utilisé comme preuve uniforme.

Le contrat reste IG/CP/PB,T=3,huit populations entières strictement
positives,c=2l−r>0,h=2r−l>0,hard1000 strict,exactement une paire dure
utilisable et sept colonnes douces tendues pour un même dual. Les masses
nulles, y compris θ=0, et les matrices énergétiques singulières sont
admises. Un encodeur/transducteur commun sert toutes les préparations et
politiques adaptatives ; action avant observation, label initial seulement,
m états persistants avant/après émission, horloge externe, aucune graine
persistante gratuite. Fixer m,T,r et la classe CP avant la limite IG.
Les couplages limites ne sont pas des noyaux optimaux à taille finie.
q=1/r ci-dessous est distinct du paramètre de taille IG.

Poser p=1/l,q=1/r,z=p/q=r/l, α=p=zq,ρ=1−kq et s=−1. Les populations
sont (l−1,1,k,r−k;l−2,2,k+1,r−k−1). Leur positivité entière impose
l≥3, donc3zq≤1. Les marges70 et la centralité donnent

    z≥(3k+1)/8, z<2, q>0, (4k−2z)q≤1.

Pour k=2, q est donc au plus min(1/(8−2z),1/(3z)). Les deux
dénominateurs se croisent en8/5 et sont positifs ; retenir leur maximum
donne exactement les deux premières boîtes ci-dessous. Pour k=3,
12−2z≥3z sur[5/4,2], donc la borne marginale suffit. On obtient

| Boîte | k | z | L(z) | μ | ν |
|---|---:|---|---|---:|---:|
|0|2|[7/8,8/5]|8−2z|10000|1|
|1|2|[8/5,2]|3z|0|1|
|2|3|[5/4,2]|12−2z|0|7|

La substitution est q=v/L(z), z=low+(high−low)x, a=(1+τ)/2,
x,v,τ∈[0,1]. Chaque profil physique appartient à l'une de ces boîtes ;
q=0 etz=2 peuvent rester dans leur fermeture. Aucun argument arithmétique
n'efface une face. Les signes seront stricts sur les boîtes fermées
entières, sans ancrages particuliers ni borne supérieure à l,r.

Le modèle gelé68 reconstruit, sans inverse énergétique,

    angular=A0+A1t, radial=R0+R1t, N_h=N0+N1t,
    E=A0R1−A1R0, Fexp=A0+A1T0, Fθ=A1N0−N1A0,
    T0=1+a−a².

Les identités exactes sont

    E=R1*angular−A1*radial,
    Fexp=angular+A1*(T0−t),
    Fθ=A1*N_h−N1*angular.

À un candidat stationnaire, angular=radial=0. L'exposition faible impose
t≤T0 ; la masse dure θ=hardcube011 impose N_h=HCθ≥0. Les facteurs
H=3(p+q)(2q−p) et C=p(ρ−q)[3(1−ρ)+q] sont strictement positifs
au physique. Une fois A1>0 établi, on a donc E=0,Fexp≥0,Fθ≥0.
Ces nécessités ne divisent ni A1 ni N1. Elles restent valides quand
θ=0 ou une autre masse s'annule. CO et les treize autres masses ne
sont pas requis par les séparateurs finaux.

Les divisions monomiales exactes et les degrés de nettoyage sont

| Source | q_division_degree | q_clearing_degree |
|---|---:|---:|
|A1|4|3|
|E|9|5|
|Fexp|5|2|
|Fθ|9|4|

Pour chaque source P, définir P_hat=L^dP*(P/q^eP)(z,v/L,a).
Les multiplications retour contrôlent chaque division en q. Tous les
facteurs retirés ou ajoutés sont positifs au physique, q,L>0. Leurs
puissances peuvent différer entre sources : les nécessités de signe
suffisent. Le séparateur canonique est

    S_hat=E_hat−μFexp_hat−νFθ_hat.

On peut aussi l'écrire comme un véritable séparateur polynomial en
(z,q,a), sans dénominateur indéterminé :

    S_hat=(L²/q⁹)*(L³E−μq⁴Fexp−νL²Fθ).

Les trois multiplicateurs de signes y sont explicites et non négatifs.
À toute stationnarité admissible, S_hat≤0. Or A1_hat et S_hat possèdent
chacun390coefficients strictement positifs, degrés tensoriels(12,5,4),
dans chaque boîte. Les minima sont

| Boîte | A1_hat | S_hat |
|---|---|---|
|0|274640625/16384|3109507365234375/134217728|
|1|380215296/15625|478304758923264/1953125|
|2|10185615/64|391891537125/2048|

La somme des bases Bernstein vaut1 sur le cube fermé. Les minima stricts
donnent A1_hat>0,S_hat>0 partout, donc A1>0 au physique puis la
contradiction. L'exposition intervient seulement dans la boîte0, puisque
μ=0 dans les deux autres. Il s'agit d'un argument uniforme, pas d'un
balayage de profils ou d'angles. La feuille exclut A=1,k2/3 ; le raccord
aux autres branches et aux neuf cartes pures ligne est explicité dans
les deux preuves finales du dépôt.

Le protocole de découverte commence par une hypothèse précise issue70 :
les racines observées avaient θ<0 et violaient l'exposition. Aucun nouveau
balayage volumineux n'a été lancé. Les premiers essais ont annulé le
terme dominant q⁴, selon les identités asymptotiques70, mais leurs signes
étaient insuffisants. exposure_pilot.json conserve les deux séparateurs
−angular+(2a−3)Nh et −radial+[a²−3a−(k+3)/(k+1)]Nh, ainsi que l'échec
des combinaisons constantes non négatives sur la couverture NR70.

compatibility_pilot.json conserve J=[a²−3a−(k+3)/(k+1)]angular−(2a−3)radial.
Ses210coefficients sont de signes mélangés pour chaque k, donc cette
forme ne suffit pas. elimination_pilot.json conserve le premier LP
rationnel à deux multiplicateurs, par élimination Fourier–Motzkin.
Il trouve k=3 avec de gros témoins ; k=2 échoue sur la couverture trop
large qui omet p≤1/3, notamment près z=2,q=1/4. Cet échec d'un ansatz
ne prouve aucune faisabilité énergétique.

La correction méthodologique est la partition exacte en8/5, pas une
grille plus fine. separator_candidates.json conserve les trois témoins
curatés et les2340coefficients. La curation cherche des rationnels simples
strictement à l'intérieur des intervalles exacts de faisabilité ; elle
remplace les premiers grands multiplicateurs k3 par μ=0,ν=7. Les autres
témoins sont μ=10000,ν=1 puis μ=0,ν=1. curate.py exporte ces valeurs
fixes sans recherche vers certificate.json.

Le checker final n'importe aucun pilote71, solveur LP, transformateur
Bernstein historique ni vérification racine71. Il lit les polynômes du
modèle catégoriel gelé68_review, puis les spécialise par expansion
binomiale directe de ρ=1−kq et α=p=zq. Ses produits, divisions et
substitutions rationnelles utilisent des dictionnaires locaux. La
conversion tensorielle est effectuée axe par axe, tandis que la découverte
utilise la formule multivariée directe ; chaque base est inversée par
différences exactes. Les listes denses et leurs six empreintes sont
comparées au certificat canonique. Les dépendances transitives du modèle
restent empreintées, mais aucune de leurs routines de signe n'est utilisée.

Deux contre-revues distinctes reconstruisent toutes les listes : l'une
depuis le modèle catégoriel69 local indépendant, l'autre depuis les moments
et la normale NR71. Les identités, domaines et nécessités sont relus
séparément. Les preuves finales pure_line_integer_profile_reduction.md
et pure_line_last_card_obstruction.md sont contre-relues favorablement :
signes, normes, six minima, couverture et absence d'inversion énergétique
concordent. Le modèle normal NR71 à46identités reste un outil distinct,
sans nécessité dans la preuve courte.

Les profils CP70 ayant Q<0 et leurs racines rejetées restent archivés
sans modification. Ils ne contredisent pas ce résultat : les contraintes
θ≥0 et d'exposition sont maintenant incorporées au séparateur. Aucune
impossibilité globale ne vient d'une recherche bornée antérieure.

Les42cartes mixtes,158sans circuit,populations absentes et raccord global
restent des obligations distinctes. Aucun transfert d'exclusion vers un
sous-support perdant une colonne tendue n'est admis. H0∪H1 reste ouvert,
borne32 et degré maximal certifié6 inchangés. Aucun nouvel audit primaire
de priorité, formalisation compilée ou percée majeure externe ; aucune
installation, réseau, publication, push ni appel Claude. Le suivi global
est laissé à la racine et tous les fichiers≤70 sont préservés.
