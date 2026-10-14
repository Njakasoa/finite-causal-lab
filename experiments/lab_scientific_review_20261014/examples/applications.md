# Quatre applications mathématiques certifiées du laboratoire

Ces exemples illustrent des théorèmes déjà présents dans le corpus du laboratoire. Les valeurs finies et les politiques affichées sont vérifiées par calcul rationnel exact avec Python standard dans check.py. La portée universelle de chaque énoncé vient uniquement du théorème cité ; une énumération finie de politiques ou une identité numérique ne constitue pas une nouvelle preuve universelle. Les contraintes de mémoire, l'ordre des opérations et les quantificateurs restent explicites.

## 1. Une machine causale à trois étiquettes

Soient $m=2$, $n=3$ et $T=3$. Les étiquettes cachées $i\in\{0,1,2\}$ ont les mots d'incidence $110$, $101$ et $011$. Pour $t=0,1,2$, la partition $f_t$ est donnée par la colonne $t$ de ces mots. Ainsi chaque bloc non vide a un ou deux éléments. La préparation $E$ place déterministement l'étiquette $i$ dans l'état $f_0(i)$.

À l'instant $t$, l'adversaire choisit une action $a_t\in\{0,1,2\}$ à partir du transcript public précédent. L'échantillonneur interne tire ensuite $j$ uniformément dans le bloc courant $\{j:f_t(j)=s_t\}$ ; la machine émet $y_t=(j+a_t)\bmod 3$ et prend l'état $s_{t+1}=f_{t+1}(j)$, avec $f_3=0$. Le noyau joint exact est donc

$$
Q_t(y,s'\mid s,a)=
\frac{\#\{j:f_t(j)=s,\ (j+a)\bmod3=y,\ f_{t+1}(j)=s'\}}
     {\#\{j:f_t(j)=s\}}.
$$

Il s'agit bien d'un noyau joint sur observation et état suivant, et non de deux marges recombinées. Les 18 lignes accessibles (trois temps, deux états, trois actions) sont normalisées et leurs entrées appartiennent à $\{0,1/2,1\}$. La mémoire du candidat est seulement l'état binaire $s_t$. L'adversaire peut mémoriser le transcript entier $h_t=(a_0,y_0,\ldots,a_{t-1},y_{t-1})$ ; la préparation n'ajoute aucune mémoire persistante.

Pour une étiquette fixée $i$ et toute politique déterministe adaptative $\pi$, le transcript idéal est celui où $y_t=(i+a_t)\bmod3$. L'identité exacte du produit est

$$
\prod_{t=0}^{2}
Q_t\!\left((i+a_t)\bmod3,\ f_{t+1}(i)\mid f_t(i),a_t\right)
=\frac14,
$$

car chaque mot possède exactement deux bits égaux à $1$, et les fibres correspondantes ont cardinal deux. Le théorème de passage de G041/G043 porte les quantificateurs universels sur la politique adaptative et la préparation autorisée. Le programme recalcule, comme contrôle indépendant de ses données, la vraie loi jointe transcript–état par programmation dynamique pour quatre politiques déterministes adaptatives et quatre préparations rationnelles : $\delta_0$, $\delta_2$, l'uniforme et $(1/2,1/3,1/6)$. Dans les 16 cas, $\operatorname{TV}\leq3/4$ ; la préparation de Dirac atteint $3/4$. La borne universelle est une conséquence des résultats compilés G041/G043 ; le nombre $3/4$ et les 16 tables sont des vérifications rationnelles exactes, sans prétention de formalisation Lean individuelle de cette instance.

## 2. Divisibilité arithmétique pour deux alphabets de sortie

Dans la famille GH à $m=2$, $T=3$, $r=1$, écrivons $n=2q+1$ et posons

$$
k=\left\lfloor\frac{3(q+1)}{n}\right\rfloor,\qquad
b=3(q+1)-nk,\qquad a=n-b.
$$

Le critère GH.5 compilé dans G032 est exactement $3\mid ka$ et $3\mid(3-k)a$. Pour $q=4$, les paramètres $(n,k,a,b)=(9,1,3,6)$ satisfont $3\mid3$ et $3\mid6$. Un témoin entier a une unité sur chacune des cellules $100,010,001$ et deux unités sur chacune des cellules $110,101,011$ ; il a masse $9$ et marges $(4,5)$ dans les trois modes. Le théorème donne $M_4=\lambda_4$. Pour $q=5$, $(n,k,a,b)=(11,1,4,7)$ échoue aux deux divisibilités ; G032 donne $M_5>\lambda_5$ pour tous les tenseurs entiers admis. Le fichier certificate.json conserve les paramètres, les verdicts et les marges du témoin. Ces substitutions sont des contrôles entiers exacts ; le passage à tous les tenseurs vient du théorème Lean compilé, sans approximation de norme flottante.

## 3. Dimensionner la mémoire pour douze étiquettes

On exige une erreur de variation totale au plus $1/2$ pour $n=12$ et $T=3$. La formule analytique FCL-054, dans son régime $K=2$, donne le minimum $m_{\min}=10$ états. Le contrôle entier du programme montre qu'à $m=10$, la taille maximale des classes est $L=2$ et le succès optimal vaut $1/2$, soit exactement la cible. À $m=9$, $L=4$ et le succès vaut $1/3$, insuffisant pour la cible. Le mécanisme statique de comparaison, à $m=10$, obtient $(\lceil12/10\rceil)^{-3}=1/8$. Ces valeurs séparent nettement le dimensionnement avec mise à jour causale de la borne statique de cet exemple.

Le résultat de minimum global $m_{\min}=10$ utilise FCL-054 comme théorème analytique antérieur. Les substitutions et comparaisons rationnelles du certificat vérifient l'instance ; elles ne constituent pas une preuve indépendante de l'optimalité générale, et FCL-054 n'est pas présenté ici comme un théorème Lean compilé.

## 4. Arrondir un noyau joint sans perdre le contrôle de l'erreur

Soient $\alpha=1/1000$, $\beta=1/5000$ et $T=3$. Pour chacun des trois labels, l'encodeur initial idéal sur deux états a la ligne $(1/2,1/2)$ ; on la remplace par $(501/1000,499/1000)$. La distance totale de cette ligne est exactement $\alpha$. Les noyaux joints sont concentrés sur les deux issues diagonales $(o,s')=(0,0),(1,1)$. À chaque temps, dans l'état $s=0$, les masses idéales de $(0,0)$ pour les actions $0,1,2$ sont $1/2,1/4,3/4$ et augmentent chacune de $\beta$ dans la machine arrondie ; la masse complémentaire de $(1,1)$ diminue d'autant. Ainsi la ligne $(s,a)=(0,0)$ passe de $(1/2,1/2)$ à $(2501/5000,2499/5000)$ et sa TV est exactement $\beta$. Dans l'état $s=1$, les masses idéales de $(0,0)$ sont $1/3,2/3,1/2$ et restent inchangées. Toutes les autres issues de l'espace $\{0,1,2\}\times\{0,1\}$ restent de masse nulle ; support et normalisation sont conservés. Chaque ligne action–état satisfait donc la contrainte jointe, indépendamment du choix de l'action et des souvenirs du testeur.

La propagation causale G042 donne, pour toute préparation admissible et toute politique adaptative fondée sur le transcript, sur les lois complètes à l'horizon trois,

$$
\operatorname{TV}(P_{\mathrm{arrondi}},P_{\mathrm{idéal}})
\leq \alpha+T\beta
=\frac1{1000}+\frac3{5000}
=\frac1{625}.
$$

Le programme calcule les lignes jointes et les lois de transcript par fractions exactes pour les quatre politiques et quatre préparations ci-dessus, puis contrôle cette majoration dans les 16 cas. L'inégalité universelle vient de G042 ; les fractions de cet encadré sont une instanciation exacte. Aucun raisonnement à partir des seules marges observation ou état n'est invoqué.

## Reproduction et statut

Depuis la racine du dépôt, exécuter : python3 -B experiments/lab_scientific_review_20261014/examples/check.py --verify. La commande reconstruit le certificat en mémoire et compare chaque champ, y compris les empreintes SHA-256 du programme et des deux textes d'application, avec certificate.json. La commande --write régénère le certificat après une modification contrôlée. Les calculs sont entièrement rationnels, déterministes et fondés sur la bibliothèque standard ; aucun solveur flottant n'est utilisé.
