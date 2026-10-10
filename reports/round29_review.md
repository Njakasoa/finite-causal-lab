# Revue29 — petit support global et limites de la rationalité

Base202e357. Root dérive CS à partir de PB/UD ; Sol6.1Max contre-vérifie
la direction propre commune, les rangs et la préservation du potentiel.
La lecture primaire BPR confirme le passage de la valeur algébrique à un
témoin dans un corps de degré borné. Aucun moteur QE n'est exécuté.

Les coordonnées de potentiel se réduisent de8à5 par les jauges de groupes
et la direction zL=−r,zH=l. Les deux couches ont chacune au plus6marges
indépendantes. Le dual a donc17variables maximum. Fixer un potentiel
optimal et conserver les marges et son équation de Laplacien permet de
choisir17orbites au plus par élimination de colonnes dépendantes. Sur la
face LP optimale, la complémentarité donne une dépendance supplémentaire
et abaisse ce nombre à16 ; cet argument a aussi été contre-vérifié par Sol.

Il existe un témoin algébrique dans un corps de degré absolument borné,
et des témoins rationnels arbitrairement proches sur le même support,
sans conclure à un optimum rationnel. Le noyau de la somme PSD reste constant
lorsque les poids du support sont positifs, ce qui justifie la continuité.
Les orbites peuvent contenir énormément de cellules : aucune compression
de la mémoire physique ni calendrier entier à17cellules n'est annoncée.

Quatre contrôles rationnels :370orbites,94transferts vérifiés,13mutations
rejetées. Deux lois B0 gardent leur énergie avec17orbites ; leur optimalité
n'est pas affirmée. Deux témoins d'égalité globale passent20→8 et37→3orbites,
C225/25088 et1/512. Rang17constaté, sans preuve de nécessité de17à l'optimum.

Audit literature/round29.md : GPW1987 §§2–5 lu intégralement via DNB ;
majorisation et symétrisation des plans sont déjà connues. La différence
avec PB exige le retour entier sous les deux marges, absent de l'énoncé
comparé. Kiefer1961/1971 et autres textes proches restent partiellement
inaccessibles. Nouveauté historique et importance majeure non établies.
Lean et lake ne sont pas trouvés dans le PATH inspecté ; aucune compilation
formelle n'est revendiquée et aucune installation système n'est entreprise.

Claude29 terminé804,759s sans erreur, Opus5.5High servi. MC (monotonie des
contrastes) est immédiat par échange. NX est retenu après relecture root/Sol :
les deux inégalités rendent disjoints tous les blocs mixtes pour chaque
paramètre de partage ; les seuls coûts restants se factorisent et définissent
un recouvrement polyédrique rationnel. La stationnarité sur la face minimale
donne potentiel et valeur rationnels ; marges+équation propre donnent ensuite
un couplage rationnel. Énoncé conservateur avec huit catégories positives.
L'exemple m13T3r6q26mod63 satisfait37/42 et20/21, hors fL=fH, rfH entier
et couches extrêmes. Sa valeur n'est pas calculée. Le circuit à six cellules
proposé par Claude n'est pas utilisé comme preuve d'activité ou d'irrationalité.

Sol certifie deux vrais optima globaux par PB, avec connexité explicite qui
assure l'unicité du potentiel modulo jauges. Pour m9T3r4q6, E56/27 et
C2800/177147. Pour m14T3r5q93mod135, E55473/20123 et
C1010995425/86581058816. Dans le second, les contrastes bas et hauts diffèrent
chacun de57/40246 entre les groupes ; l'hypothèse de contrastes communs est
réfutée sur un optimum global. La seule positivité de B0 n'aurait pas suffi
à prouver cette unicité ; le checker utilise le couplage réalisé.

Un circuit Sol de rang4 est effectivement exposé sur une arête de transport
faisable : il bloque une extension directe des secteurs linéaires à toutes
les directions, sans établir que le dual global y maximise l'énergie.
L'irrationalité globale reste ouverte. Les quatre strates factorisées du
lot Sol donnent seulement un critère sous hypothèse de support optimal.

Root a relu la preuve CT complète et le checker : la transition courbe
utilise les écarts stricts sur les autres sommets du transport ; la projection
du potentiel ne change que d'une constante les sommes de couche. CT-ext traite
les produits de segments à circuits factorisés, avec quotient du noyau commun
pour l'atteinte, puis choix rationnel proche dans la face stationnaire. Aucun
postulat de localisation universelle de l'optimum dans ces strates n'est ajouté.
Dix-huit mutations Sol et treize root sont rejetées,31 au total.
