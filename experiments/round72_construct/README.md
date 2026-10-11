# Construction72 — deux angles et neuf racines rejetées

Statut : contrôle exact local et rejeu temporaire PASS ; contrelecture
scientifique finale favorable de la racine, GEL72 favorable. Aucune exclusion
énergétique uniforme n'est établie par ce dossier. Les preuves CO72/MX72 de
la racine sont des résultats distincts.

Le modèle conserve `a=z/X` et `b=u/X` indépendants. Les42 cartes mixtes de
SC51 donnent48 contextes normalisés, soit96 cas signés de sur-couverture.
Les six cartes107,108,113,161,164,165 sont seulement compatibles avec un
alignement ; cette qualification ne prouve aucune réalisation CP.

Le certificat [t_order_certificate.json](t_order_certificate.json) démontre
`t>0` et un ordre strict de `t−1` pour chaque carte, par ses quatre
coefficients Bernstein bilinéaires. Il retire six contextes normalisés,
laissant42 contextes physiques,84 cas signés et72 cas signés hors H0/H1.
`catalogue()` conserve toute la sur-couverture initiale ;
`physical_catalogue()` applique séparément la réduction exacte.

Le pilote initial porte sur36 étiquettes,80 modèles signés de sur-couverture,
151 cas profilCP marginaux et4942 angles rationnels. Il choisit les trois
premiers profils admissibles au plus par cas avec `3≤l,r≤10` ; les angles
sont `a=i/8,b=j/8`, `1≤i,j≤7`. Le pilote masses conserve ces mêmes paramètres
sur27 étiquettes encore ciblées à cette étape :54 cas physiques,3766 points
exposés faiblement avec `A,B>0`,3146 passant les bornes d'échelle, neuf
passant les14 signes de masses et sept passant aussi les bornes d'échelle.
Ces sept points ne vérifient pas `Ga=Gb=0`. Le lot CO72 final ferme depuis
une étiquette hors H0/H1 supplémentaire, ainsi que107/108 compatibles avec
H0 ; les anciens paramètres restent archivés.

Newton sert uniquement à la découverte :109 cas profilCP déjà conservés,
neuf graines par profil,981 tentatives et neuf convergences distinctes.
Le contrôle rationnel indépendant démontre l'existence et l'unicité d'une
racine simultanée `Ga=Gb=0` dans chacune des neuf boîtes de rayon
`1/10000000`. Quatre boîtes sont entièrement hors `a<1`. Les cinq boîtes
dans `(0,1)^2` ont des dénominateurs de masses positifs et sont rejetées par
un numérateur strictement négatif sur toute la boîte. La racine145+ viole
aussi `w≤1/2`. Aucun point stationnaire physique, dual complet ou point-selle
global n'est établi. La recherche ne couvre pas toutes les racines ou tous
les profils et ne prouve aucune exclusion uniforme.

Deux témoins asymétriques exacts48− réfutent les signes uniformes naïfs de
`Ga` et `Gb` sur la relaxation des marges, de l'exposition douce faible et
des bornes d'échelle : [sign_counterexamples.json](sign_counterexamples.json).
Le profil est `(l,r,a0,b0,s)=(4,3,1,2,−1)`, classe CP `q_IG≡7 mod18`.
Les angles `(1/8,1/4)` donnent les deux gradients positifs ; `(7/8,15/16)`
les donne négatifs. Les masses de la stationnarité complète échouent aux
deux points ; ils ne réfutent aucune conjecture sur les optima.

Reproduction exacte, sans Newton ni import du modèle racine72 :

```sh
python3 -B -m experiments.round72_construct.check --output /tmp/round72_construct_check.json
```

Ce programme reconstruit96 modèles et1344 numérateurs de masses, contrôle
une seconde expansion scalaire de l'énergie, les deux gradients, les ordres
de t, les pilotes rationnels et les neuf boîtes. Il écrit seulement le
chemin `--output` ; archives et journaux restent inchangés. Le premier PASS
complet a pris50,983s et le rejeu temporaire terminal51,676s, sous une alarme
de540s. Les deux JSON sont identiques hors durée ; les30 fichiers archivés
sont restés octet identiques pendant le rejeu. Les calculs ont été séquentiels,
chacun sous540s. Voir aussi [terminal_reproduction.json](terminal_reproduction.json)
et [manifest.json](manifest.json).

Le modèle local importe seulement la représentation `Poly`62. Les pilotes
de découverte des masses et Newton peuvent importer le modèle racine72 ;
le contrôleur final injecte sa reconstruction locale et affirme qu'aucun
module `experiments.round72.*` n'a été importé. Les certificats utilisent
Python standard et `Fraction`. Les anciens fichiers et suivis sont préservés.

Voir [audit.md](audit.md) et [session.md](session.md) pour les conventions,
preuves, commandes et échecs conservés. Pas de formalisation compilée, audit
primaire nouveau, priorité historique, Claude, transmission, installation,
push ou publication.
