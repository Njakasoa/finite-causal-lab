# Revue du résultat p01 — tour41

CL41.1 ferme l'événement p01/A>B de1000/P10 et tous ses sous-supports,
pour `u≤z`, huit populations entières strictement positives, c,h>0 et
`x=w>max(z,u)>0`. Le complément1110/p10 est inclus. Les masses nulles,
les bords de triangles et D=0 sont couverts. Les collisions actives
complètes et les autres supports restent distincts.

L'identité d'adjugée évite toute inversion et toute équation critique :
`D(u−lambda x)=3(p+q)(NU−lambda NX)`. ST/CO impose lambda>1/3 dans
l'ordre considéré ; le certificat donne le membre droit strictement
positif pourlambda<1. K PSD rend le membre gauche≤0. Il n'y a aucune
division par une masse, NX ou D, ni hypothèse de prix réel égal à p01.

Constructeur : quatre domaines/112cartes,184800coefficients,
167892positifs et16908nuls, temps13.07s. Contrôleur indépendant :
PASS12.59s,68mutations rejetées, toutes conversions inversées et toutes
faces nulles examinées. Le contrat exact ajoute12identités affines de
marges, six phases contenues, quatre inclusions de frontières et deux
identités de complément. Le reproducteur ajoute trois mutations de
manifeste et utilise des rapports temporaires pour préserver le gel.

Audit parent de géométrie PASS : 112 simplexes, 358 faces, 733 chaînes
orientées, quatre mutations rejetées. La seconde conversion combinatoire
des 184800 coefficients est PASS : modèle39 et conversion directe
distincte, mêmes signes, faces nulles et tranche de bord lambda=1/3.
L'identité d'adjugée sans division a été relue favorablement par le parent.
Les 71 mutations centrales (68 certificats et trois manifeste) sont
distinctes des quatre mutations géométriques parent.

Les essais conservés montrent pourquoi NU−NX ne suffisait pas : seulement
83cartes sur112sont certifiées surlambda≥2/3. Aucun échec de coefficients
n'a été interprété comme une racine ou une impossibilité générale.

Nature du résultat : preuve analytique conditionnelle aux prémisses
globales ST/CO et certificat exact universel sur des domaines continus.
Pas de grille de noyaux, solveur flottant ou formalisation compilée.
Le registre, STATE et la reproduction racine relèvent du parent ; aucun
fichier≤40 n'a été modifié.
