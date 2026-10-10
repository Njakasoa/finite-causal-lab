# Revue — boucle23 : rationalité et supports optimaux

TR traite tous les profils CP éventuels à deux tours, sans borne artificielle
sur leur norme. Si r<l, le profil haut est nul ; si r>=l, le profil bas est
nul. Cette conclusion exige les contraintes persistantes CP, pas seulement
les sommes nulles. Après moyenne sur le bloc nul, le problème exact devient
un couplage bistochastique avec alpha<1. Le dual se restreint à un seul cône
de tri, puis à un QP rationnel strictement concave en maximisation.

Les multiplicateurs actifs donnent un système linéaire rationnel et une
partition polyédrique des charges. La rationalité par morceaux est donc
analytique ; elle ne provient pas de l’observation de décimales. Sol6.1Max
confirme les cas r<l,r=l,r>l et la reconstruction d’un primal rationnel.
Seize profils couvrent aussi le cas m2 et alpha0 ; onze ont des contraintes
de tri actives. Le vérificateur séparé contrôle300inégalités duales sur toutes
les cellules centrales et des graines entières. Les outils de réarrangement
et de QP paramétrique sont attribués dans literature/round23.md.

Le lot AO réexamine les faces et les supports des profils déjà archivés.
Une base libre de noyau peut avoir une quadratique irréductible alors que
le même noyau possède une base d’échanges factorisés. Une telle observation
ne prouve rien sur l’irrationalité. L’optimum au bord doit être étudié sur
sa propre face minimale ; l’hypothèse d’intérieur relatif de MF est essentielle.
Les clôtures exactes donnent des minima en B pour les profils fixés, sans
comparer automatiquement tous les profils de chaque classe arithmétique.

Nouveauté et percée majeure non établies. Aucune formalisation compilée,
aucun moteur général d’élimination exécuté, aucune impossibilité à T>=3.

Répartition déléguée : un lot Sol6.1Max et un lot ClaudeOpus5.5High demandé
via CLI WSL. Claude atteint sa borne590,031s sans résultat, modèle servi non
confirmé. La revue positive de TR provient de Sol ; aucune validation Claude
n’est inventée. Seuls tâche et deux documents autorisés ont été envoyés.

La revue AO distingue aussi un cas exact de bord : m8,T3,r3,q1mod45,
E=213083/95243. Les inégalités duales excluent toutes les orbites hors de
la face de variance et y imposent l’orbite18 nulle. Son écart strict est
6006600/221249489. L’optimum n’est donc pas dans l’intérieur relatif de
la face initiale, même si son noyau admet une base factorisée. La nouvelle
sous-face a dimension4. Ce certificat concerne un profil fixé.

Après la demande explicite de l’utilisateur, un nouvel appel Claude ciblé
est lancé avec une limite de1800s. Il reçoit les résultats déjà établis
pour concentrer la recherche sur T>=3 et éviter de refaire TR. Les calculs
locaux restent limités à dix minutes. La tentative de590s est conservée.

Le lemme AO récursif est relu : le potentiel optimal suit au moins une
branche de chaque produit nul ; sur une feuille rationnelle où toutes les
quadratiques s’annulent, les équations normales et le noyau commun donnent
un potentiel puis un primal rationnels. L’arbre certifié a7nœuds/4feuilles.
Cette conclusion est conditionnelle à un optimum en intérieur relatif
du support concerné, et ne ferme pas globalement le profil m8,T5,r3,q5.
Les233fermetures sur251profils anciens laissent18cas ouverts ; les263
certificats totaux comprennent aussi30cas du lot précédent et des recoupements.
La reproduction du lot Sol passe en42,87s avec5archives identiques et
52empreintes ;100bases et11corruptions sont contrôlées séparément.

Appel prolongé terminé avec succès en538,191s, modèle claude-opus-5-5
confirmé. SQ est retenu après précision du quotient des formes restreintes
aux jauges et récupération primale avec une référence positive sur le support.
La diagonale nulle et les blocs de marges doubles valent en coordonnées
étiquetées ; ils ne sont pas transposés tels quels à une compression de modes.
L’affirmation B0connexe du préambule exige l’exception connue T2,r=m/2
ou le quotient adapté. Le lemme MS est utilisé ici à T3, sans cette difficulté.
Le circuit transverse donné par Claude n’est pas un support optimal certifié ;
les valeurs propres de I−P sont1−omega et1−omega², non omega etomega².
Cette erreur ne change pas son rang2, mais aucune exclusion globale n’en suit.

MS est retenu avec formule explicite root, relue par Sol : matrice M positive
de valeurs propres5,9,32, énergie intérieure ||d||²+6d2²/5 et deux pools
27d3²/16 ou27d1²/16.10certificats exacts,540inégalités duales,4mutations.
Le triplet entier centré doit être le même multiensemble dans chaque mode ;
le profil nul atteint déjàGH dans cette classe. Aucun nouveau coefficient
global positif. SW est attribué à la Σ-contre-monotonie, texte primaire lu.

OP a reçu une revue Sol favorable : l’équation complète découle ici de
la stationnarité sous jauges par annulation des sommes du résidu. Tous les
optima comprimés sont le trapèze0<=y<=1/15,0<=x<=1/9+y. Supportmaximal14,
quatrecoins,21bornes coordonnées exactes et4mutations rejetées.
Complément Sol : les deuxautres supports candidats admettent23et29feuilles
rationnelles. Aucun nouveau profil fermé ; leurs sous-faces restent ouvertes.

Validation finale PASS : 401tests en53.315s, toutes reproductions
exactes, durée globale178.185s. Nouveau lot47,073s et89empreintes.
Le résultat reste un progrès local vérifié ; objectif de percée non clôturé.
Aucun push, publication ou nouveau service utilisé hors Claude autorisé.
