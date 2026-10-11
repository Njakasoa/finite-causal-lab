# Revue indépendante EE57 et SO57

Tour57, base `6e108536`, Sol6.1Max. **Verdict analytique favorable** sur
les deux preuves, avec contrôles finis rationnels indépendants. Aucun
import des constructeurs ou contrôleurs root, aucun balayage nouveau,
aucune formalisation compilée. La priorité historique n'est pas revendiquée.

## 1. Contrat et distinction des deux exclusions

Le contrat IG/CP/PB est conservé : un encodeur/transducteur commun à toutes
préparations et politiques, action avant observation, label initial,
m états persistants, temps externe, aucune graine persistante gratuite.
T=4 est un horizon fixe ; q tend vers l'infini dans une classe arithmétique.
Les masses étudiées sont celles du tenseur limite, et toutes les marges
de chaque couche restent fixées. Rien ici ne classe les noyaux à q fini.

EE57 exclut, uniformément sur les populations positives du contrat, la
saturation simultanée des sept colonnes EF56 à un potentiel global. SO57
exclut tout le segment fermé EF56 pour un profil précis. Le second résultat
inclut les extrémités à six colonnes, que le premier ne couvre pas seul.

## 2. Échanges et contraste physique — EE57

La preuve distincte `proofs/energetic_exclusion_ef56.md` utilise le bon sens
du dual : minorant de (c·h)². La borne CO.2 vaut pour tout horizon fini et
donne ici0≤x,z,u,w≤1/3. Elle repose sur les permutations de labels de même
type, les échanges de cellules à marges fixes et L_Bh=δ. Elle ne suppose
aucun ordre entre groupes, ordre que `canonical_contrast_order.md` ne permet
pas de substituer à ce raisonnement.

Après normalisation h=(0,x,y,y+z;0,u,0,w), quatre échanges admissibles
imposent w=0 et xu=0. Le circuit impose y(y+z−x)=u². Les possibilités
nécessaires se réduisent à u=w=0,y∈{0,x−z}, ou à x=z=w=0,y=−u,u>0.
L'équation stationnaire du contraste BH nul exige une différence moyenne
des trois autres potentiels égale à−1. Leurs étendues sont respectivement
au plus2/3 et1/3. La contradiction traite aussi les collisions et les
orbites supplémentaires serrées.

La normalisation par l'indicatrice haute commune conserve les slacks et
les différences conditionnelles au sein d'un type. Elle ne préserve pas
nécessairement L_Bh=δ comme équation vectorielle ; la preuve emploie
uniquement les différences stationnaires, qui sont conservées. La formule
du dual utilise explicitement le potentiel avant soustraction.

`check_exchanges.py` reconstruit les34orbites de couche2, contrôle les
quatre variations polynomiales et le circuit de rang de colonnes6,
variation quadratique de rang5. Il contrôle1024bornes homogènes pour le
cas A et256identités conditionnelles pour le cas B. Il s'agit d'identités
de coefficients et d'étendues, sans grille de potentiels.

## 3. Certificat scalaire et passage global — SO57

Lecture intégrale favorable de `proofs/four_round_scalar_optimum.md` et
du contrôleur root. Le contrôleur indépendant `check_scalar.py` prend
seulement `certificate.json` comme donnée, puis redérive :

- CP : q≡6mod40, d*_L=(7q−5)/8,d*_H=(7q−5)/10, fL=5/8,fH=7/10,
  populations A=(1,3,2,3),B=(2,2,1,4), K=6,J=14. Les graines6et86
  satisfont les sommes et bornes de degrés ; les incréments35et28
  conservent les fractions et les bornes persistantes.
- Norme ||δ||²=159/20, variance entière minimale1593/800 et
  α=||δ||²/[4||δ||²−1593/800]=2120/7949. Le potentiel est
  h=(−1325,795,−1484,636;idem)/7949, sans facteur2 supplémentaire.
- Pour μ2=53/20,μ3=109/40,
  λ_(j,i)=α²[(5−2μj)marque(i)+(μj²−6)/4]. Le slack exact de toute cellule
  est α²(M−2)(M−3)≥0, nul exactement pour M=2ou3.
- Les16masses fournies sont strictement positives et serrées. Le contrôle
  par160patrons de catégories implique toutes les72marges et36équations
  de stationnarité étiquetées des4400cellules admissibles. Les2036cellules
  positives sont aussi énumérées séparément : leur graphe est connexe
  sur36sommets, et h appartient à U.

La stationnarité donne E=δ·h=16854/7949. Le minorant complet et la forme
variationnelle donnent E_C≥E pour tout couplage C des mêmes marges, même
non invariant ou singulier. La connexité du témoin rend son Laplacien
défini positif sur U : le potentiel dual global est unique. Cette propriété
du témoin n'est pas présupposée pour les concurrents. PB compare le profil
canonique à tous les profils CP ; IG donne c=40/153 et
C_IG=c²E/(2m)=4494400/558234423 sur toute la classe considérée.

## 4. Écart du segment fermé, sans hypothèse sur la complétion

Le segment EF56 est β+s d, s∈[−7/40,7/40], pour les marges de ce profil.
Les seules colonnes de slack positif sont2,5,6, chacune de slack2α².
La somme de leurs masses vaut77/40+s. À h fixé, la forme variationnelle
donne donc, pour toute complétion admissible de couche3,

    E_C ≥ E + 2α²(77/40+s)
        ≥ E + (7/2)α²
        = E + 15730400/63186601.

Le contrôle redérive le segment entier depuis β,d et les contraintes de
positivité. Le minimum affine est pris aux extrémités exactes. L'écart
du coefficient IG est12584320000/13312216285281. Le potentiel invariant
ne dépend que des catégories, donc cette minoration couvre aussi les
complétions étiquetées non invariantes et les énergies étendues infinies.

## 5. Limites et provenance

EF56 reste une véritable face de transport strictement exposée, avec
marges CP positives ; son exposant choisi n'était pas un potentiel
énergétique optimal. EE57 ajoute une obstruction uniforme pour ces sept
orbites, SO57 une exclusion quantitative de tout leur segment pour m9.
Il n'en résulte aucune exclusion de tous les circuits de rang5, aucune
rationalité générale T4, aucun degré supérieur à six, aucune classification
des profils dont certaines catégories sont absentes.

Les découvertes flottantes root sont des indices pour construire les
certificats, jamais des prémisses. La contre-revue n'utilise pas les
tolérances numériques ni les résultats d'un balayage borné. Les incidents
de lecture et d'édition sont conservés dans `errors.md`. Le manifeste
sépare les fichiers propres et les dépendances scientifiques lues ; les
fichiers d'orientation README/STATE/RQ sont évolutifs et ne sont pas gelés
comme dépendances de cette contre-revue.
