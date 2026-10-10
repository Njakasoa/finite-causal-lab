# Faces de variance : fermeture linéaire par les circuits

Boucle22, 10 octobre2026. Preuve analytique locale et certificat rationnel
indépendant ; aucune formalisation compilée. L'antériorité précise du critère
conditionnel de rationalité ci-dessous n'a pas été auditée. Les outils de
c-optimalité, de dualité et de factorisation sont connus ; aucune nouveauté
historique ni percée majeure n'est annoncée.

## MF.1 — Contrat, question et portée

Même contrat IG : un encodeur/transducteur commun à TOUTES les préparations
et politiques adaptatives, label accessible seulement à l'initialisation,
action avant observation i+u modulo n ; m états persistants avant et après
émission, horloge externe, aucune mémoire ou graine persistante extérieure.
Fixer m,T,r et une classe des degrés CP, puis faire tendre q vers l'infini
sur cette classe. Aucun horizon variable avec q n'est inclus.

Pour le polytope complet P des degrés de CHAQUE couche et un profil centré
réalisable delta, poser

    E(B,delta)=sup_(x∈U) [2 delta·x−x'L_B x],
    V(B,delta)=Σ_e B_e (Σ_(v∈e)delta_v)²,
    F=argmin_(B∈P) V(B,delta).

Cette énergie vaut delta'(L_B|U)^dagger delta si delta appartient à l'image,
et +infini sinon. Le facteur opérationnel IG est c²/(2m). F désigne la
VRAIE face de variance minimale ; la face AC peut être vide et V_min peut
être strictement supérieur à D_AC.

La question universelle « pour chaque profil de norme minimale, existe-t-il
un minimiseur de E sur F ? » reste ouverte ici. Le résultat est un critère
exact de fermeture sur une face, un critère conditionnel de rationalité,
puis un cas de profil minimal qui n'avait qu'un encadrement numérique dans
ce lot. L'optimalité en B à delta FIXÉ ne donne pas l'optimalité sur les
AUTRES profils, y compris ceux de même norme minimale.

## MF.2 — Circuits et fermeture linéaire

Après symétrisation par les permutations conservant delta et les types,
écrire les masses d'orbites w>=0, Aw=b. Dans les coordonnées invariantes,
K_i est le nombre de sommets de la catégorie i, c_e son vecteur de comptes
par cellule, et f_i=K_i delta_i. La forme de Laplacien est

    Q_w(x)=x'[T diag(K)−Σ_e w_e c_e c_e']x.

Les jauges Σ_(i d'un mode) K_i x_i=0 définissent le tangent invariant.
Une symétrisation en modes identiques remplace cette jauge par sa version
par mode représentatif. Les groupes et multiplicités doivent être explicites.

Soit J l'ensemble des orbites d'une face non vide F, et z^1,...,z^d une
base rationnelle de ker(A_J). Poser

    R_z(x)=Σ_(e∈J) z_e(c_e·x)².

Pour deux masses w,w' de F, leur différence appartient à ker(A_J), donc
Q_w−Q_w' est une combinaison des −R_z. Supposer qu'un sous-espace rationnel
H du tangent vérifie R_z|H=0 pour toute la base. Alors Q_w|H est IDENTIQUE
pour tous les w de F.

Une condition suffisante constructive est une factorisation rationnelle

    R_z(x)=a_z ell_z(x) m_z(x),
    H=U_inv∩⋂_z ker(ell_z),                            (MF.1)

avec a_z rationnel et ell_z,m_z linéaires rationnelles. Un facteur peut
être choisi séparément pour chaque circuit. Un facteur commun à tous les
circuits donne une seule équation linéaire supplémentaire.

Choisir une référence rationnelle w_ref∈F et maximiser sur H

    2 f·x−Q_(w_ref)(x).                                (MF.2)

Si ce maximum est fini, un maximiseur rationnel x0 existe : les équations
normales du problème quadratique sont un système linéaire rationnel,
éventuellement singulier. Sa valeur est v_H=f·x0, puisque la stationnarité
dans la direction x0 donne Q_(w_ref)(x0)=f·x0.

**Lemme de fermeture.** Si le système LINÉAIRE en w

    w∈F, [T diag(K)−Σ_e w_e c_e c_e']x0=f              (MF.3)

est faisable, alors min_(w∈F) E(w,delta)=v_H. Une solution rationnelle
existe. Si, de plus, on dispose de potentiels rationnels p tels que

    A'p >= (Q_e(x0))_e,  b·p=v_H,                      (MF.4)
    Q_e(x)=T Σ_i c_(e,i)x_i²−(c_e·x)²,

sur TOUTES les orbites centrales de P, alors

    min_(B∈P) E(B,delta)=min_(B∈F) E(B,delta)=v_H.      (MF.5)

Preuve. Pour tout w∈F, tester x0 dans le supremum donne E(w)>=v_H car
Q_w(x0)=Q_ref(x0)=v_H. MF.3 et la positivité du Laplacien donnent l'égalité
au témoin : compléter le carré, avec traitement du noyau inclus. La
faisabilité de MF.3 est rationnelle, d'où une solution rationnelle. Enfin
MF.4 donne Q_w(x0)<=v_H pour tout w∈P, et le même test fournit
E(w)>=2v_H−Q_w(x0)>=v_H. Le témoin de MF.3 atteint cette borne.

Le choix d'une branche linéaire guidé par des flottants est une découverte,
pas une preuve. La faisabilité MF.3 et le dual MF.4 sont indispensables.
La factorisation seule ne force ni une sortie ni un maintien sur F.

## MF.3 — Critère conditionnel de rationalité

Supposer qu'un minimum fini de E sur F admet un réalisateur w* dans
l'intérieur relatif de F, et qu'une base des circuits de F possède des
factorisations MF.1 sur Q. Alors la valeur minimale est RATIONNELLE.

En effet, le noyau du Laplacien est constant dans l'intérieur relatif :
toutes les masses des orbites non forcées nulles y sont positives. Sur
l'image commune, l'énergie est différentiable. Si x*=L_(w*)^dagger f,
la stationnarité en chacune des directions de circuit donne R_z(x*)=0.
Pour chaque z, choisir un facteur nul en x* ; le sous-espace rationnel H
ainsi obtenu contient x*. Sur H toutes les formes Q_w coïncident.
L'équation normale rationnelle de MF.2 possède donc un maximiseur rationnel
x0 et sa valeur est celle de x*, donc celle de E(w*).

On peut aussi récupérer un témoin rationnel. Deux maximiseurs sur H
diffèrent d'un vecteur d de forme Q_ref(d)=0. En prenant w_ref dans
l'intérieur relatif de F, la positivité semi-définie implique L_w d=0
pour CHAQUE w∈F. Ainsi L_(w*)x0=f. MF.3 admet une solution réelle et donc
rationnelle. Ce raisonnement couvre les Laplaciens singuliers.

Si aucun optimum n'est intérieur à F, appliquer ce critère à sa plus petite
face de support, dont les circuits doivent être refactorisés. Les circuits
d'une autre face ne suffisent pas. Le critère ne démontre pas que toutes
les constantes IG soient rationnelles ; une valeur irrationnelle pourrait
provenir d'une face optimale qui ne possède pas la factorisation requise.

## MF.4 — Un cas exact sur une vraie face inaccessible à AC

Prendre m=24,T=12,r=5, l=19, k=2,h=12, et q≡74 modulo95. Les fractions
des degrés relaxés sont f_L=37/38,f_H=1/10. Dans chaque mode il y a19
sommets marqués, avec delta=epsilon−f_type. Les nombres de sommets hauts
marqués sont

    0 dans dix modes ; 1 dans un mode ; 5 dans un mode.

Le total haut marqué vaut6=Tr f_H ; les sommes centrées sont nulles par
mode et par type. Toutes les coordonnées sont aux deux arrondis voisins.
Leur norme atteint la borne entière globale

    N=T[l f_L(1−f_L)+r f_H(1−f_H)]=1068/95.

CP réalise ce profil dès une graine admissible ; le certificat vérifie
q0=644, puis la persistance sur toute la classe de période95. Ce n'est pas
une prétendue réalisation à q=74, lequel sert ici de représentant de classe.

Les neuf catégories, dans l'ordre du certificat, sont :

- dix modes : bas marqué de multiplicité19, haut non marqué de multiplicité5 ;
- un mode : bas non marqué1, bas marqué18, haut non marqué4, haut marqué1 ;
- un mode : bas non marqué5, bas marqué14, haut marqué5.

P possède24orbites centrales dans cette représentation. Le dual de variance
prouve

    D_AC=12816/9025 < V_min=71336/9025.

La vraie face possède16orbites et une dimension affine4. Les quatre
quadratiques de circuit ont le facteur commun

    ell(x)=x0−x1−x3+x4.

Leurs autres facteurs sont, à une constante rationnelle non nulle près,
x6−x7 ou x0−x1−x7+x8. Ainsi ell=0 rend toutes les formes quadratiques
identiques sur la face. MF.2 donne le potentiel exact

    x0=(3791215,−14406617,−130685195,3762025,−14435807,
        120711973,−141492347,3578545,131472421)/1622809368.

MF.3 est réalisable sur les16orbites avec tous les poids au moins2/5 ;
un autre témoin n'emploie que13orbites. MF.4 couvre les24orbites et donne

    min_(B∈P) E(B,delta)=22447514/22539019.

Puisque c=95/1128, le coefficient IG du problème à CE PROFIL FIXÉ vaut

    c² E/(2m)=101294406925/688278891631104.

Il n'est pas annoncé comme la constante globale de m24,T12,r5 sur cette
classe : d'autres profils de norme minimale ou supérieure peuvent intervenir.
Les témoins singuliers éventuels sont traités par la régularisation IG pour
le passage à une suite entière ; le certificat d'énergie ne remplace pas
cette étape analytique.

## MF.5 — Vérification et limites

`experiments/round22_minimal/closure_exact.json` conserve les circuits,
leurs facteurs, le potentiel, deux témoins primaux, le dual de variance et
le dual complet d'énergie. Le vérificateur indépendant `verify_closure.py`
n'importe aucun constructeur, solveur ou optimiseur. Il recompte toutes les
orbites par compositions, les degrés, les profils, les identités de circuit,
la dimension, les égalités primales et toutes les inégalités duales en Fraction.

La phase de découverte ciblait l'asymétrie des normes par mode. Ses premiers
cas extrêmes avaient une variance constante sur P, donc F=P. Le lot suivant
n'a certifié aucune fuite parmi30optimisations sur face propre ; des intervalles
rationnels ouverts ne donnent pas une preuve d'égalité. Le cas MF.4 est fermé
par une identité exacte indépendante de l'optimisation flottante.

Aucun transport monotone universel forçant MF.5 pour tous les profils minimaux
n'a été obtenu. CP garantit les degrés entiers ; AC borne la variance ; SC
caractérise l'égalité scalaire ; le présent critère ferme certains problèmes
d'énergie dont l'optimum n'est pas scalaire. Ces rôles restent distincts.
