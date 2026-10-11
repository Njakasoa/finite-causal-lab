# Revue indépendante de la borne des quatre contrastes à y=0

Revue Sol6.1Max, boucle36, 11octobre2026. Aucun fichier du lot HO gelé
n'est modifié. La présente revue valide une identité et une positivité
universelles sur le domaine écrit ci-dessous ; elle ne démontre ni
localisation énergétique, ni rationalité globale universelle.

## 1. Énoncé effectivement vérifié

Soient l,r≥3 réels, m=l+r, 1/2≤l/r≤2, s∈{−1,1}, f,g≥0,
μ1=2f+g≤1 et μ2=f+2g≤1. Posons K=lf+rg et

    A0 = 2m−3K,
    B0 = 3lr−m(rf+lg),
    D = 3lr A0 B0−2m³.

Le système Woodbury non normalisé est

    A0 C1 + 2ms C2 = 2s(g−f),
    m²s C1 + 3lr B0 C2 = 3mlr(g−f)(1−f−g).

Les quatre expressions vérifiées sont

    x = (1−f)/2 + C1/4 − rC2/2,
    z = (1−g)/2 + C1/4 + lC2/2,
    u = (1−f)/2 − C1/2 − rC2/2,
    w = (1−g)/2 − C1/2 + lC2/2.

Toutes sont au moins1/4. Le certificat fournit même une inégalité
strictement supérieure en chaque point fini de ce domaine.

Sur les profils canoniques à huit catégories positives, ces expressions
sont les quatre coordonnées de l'unique point critique énergétique sur
y=0. L'identification avec M4 et sa définie positivité sont dérivées dans
la note Woodbury déjà relue du lot HO,
`../round36_outer/review_v_projection.md`. Les conditions supplémentaires
sur les populations ne sont pas utilisées dans le certificat de positivité.

Cette affirmation ne porte pas sur tous les potentiels optimaux globaux.
Il reste notamment à réaliser l'équation stationnaire en y par des
paramètres de transport admissibles. Les deux couches μ1≤1 et μ2≤1
restent des hypothèses explicites ; aucun cas central ou complémentaire
non transformé n'est assimilé à ce domaine.

## 2. Contrôle des numérateurs et du dénominateur

La règle de Cramer appliquée au système ci-dessus donne exactement

    N1 = 6s lr(g−f)[mK−(l²−lr+r²)],
    N2 = m(g−f)[3lr A0(1−f−g)−2m],
    C1=N1/D,  C2=N2/D.

La normalisation du constructeur root est correcte : son déterminant
est D/r³, sa variable `C1` est N1/r³, et sa variable `R2` est N2/r².
Ainsi ses quatre sorties sont bien 12(D/r³)(gap−lower), y compris les
facteurs r et l devant C2. Aucune confusion entre C2 et rC2 ne subsiste.

Pour justifier la division par D, poser c=2l−r≥0 et h=2r−l≥0.
Alors c+h=m et les deux identités exactes sont

    K = (cμ1+hμ2)/3 ≤ m/3,
    rf+lg = (hμ1+cμ2)/3 ≤ m/3.

La contrainte sur l/r donne m²≤9lr/2. Par conséquent
A0≥m, B0≥3lr−m²/3≥3lr/2, et

    D ≥ (9/2)m(lr)²−2m³
      ≥ (9/2)m lr(lr−2) > 0,

puisque lr≥9. Cette démonstration analytique couvre aussi les bords
fermés f=0 ou g=0 et l/r∈{1/2,2}. Elle n'a pas besoin d'un test de
positivité numérique de M4.

## 3. Couverture exacte du domaine

L'échange des deux types transforme
(l,r,f,g,s,x,z,u,w) en (r,l,g,f,−s,z,x,w,u).
Dans le système ci-dessus, C1 est inchangé et C2 change de signe.
Il suffit donc de traiter 1≤l/r≤2 ; les deux signes s sont vérifiés.

Écrire r=3+N, l/r=1+t avec N≥0 et t∈[0,1]. Si f≥g,
poser U=2(f−g), V=3g. On obtient

    f=U/2+V/3, g=V/3, U,V≥0, U+V=μ1≤1.

Si g≥f, échanger f et g ; on a alors U+V=μ2≤1.
Ces deux triangles recouvrent exactement le quadrilatère rare/rare.
Les changements de variables n'introduisent ni discrétisation ni grille.

## 4. Certificat universel et indépendance du checker

Le certificat archive seize polynômes : deux signes, deux triangles,
quatre contrastes. Chacun représente

    P = 12(D/r³)(gap−1/4).

Ses degrés sont (2,4,3) : degré2 en N, degré4 en t, degré total3 en U,V.
Chaque polynôme possède150 coefficients dans la base

    N^n · binom(4,i)t^i(1−t)^(4−i)
        · 3!/(a!b!c!) U^a V^b(1−U−V)^c,

où 0≤n≤2, 0≤i≤4, a+b+c=3. Les2400 coefficients rationnels sont
strictement positifs ; leur minimum exact est10. Les deux familles
Bernstein forment chacune une partition de l'unité sur leur domaine.
Ainsi P≥10(1+N+N²)>0 ; avec D>0, la borne annoncée suit.

`build.py` archive la proposition selon les formules normalisées relues.
`check.py` n'importe aucun fichier du dépôt : il forme le système de
Cramer non normalisé, calcule les deux déterminants, construit
12D(gap−1/4), puis effectue une division polynomiale exacte par
(N+3)³. Les seize polynômes en puissances doivent coïncider avec
cette reconstruction. Le checker réexpand ensuite directement les
2400 termes Bernstein dans la base des puissances et exige seize
identités polynomiales complètes. Il vérifie séparément couverture,
normalisation, absence de flottants et non-négativité.

Les21 mutations portent sur les coefficients, les exposants, la
couverture, les degrés, la normalisation, la borne, les flottants et
l'empreinte source. Elles sont toutes rejetées. Le constructeur root
est conservé uniquement comme texte et n'est jamais importé ou exécuté
par ce lot. Le checker et le constructeur n'importent que la bibliothèque
standard de Python.

## 5. Tentative échouée à1/3 et portée

Le fichier root `gap_bernstein_attempt.json` est conservé aux octets
identiques dans `source_failed_third.json`. Le checker reconstruit les
polynômes à1/3 par Cramer et convertit leurs coefficients par
homogénéisation, indépendamment de la formule monomiale du constructeur.
Il retrouve exactement les douze coefficients négatifs archivés.

Ce résultat est un échec de ce certificat Bernstein particulier. Des
coefficients négatifs ne constituent pas un point où le polynôme est
négatif ; aucune réfutation de la borne1/3 n'en est tirée. La borne3/10
signalée par root n'est ni nécessaire ni revendiquée dans cette revue.

La preuve de1/4 est algébrique, accompagnée d'un certificat rationnel
indépendant. Ce n'est pas une formalisation compilée. Aucun nouvel
optimum IG, aucune classe irrationnelle ou rationalité universelle ne
résulte à elle seule de cette positivité. Aucune nouveauté historique
n'est revendiquée.

## 6. Reproduction

Depuis la racine du dépôt, exécuter séquentiellement :

```bash
python3 experiments/round36_gap_review/reproduce.py
```

Cette commande vérifie les empreintes, régénère le certificat dans un
répertoire temporaire, le compare aux octets archivés, puis lance le
checker indépendant et ses mutations. Aucun fichier antérieur n'est
modifié. Les commandes, durées et limites sont archivées dans le même lot.
