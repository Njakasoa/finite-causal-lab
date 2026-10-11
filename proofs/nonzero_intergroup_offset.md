# O59 — le décalage intergroupe ne s'annule pas universellement

Preuve analytique et certificats rationnels finis. Pas de formalisation
compilée, de nouveauté historique ou de degré algébrique nouveau annoncé.

## 1. Question et contrat

Conserver IG/CP/PB : un encodeur/transducteur commun à toutes les préparations
et politiques adaptatives, action avant observation, label seulement initial,
m états persistants, temps externe, aucune graine persistante gratuite.
m,T,r sont fixés pendant q→∞ sur une classe arithmétique.

Pour deux groupes A,B avec les huit catégories L0,L1,H0,H1 présentes,
noter

    y=(h_AH0−h_AL0)−(h_BH0−h_BL0),
    x=h_AL1−h_AL0, z=h_AH1−h_AH0,
    u=h_BL1−h_BL0, w=h_BH1−h_BH0.

Le nombre y est invariant sous les constantes par mode et sous un décalage
commun du type haut. L'observation y=0 dans plusieurs certificats récents
ne justifie pas de supprimer cette coordonnée de l'espace CS de dimension5.

**O59.** Il existe un profil canonique IG à huit catégories strictement
positives dont le potentiel global optimal est unique et vérifie y≠0.
Par conséquent, imposer universellement y=0 perd certains optima. La borne
DG54 de32 ne peut pas être réduite par cette seule restriction.

## 2. Témoin direct m29 à cinq tours

Fixer m=29,l=6,r=23,T=5,q≡287 modulo345. Alors k=3,h_arith=28,
a(q)=q−23, fL=3/5,fH=102/115. Les trois modes A ont populations
(2,4,3,20), les deux modes B populations(3,3,2,21). Toutes sont positives.
Les deux couches3et4 ont masses1et28. Les marges de couche3 par sommet
valent1/15 en bas et3/115 en haut ; celles de couche4 sont complémentaires.

À q=287, les degrés bas17ou18 et hauts6ou7 donnent264=a par mode,
et792=3a degrés hauts en tout. L'incrément345 ajoute23aux degrés bas et
9aux hauts, conservant fractions, sommes et bornes q/q+1. CP réalise la
classe. Le passage IG utilise une période commune puis son union finie de
sous-classes ; aucun optimum exact à q fini n'est annoncé.

Le potentiel rationnel certifié est

    h=(−25291368,16857237,−37060644,4716786;
       −25295043,16871937,−37045944,4731486)/201452299.

Il est centré dans chaque mode. Le fichier
experiments/round59_offset/certificate.json fournit14masses strictement
positives et deux duaux inférieurs λ_j. Pour TOUTES les88orbites,

    (c·h)²−c·λ_j≥0,

avec14orbites serrées en couche3et8en couche4. Toutes les masses positives
sont serrées. Les marges séparées et la stationnarité complète se vérifient
exactement après relèvement uniforme. En coordonnées agrégées K_i=t_g n_i,

    5K_i h_i−Σ_c β_c c_i(c·h)=K_i δ_i.

Les88orbites couvrent12775350cellules étiquetées ; cette couverture est
comptée par les produits cartésiens de catégories, sans prétendre une
énumération individuelle. Les73patrons positifs couvrent8134488cellules.
Leur graphe est connexe sur145sommets.

L'énergie du témoin vaut E=δ·h=785248038/201452299. Le dual complet donne
pour tout couplage C des mêmes marges, invariant ou non, singulier inclus,

    E_C≥2δ·h−Q_C(h)=E+Σ_e C_e[(c_e·h)²−c_e·λ_j]≥E.

Le témoin atteint E. PB donne l'optimalité globale et IG donne
c=345/1711, C_IG=46732073861475/17102919238802591. La connexité rend la
quadratique du témoin strictement concave sur U ; tout potentiel optimal
est donc ce h. Or

    y=−18375/201452299≠0, y=x−u, z=w.                 (O59.1)

Ainsi aucun autre potentiel optimal y=0 ne peut sauver la restriction.
L'énergie reste rationnelle. L'écart à la borne AC vaut
6709594500/119896148820541>0 ; il n'est pas utilisé pour prouver y≠0.

## 3. Pourquoi le choix des références compte

Une seconde construction découle de NS58. Échanger, dans chaque type et
groupe, les catégories marquée/non marquée ; noter S cette permutation.
Prendre n'=Sn, δ'=−Sδ, h'=−Sh, β'_(j,Sc)=β_(j,c) et λ'_j=Sλ_j.
Les marges et la stationnarité sont transportées, les coûts quadratiques
et les slacks sont inchangés, ainsi que l'énergie et la connexité.
Il reste à vérifier séparément la réalisation CP du profil transformé.

Pour NS58, le profil complémentaire se réalise à m23,T5,r10,q229mod325,
avec fL'=58/65,fH'=6/25 et populations

    A'=(2,11,7,3), deux modes ; B'=(1,12,8,2), trois modes.

Conserver ici ces noms, issus des anciens groupes : réordonner les groupes
par nombre de hauts marqués inverserait le signe de y. Avec cet ordre,

    y'=−y+x−u−z+w=−17515/656100279≠0.

Le potentiel transformé reste unique. Le complément montre donc déjà
pourquoi « y=0 pour tous les profils » n'est pas une propriété indépendante
du choix des catégories de référence. Il ne dispense pas de vérifier les
congruences CP ; celles-ci sont explicites pour cette classe.

## 4. Limites

Le contre-exemple historique VO19 avait déjà un décalage physique non nul,
mais deux catégories étaient absentes. O59 et le complément NS58 traitent
le cas où toutes sont présentes. Ils ne prouvent aucune nécessité d'une
cinquième dimension pour TOUTE autre méthode de calcul.

En particulier, une éventuelle couverture des optima par plusieurs
hyperplans rationnels différents n'est ni démontrée ni réfutée. La relation
y=x−u de ces témoins ne justifie aucune union universelle. La borne32 reste
valide ; aucun degré supérieur à six ou nouvelle borne optimale n'est obtenu.
Les erreurs d'observation des itérés non convergés sont conservées séparément.
