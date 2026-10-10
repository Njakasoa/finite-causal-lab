# Commandes, limites et échecs conservés

Base annoncée 19f1ee0. Shell `/bin/bash`, `login=false`, escalade requise
par l'environnement ; justifications françaises. Un seul processus de
calcul à la fois, alarme 470s. Aucune nouvelle classe, aucune optimisation
continue des profils asymétriques, aucun solveur flottant.

1. Relecture README/STATE/RESEARCH et preuves gelées EP,BR,UR,GN. Les seules
   classes reprises sont m15T3r6q4 et m33T3r12q29. Elles ont dix profils
   minimaux, dont huit asymétriques.
2. `python3 experiments/round28_profiles/build.py experiments/round28_profiles/certificate.json`
   dérive les plans de moments des deux primaux EP gelés, puis les potentiels
   projetés et les bornes radiales des dix profils. Première génération 0,0049s.
3. `python3 experiments/round28_profiles/check.py experiments/round28_profiles/certificate.json`
   contrôle exactement 383 inégalités duales,96 cellules primales, les listes
   complètes, GN et les deux valeurs globales ; dix mutations rejetées.
   Premier passage 0,1007s. Aucune énergie asymétrique exacte n'en est déduite.
4. Extension naïve REFUTÉE : le plan dual m15,couche1 vaut 2424/11449 au
   point entier hors grille(21,−22), contre un coût 576/11449. Le témoin
   est ajouté à l'archive et au checker. On ne peut appliquer ces plans
   directement à tous les profils entiers non minimaux.
5. Relecture analytique des nouveaux textes RP puis PB de root. MB de Claude
   fournit la convexité en populations à charges fixes ; la dilation et
   le retour par sommes hautes entières ajoutés par root rendent PB valide.
   Aucun nouveau calcul n'est lancé pour cette contre-revue. AM appliqué
   au profil canonique PB donne la borne globale AM.8b, avec dépendance
   analytique explicitement séparée.
6. La reproduction contrôle les empreintes, régénère un certificat identique
   et lance le checker en enfants séquentiels. Les durées ne sont pas incluses
   dans les archives déterministes. Aucun fichier gelé antérieur n'est modifié.

La suffisance de N0 et de comptes modaux équilibrés est désormais prouvée
par PB, et non par les deux expériences de ce dossier. La rationalité
globale quand rfH n'est pas entier demeure ouverte. Les résultats ne sont
pas des optima généraux à q fini ; aucune nouveauté historique revendiquée.
