# Revue indépendante NS58

Tour58, base `9e265da`, Sol6.1Max. **Verdict favorable** sur
`proofs/central_nonscalar_five_round.md`, après lecture intégrale et
contrôle rationnel autonome. Preuve analytique et certificat fini exact,
pas de formalisation compilée, de degré supérieur à six ou de priorité
historique revendiquée. Aucun fichier historique ou de suivi modifié.

## 1. Contrat et arithmétique

Le contrat IG/CP/PB conserve un encodeur/transducteur commun à toutes les
préparations et politiques adaptatives, action avant observation, label
initial seulement,23états persistants et temps externe, sans graine
persistante extérieure. T=5 est fixé avant q→∞. Le couplage est limite ;
les marges de CHAQUE couche restent fixées. Le résultat ne détermine pas
les noyaux ou calendriers optimaux à q fini.

Le contrôle redérive a(q)=19q−20, d*_L=3a/65,d*_H=a/25, les fractions
7/65et19/25, le profil canonique A=(11,2,3,7),B=(12,1,2,8), groupes2+3,
K=9,J=38 et la période325. Aux graines81et406, les sommes et bornes
des degrés CP passent. Les incréments285et247 conservent ces conditions.
La graine406 dépasse aussi2mT ; la classe IG se traite sur une période
commune puis sur l'union finie de ses sous-classes, comme dans la preuve.

## 2. Certificat complet et passage global

`check.py` lit seulement les données de
`experiments/round58_central/certificate.json`. Il n'importe ni constructeur,
ni contrôleur root, ni code d'un lot antérieur. Sa méthode part des640
patrons de catégories, puis calcule la multiplicité de leur relèvement
cartésien uniforme. Elle couvre108orbites et3887000cellules étiquetées.

Les14masses sont strictement positives. Les deux minorants satisfont
λ_j·c≤(c·h)² sur TOUTES les orbites, avec14et15orbites serrées et slack
strict minimal165020529032/430467576103877841. Les masses positives sont
serrées. Les40marges et20équations stationnaires par mode/catégorie
impliquent230marges et115stationnarités par sommet. Le potentiel est
centré dans chaque mode.

Le graphe des20catégories modales est connexe. Chaque patron positif se
relève en un produit cartésien COMPLET de catégories non vides : toutes
les copies étiquetées d'une même catégorie se relient via une catégorie
voisine d'un autre mode. La connexité se relève donc aux115sommets. Les
97patrons positifs couvrent2028896cellules positives. Le Laplacien du
témoin est défini positif sur U, sans hypothèse correspondante sur les
concurrents.

La stationnarité donne

    E=δ·h=704326304/218700093.

La forme variationnelle et le minorant complet donnent pour tout couplage
C des mêmes marges, même non invariant ou singulier,

    E_C≥E+Σ_e C_e[(c_e·h)²−c_e·λ_layer(e)]≥E.

PB transfère le minimum du profil canonique au problème global ; IG donne
c=325/1587 et C_IG=37197232930000/12668659314119091. La stricte concavité
de la quadratique du témoin sur U impose l'unicité du potentiel dual global.
Le couplage n'est pas annoncé unique.

## 3. Non-scalarité : deux preuves distinctes

Le témoin vérifie exactement

    h1δ0−h0δ1=−164641/14215506045≠0.

L'unicité exclut donc tout autre potentiel scalaire optimal. Les moyennes
μ2=599/325 et μ3=811/325 sont dans(1,4), avec planchers respectifs1et2.
Les huit catégories sont positives. Cette centralité seule ne garantit
pas l'atteinte scalaire ; le mot central n'est pas utilisé dans un sens
plus restrictif de plancher commun.

Le raccord aux résultats SC19 et CI33 est consigné dans `capacity_notes.md`.
La variance minimale entière D=371122/105625 est effectivement réalisée
par les14masses. Pourtant un bas marqué devrait avoir une masse incidente
de branches supérieures dépassant sa marge totale de3503/811525. CI.4
exprime le même défaut agrégé,24521/811525. Cette obstruction conditionnelle,
jointe à D*=D, exclut également tout potentiel scalaire global. Sans cette
faisabilité D*=D, un simple échec de l'égalité AC ne suffirait pas.

La borne AC vaut6235009/1936032. L'écart exact
E−B_AC=134981099/47045597605664>0 est confirmé séparément.

## 4. Pourquoi ce témoin n'ajoute aucun degré algébrique

Le potentiel et le couplage certifiés sont rationnels ; δ rationnel donne
immédiatement E rationnel. Non-scalarité et irrationalité sont distinctes.

Le diagnostic de reconstruction est lui aussi exact, sans être une
prémisse du certificat global. Dans le sous-espace centré provenant de
(0,x,v,v+z;0,u,v,v+z), les29colonnes serrées ont un système de marges de
rang12, donc17directions libres. Sur une base exacte de ce noyau, les272
coefficients des17variations quadratiques projetées sont tous nuls. La
courbure restreinte de dimension4 est donc indépendante des poids réalisant
ces marges sur ce support, et elle a rang4. Le potentiel fourni résout
son système stationnaire rationnel. La lecture indépendante de root est
favorable, consignée dans `experiments/round58/root_review.md`.

Cela explique la reconstruction rationnelle observée. La stationnarité
COMPLÈTE et le dual sur108orbites demeurent nécessaires à l'optimalité
globale. Il n'en découle aucune compression universelle, aucune borne
plus forte que DG54, ni aucune exclusion de degrés supérieurs ailleurs.

## 5. Portée et ressources

L'objectif initial d'une région générale d'atteinte scalaire est ramené
à ses critères existants et à une capacité nécessaire explicite. Aucun
nouveau critère suffisant universel n'est annoncé. La contre-revue n'a
exécuté aucun balayage et ne dépend d'aucun flottant, appel externe ou
retour de Claude. Le contrôle standard exact est borné à540secondes et
a duré environ0,043seconde. Ses options `--output` et `--certificate`
permettent une reproduction sans réécrire les données gelées.
