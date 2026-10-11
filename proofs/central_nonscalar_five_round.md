# NS58 — optimum central non scalaire à cinq tours

Preuve analytique avec certificat rationnel fini. Le constructeur utilise un
support découvert numériquement ; les vérificateurs exacts ne supposent pas
la validité des flottants. Aucune nouveauté historique, aucun degré supérieur
à six ni formalisation compilée annoncés.

## Contrat et énoncé

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seulement, m états persistants, temps externe, aucune graine
persistante gratuite. Fixer m=23,T=5,r=10 avant q→∞ dans q≡81 modulo325.

Le profil canonique possède deux modes A et trois modes B, populations
A=(11,2,3,7), B=(12,1,2,8). Les fractions sont fL=7/65 et fH=19/25 ;
les charges sont δ=(−7/65,58/65,−19/25,6/25) dans chaque groupe.
Les deux couches de nombres hauts2et3 ont masses19et4. Leurs nombres
moyens de marques sont599/325et811/325, tous deux strictement entre1et4 :
le terme « central » désigne ici uniquement cette propriété des moyennes.

**NS58.** L'énergie globale minimale vaut704326304/218700093. Son potentiel
dual optimal est unique et non proportionnel à δ, bien que toutes les huit
catégories soient présentes et les deux couches centrales au sens ci-dessus.
La constante asymptotique IG vaut37197232930000/12668659314119091.
Elle est rationnelle ; la non-scalarité n'implique pas l'irrationalité.

## Réalisation arithmétique et marges

a(q)=19q−20, d*_L=3a(q)/65, d*_H=a(q)/25. À q=81, a=1519 et les degrés
bas sont70ou71, hauts60ou61. Leur somme par mode est1519 ; le total des
degrés hauts est3038=2a. Tous respectent leurs bornes q ou q+1.
L'incrément325 de q ajoute285aux degrés bas et247aux hauts, conservant
fractions, sommes et bornes. CP réalise donc toute la classe positive.
Le passage IG se fait classe par classe pour une période commune, puis
sur leur union finie ; aucun optimum exact à q fini n'est annoncé.

Poser K_i=2n_i dans A, K_i=3n_i dans B. En couche2, les marges agrégées
sont K_i·57/65 en bas et K_i·19/25 en haut ; celles de couche3 sont
leurs compléments à K_i. Toutes les marges étiquetées par couche sont
conservées, pas seulement leur somme.

## Certificat primal et dual

Le fichier experiments/round58_central/certificate.json donne14masses
rationnelles strictement positives, un potentiel et deux minorants. Le
potentiel, dans l'ordre des huit catégories, est

    h=(−14781216,122543493,−104589990,33039480;
       −14795228,122546996,−104604002,33025468)/656100279.

Chaque mode est centré. Pour toutes les108orbites possibles des deux
couches, le coût satisfait (c·h)²−c·λ_j≥0. Les nombres d'orbites serrées
sont14en couche2et15en couche3. Le plus petit slack strict est
165020529032/430467576103877841. Les14masses choisies sont serrées.

Le relèvement uniforme répartit chaque masse entre toutes ses cellules
étiquetées. Les égalités agrégées

    Σ_(c de couche j) β_c c_i = marge_(j,i),
    5K_i h_i−Σ_c β_c c_i(c·h)=K_i δ_i

impliquent respectivement les marges et la stationnarité par sommet,
car la symétrie des catégories et modes rend chaque contribution égale.
Elles sont vérifiées rationnellement pour les16marges et8stationnarités.
Le contrôleur couvre ainsi3887000cellules sans les énumérer une à une.

Pour tout couplage C, invariant ou non, des mêmes marges séparées,

    E_C(δ) ≥ 2δ·h−Q_C(h)
           = E + Σ_e C_e[(c_e·h)²−c_e·λ_j] ≥ E.

Le témoin stationnaire atteint E=δ·h=704326304/218700093. Les couplages
singuliers d'énergie infinie sont inclus. PB identifie cet optimum canonique
à l'optimum global ; IG donne c=325/1587, puis C_IG=c²E/(2m).

Le relèvement positif contient2028896cellules. Son graphe est connexe sur
les115sommets : les97patrons catégoriels positifs sont des produits
cartésiens complets de labels, dont le vérificateur réunit exactement les
composantes. Le Laplacien du témoin est donc positif défini sur U. Sa
quadratique duale strictement concave majore le dual global et n'atteint
E qu'en h ; le potentiel global est unique. Le couplage n'est pas déclaré
unique. L'inégalité exacte h_1δ_0≠h_0δ_1 prouve que h n'est pas scalaire.

## Portée et comparaison à la borne arithmétique

La borne AC vaut6235009/1936032. L'écart énergétique exact est

    E−B_AC=134981099/47045597605664>0.

L'échec de l'égalité AC ne suffirait pas à lui seul à exclure tout potentiel
scalaire ; ici la stationnarité, le dual complet, l'unicité et les coordonnées
explicites le démontrent. Les critères CI/SC existants restent distincts.

Ce cas interdit d'extrapoler la scalarité de SO57 à tous les horizons et
à toutes les couches centrales. Il ne démontre aucune irrationalité nouvelle,
aucun degré>6, aucune classification générale des régions de paramètres.
La découverte du sous-espace linéaire de reconstruction explique comment
un optimum non scalaire peut encore être rationnel ; aucun théorème global
sur ce sous-espace n'est utilisé dans la certification.
