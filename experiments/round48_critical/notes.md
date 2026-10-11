# Tour48 — critique inverse du support haut/s+

Base `fa006ff` propre, lots≤47 gelés. Propriété exclusive de ce dossier
et de `proofs/middle_high_plus_obstruction.md`. Aucun nouvel agent,
Python standard et Fraction, un seul calcul actif, alarme interne≤530s.

Contrat : T3,k1, huit populations entières positives, c,h>0,
dur contenu dans1000/P10, doux p10/A<B, triangle haut,s=+1,
x=w=X>u>z>0. Les conventions d'interface, préparations, ordre
action/observation, quantificateurs et mémoires restent celles de RQ/TP39.
MS46 exclut déjà les simplexes7..17 ; la cible est exactement0..6.

## Plan défini avant le calcul

Reconstruire Mhat,bhat avec le modèle40(+1,high), puis
Pν(X,Z)=(X,X−νZ,Z,νX,X), K=PνᵀMhat0Pν,d=Pνᵀbhat,
(NX,NZ)=adj(K)d,D=detK,N=d0NX+d1NZ et
Cν=N′D−ND′=2(NZ Ry−NX Ru).
La même identité doit être vérifiée, pas supposée par analogie avec47.
La masse ligne11 donne H=−Rw−(3μ1−3)τNX≤0 au candidat lorsqueNX>0.

Premier diagnostic : Cν(1),H(1) et leurs ordres de tailles sur un simplexe
restant représentatif, avec les facteurs positifs documentés. Aucun
transfert de γ47, aucune expansion complète23 sur sept cartes avant
une implication motivée. Les correcteurs éventuels seront globalement
non négatifs, et chaque puissance de taille sera justifiée par les ordres
exacts. Les deux signes±Cν sont permis puisqueCν=0 au candidat.

La borne ST ν>T/(p+4q),T=p+q, reste nécessaire. Tout usage deH seul
exigera un contrôleNZ→D>0→NX>0, ou un correcteur sans division qui
traite le cas singulier. Une représentation mixte n'est ni une selle
physique ni une impossibilité universelle. Un contre-exemple de signe
sera explicitement séparé de l'admissibilité primale/duale.

## Reprise après déconnexions et résultat

Un agent de remplacement reprend les quatre fichiers existants sans les
supprimer. Le diagnostic terminal initial est lu avant tout calcul.
`inspect_interval.py` teste seulement la carte0 surν>T/R :NZ etCν sont
stricts, maisH reste mixte. Les ordres exacts7 et4 après retrait deT sont
conservés ; ils n'imposent finalement aucun correcteur, puisqueCν suffit.

`remaining_terminal.py` confirmeCν(1)/T non négatif sur les six autres
cartes, avecH(1)/T négatif aux barycentres4,5,6. `broad_interval.py` teste
ensuite les seules cartes représentatives0et4 pourν∈(1/3,1) : le critique
strict passe au degré17, sans le dénominateurR^6 du premier essai.
`build.py` étend alors cette représentation motivée aux sept cartes.

Le premier checker indépendant passe en32,190s. Root propose alors le
raccord sans division :vnum=Dv/(3T) et les rangéesy,u donnentCν=0 pour
D=0 aussi. Le contrat textuel du certificat est précisé afin de décrireNZ
comme auxiliaire ; le checker est rejoué pour cette version finale.
302505coefficients,230240positifs,72265nuls,434faces,17identités et22
mutations rejetées. Aucun transfertγ47 ; aucune recherche sur grille.
Le compte rendu global, le registre etSTATE restent à root, hors propriété
de cet agent. Aucun commit ni branche supplémentaire créés.

Le premier gel du manifeste échoue avant écriture : la dépendance était
nomméepar erreur`round46_planar/region_verification.json`,qui n'existe pas.
Le vrai rapport gelé est`round46_planar/verification.json`;le chemin est
corrigé et le gel relancé. Le premier contrôle`--baseline`échoue logiquement
à la suite de l'absence de manifeste ; aucune prémisse scientifique n'est
modifiée par cette correction d'inventaire.
