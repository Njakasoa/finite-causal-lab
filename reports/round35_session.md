# Session35 — stationnarité après le jalon AW/HM

Tour précédent classé progrès : commit1097859, dépôt propre vérifié,
415tests et reproduction intégrale PASS, patch reconstruit1272fichiers.
Objectif majeur actif ; rationalité globale et portée majeure ouvertes.

Relecture initiale README/STATE/RQ, demande originale et preuves FD/CO.
Un Sol6.1Max étudie la branche centrale dure ; un seul ClaudeOpus5.5High
étudie les branches horsV, session62182, délai1800secondes. Les deux
fichiers autorisés et la tâche seuls sont transmis. Aucun redémarrage.

Root propose ST : bornes du singleton tirées de l'étendue des sommes des
autres potentiels ; elles excluent w0 quand x>z et donc P00/P11 aux
points-selles strictement durs à deux paires. Sur P10, w=x exclut toute
liaison mixte fibre/paire dans la couche douce. Proposition relue.
Une tentative de borne marginale α+ρS≤1/2 dans un brouillon de message
était fausse par facteur2 ; corrigée avant preuve en α+ρS≤1. Aucun
résultat n'est fondé sur cette tentative, conservée ici comme erreur.

ST relu intégralement par Sol : bornes et absence de liaisons mixtes
validées. Correction : une égalité u=z vraie au potentiel, même
accidentelle, permet d'ajouter cet hyperplan dans FD.7 et donne degré≤4.
La classification des restrictions de face ne prétend pas exclure une
valeur quadratique fortuite. Contrôle universel PASS :4identités
d'étendue,8intervalles bilinéaires stricts par32coefficients Bernstein,
4rangs exacts ;16mutations rejetées. Aucun scan de classes IG.


### ST35 relu et contrôlé

FCL182 : bornes du singleton par stationnarité et étendue, exclusion
énergétique des doubles paires P00/P11 sur une face strictement dure.
Seule P10 w=x demeure ; aucun circuit mixte doux n'y survit. Si u=z
au potentiel optimal, degré commun≤4, sinon borne≤6. Ne pas confondre
absence de section binaire imposée par la face et impossibilité d'une
valeur quadratique fortuite. Relecture Sol favorable ;16mutations
rejetées et contrôles universels de coefficients. Recherche centrale
et revue Claude toujours en cours, aucune irrationalité IG établie.

ST.4 également relu par Sol : orientation K≠Lh des fibres mixtes douces ;
seules différences non nulles possibles u=z ou x=u+z. Contrôle32cas
d’étiquettes et27triplets de coefficients,16mutations au total.
Claude35 terminé en1059,315396013s, code0, sans timeout ni relance.
Revue brute archivée ; audit indépendant des nouveaux énoncés en cours.

Conséquences ST.4 relues par Sol : u=z OU x=u+z réduit le rang à3 et
le degré commun à4. Les deux égalités ensemble donnent u=z=x/2 ;
le facteur linéaire dur est rationnel, donc des témoins globaux rationnels
existent. Aucune réalisation de ces égalités n’est supposée.24contrôles
de rang supplémentaires et16mutations root au total passent.

Claude35 relu : SY/EO/P2 validés avec hypothèses explicites ; complément
SY corrigé selon le motif. Cas m8r3q20 rationnel par exclusion des faces
dures, sans nouvelle énergie calculée. HO n’est pas un critère complet
(intervalle de τ incomplet et singularités non traitées). Détails dans
experiments/round35_claude/assessment.md et sol_review.md.

FCL184 inscrit après revue : rationalité globale de m8T3r3q20mod45 par
exclusion énergétique des supports durs ; pas d’énergie explicite nouvelle.

Piste suivante, sans expérience exécutée : système HO corrigé pour
m13,T3,r5,l8,q≡39mod60. Ici a(q)=11q−5≡4mod60, donc f1/3,g4/15,
aL3,aH1,s+1 ; α3/8,ρ1/5,αS1/4,ρS2/5. Les moyennes sont μ1=14/15,
μ2=13/15. La branche1000 est exposable selon HM et τ peut être dans
(11/10,3/2). Le minimum doux proposé P2 vaut τ′m=1/20 ; sa faisabilité
sans co-occurrence donne 2α+τ′m+2ρS=8/5≤2. Il reste à résoudre toute
la stationnarité et contrôler tous les écarts : aucun optimum ni
irrationalité n’est affirmé pour cette piste.


Validation intégrale35 PASS :415tests en48,389s et toutes les
reproductions exactes, code0,232,898786825s murales. Journaux
reports/round35_validation.log et .json. Lot35 :46empreintes,39mutations
rejetées, régénération aux octets identiques.181affirmations antérieures
préservées ; registre184entrées. ClaudeOpus5.5High : un appel1059,315s
sur1800, avec un Sol6.1Max. Aucune irrationalité IG ni portée majeure
externe établie ; objectif majeur toujours actif.
