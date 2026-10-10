# Évaluation root de la revue35

Un seul appel ClaudeOpus5.5High, effort high, terminé en1059,315396013s
sur1800. Modèle servi confirmé par result.json, code0, sans timeout ni
relance. Seuls la tâche et les deux documents autorisés ont été transmis.
Le texte brut review.md est conservé sans correction. Aucun outil CLI.

## Identités vérifiées indépendamment

EE et EY sont correctes avec les jauges individuelles de mode et p⊥ζ.
Poser Y=y−αx+ρz+αS u−ρS w et P=rlY/(3m). Les sommes du cube sont
Γ1=2cY/9+(c/3)x(τ−2α) et Γ2=−2hY/9+(h/3)z(τ′−2ρ).
La direction de type vaut −r sur A bas, l sur A haut, zéro sur S :
son produit avec L_Bp vaut6mP−m(Γ1−Γ2). Comme c+h=m,

    v_type′L_Bp = (2Ω/9)Y − (m/3)[cx(τ−2α)−hz(τ′−2ρ)].

Son produit avec δ vaut−2ms/3. L’équation EY suit sans hypothèse de
localisation V ni de support dur. EE est obtenue en sommant les potentiels
marqués ; les termes constants donnent−2sY/3. Les quatre équations de
covariances EX/EZ/EU/EW se déduisent en testant avec le marqueur centré
sur chacune des quatre catégories mode/type ; le terme propre est
Var·(2gap−1), celui des partenaires est Π.

Le checker root check_type_identities.py reconstruit des couplages
strictement positifs satisfaisant toutes les marges, puis le Laplacien
complet par comptes d’orbites. Sur48contrôles rationnels (deux tailles,
deux signes, deux échanges cube/ligne et six bases affines de potentiel),
les288identités de résidus et d’énergie passent exactement. Aucun potentiel
n’est supposé stationnaire : on compare les résidus complets, ce qui évite
une confirmation circulaire à l’optimum. Ces contrôles finis sont distincts
de la dérivation analytique universelle ci-dessus ; ils ne constituent
pas une instance IG optimale ni une formalisation compilée.

## Restrictions de portée

Les assertions SY/EO/P2 et la conséquence pour m8r3q20 ont été relues
séparément par Sol. Le complément SY « xy=−zu » doit être
explicitement restreint au motif1000 ; le motif1110 a une autre quadrique.
Une catégorie S absente ne définit pas un contraste physique unique :
si une borne MC est utilisée pour ce contraste, préciser une extension
convenable (par exemple zéro), sans l’attribuer à tous les potentiels.

La conclusion brute6 propose de viser un signe de s ; c’est une suggestion,
pas une exclusion de tous les autres signes hors du critère suffisant EO.
La nouveauté des équations n’est pas établie ; elles explicitent la
stationnarité du problème existant. Aucune irrationalité IG, rationalité
universelle, localisation universelle V ni percée majeure n’est annoncée.

Le calcul rationnel indépendant confirme les constantes du cas proposé :
Ω=71,τV=8/15,Bx=−104/213 et borne20/213>0. Ce contrôle arithmétique
est intégré au checker root ; la conséquence énergétique utilise
les hypothèses de SY/EO, validées séparément dans sol_review.md.

## Verdict de la contre-revue Sol

Les tableaux SY et les deux critères EO sont validés pour un tétraèdre
strict UTILISABLE. Corriger le complément SY : ν>0 donne xy=−zu
seulement pour1000 ; pour1110, il donne xy=−x(z+u)+zu. P2 est validé
pour1000 sous w>0,ν>0 et la faisabilité V2 explicitement supposée.
Les coefficients z(z+y),z(u+y) et les trois coefficients de co-occurrence
sont alors strictement positifs ; l’égalité impose les conclusions écrites.

La conséquence rationnelle m8r3q20 est validée : EO exclut1000, HM
exclut1110 par3fL<1, et supprimer S_H1 en couche2 rend ses circuits
factorisables. FD fournit la rationalité globale. RC.2 seul ne s’applique
pas puisque les quatre catégories A sont présentes ; CS ne prouvait
qu’une réduction algébrique. Aucun témoin ni énergie explicites de cette
classe n’ont été calculés au cours de ce jalon.

Le système HO brut ne constitue pas encore un critère complet :
l’intervalle de τ est incomplet et les singularités ne sont pas traitées.
Il reste une piste, distincte du critère CH entièrement fermé sur sa
branche. Les propositions corrigées sont conservées ici ; aucune
rationalité générale ni localisation hors des hypothèses n’en découle.
