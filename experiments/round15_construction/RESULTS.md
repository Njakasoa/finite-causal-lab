# Construction EC comprimée — boucle quinze

10 octobre 2026. Génération rationnelle exacte, indépendante du
vérificateur. Aucun import de `src` ni d'un module de certificat ; uniquement
la bibliothèque standard Python. Cette archive ne formalise pas les
preuves GH et EC et ne revendique aucune priorité.

## Commande et portée

```text
python3 experiments/round15_construction/build.py --output-dir NEW_DIRECTORY
```

Le répertoire de sortie doit être nouveau. Le constructeur refuse un
chemin existant avant toute écriture ; ce refus a été vérifié sans
modification des fichiers présents. L'archive conservée est `archive/`.
Le script CLI impose une alarme de 590 secondes et ne lance aucun autre
processus. Les calculs réalisés ont été séquentiels, en un processus.

Les treize triplets `(m,T,r)` sont ceux demandés :

```text
(2,3,1), (2,4,1), (2,5,1), (2,6,1), (2,8,1),
(3,2,1), (4,2,2), (3,3,1), (3,3,2), (3,4,1),
(4,3,1), (4,4,2), (5,3,2).
```

Chaque triplet est traité en `q=Q` puis `q=10Q`, où Q est la constante
effective EC.1. Le manifeste contient tous les paramètres détaillés.

## Résultat exact et reproduction

Les 26 constructions ont réussi : 954 cellules de multiplicité positive,
52 482 labels représentés, 718 lignes résiduelles. Aucun label de la
partie complète n'est développé. `failures.json` conserve la liste vide
des échecs ; le constructeur conserve les exceptions par modèle si une
génération échoue et interrompt les calculs après expiration de l'alarme.

La première génération a pris 0,0943 seconde. Après un renforcement de
l'arrêt sur timeout, une reproduction en dossier temporaire neuf a pris
0,1011 seconde. Les octets de `certificate.json` et `failures.json` sont
identiques. Le manifeste conservé est celui de cette dernière génération
avec le code final. `reproduction.json` consigne la comparaison et le
test de refus d'écrasement. Les timings peuvent varier ; les autres
données produites sont déterministes.

Empreinte SHA256 de `archive/certificate.json`, 1 137 197 octets :

```text
0110f1e237d7faa89ea4098bfd0da9cd5ffd83b23b71740d29df7a9e82a2ab77
```

Le manifeste conserve aussi l'empreinte du constructeur et celle de
`failures.json`. Les fractions sont les représentations canoniques
`str(Fraction)` : aucune valeur flottante n'intervient dans les modèles,
les racines encadrées, les probabilités ou les bornes. Seuls les timings
emploient des flottants.

## Signification des données

Le constructeur applique les planchers uniformes dans toutes les cellules
des deux couches GH, puis réalise le résidu avec un compteur de modes
hauts continu entre couches. Les états hauts et bas sont distribués
cycliquement dans chaque mode. Le certificat conserve ces lignes
résiduelles, les multiplicités de base et de résidu, les deux marges de
couche par sommet et les marges totales q/q+1.

La racine positive GH est encadrée par deux rationnels de signes
strictement positif et négatif pour GH.4, à largeur au plus 2^(-80).
Le rapport z du modèle est le milieu de cet intervalle. La valeur de
référence uniforme C_* et son écart à chaque cellule occupée sont
conservés. Le défaut maximal compte également les cellules autorisées
absentes du tenseur, de multiplicité zéro.

Les cellules sont rangées lexicographiquement ; leurs intervalles de
labels commencent en zéro et ont pour longueurs leurs multiplicités.
Chaque label de la couche inférieure reçoit le poids1, chaque label de
la couche supérieure le poids z. Une probabilité comprimée est une
probabilité PAR LABEL, et doit être multipliée par la multiplicité de
la cellule pour calculer la masse agrégée. La normalisation utilise la
masse pondérée du bloc courant. Le certificat fournit toutes ces masses,
les probabilités par tour et les produits exacts sur les mots constants,
dont le minimum.

L'encodeur donne le premier état de la cellule du label préparé. Au tour
t, le transducteur reçoit l'action, tire un label compatible avec le
bloc courant, émet ce label décalé de l'action modulo n et passe à sa
coordonnée suivante ; le dernier tour conserve l'état courant. Ces
noyaux sont communs à toutes les préparations et politiques adaptatives,
avec seulement m états persistants et un temps externe. Le certificat
décrit ces règles sans développer les n^T mots ni les noyaux par action.

## Bornes de norme et limite de la garantie

`norm_lower` est le quotient de Rayleigh rationnel au tuple commun (1,z),
soit `(a*z^k+b*z^(k+1))/(l+r*z^T)`. Il est inférieur ou égal à la norme
optimisée du tenseur construit. `norm_upper` est le maximum, sur les
sommets, des sommes `multiplicity*z^(layer-T*is_high)` ; l'inégalité
AM–GM pondérée donne la borne supérieure correspondante de la norme.
Les sommes par sommet sont également conservées.

Le champ `ec_analytic_gap_bound=C/q^3` rappelle la conclusion ANALYTIQUE
d'EC pour la norme optimisée. Il ne constitue pas un test numérique de
cette conclusion. Les poids fixes 1 et z donnent des modèles réalisables ;
ils ne sont pas annoncés optimaux et leur écart de succès n'est pas
annoncé d'ordre q^(-3). Le contrôle mathématique indépendant appartient
au checker séparé ; la reproduction décrite ici vérifie les octets et
la discipline d'archivage, pas l'indépendance mathématique du calcul.
