# Frontière suivante — dérivées, Taylor et raccord variationnel

Plan non compilé fondé sur la preuve analytique du manuscrit 0.2,
identification variationnelle, lignes345–413. Aucun nouveau résultat formel
n’est revendiqué dans ce document. La stabilité uniforme et la famille
finie de profils sont compilées et auditées par `validation_013`.

## Coordonnées et dérivées

Définir explicitement G_A(z)=Φ_A(z^(1/3)) sur les trois simplexes de
coordonnées cubiques indépendants. Le profil de référence y_q est positif ;
sa coordonnée cubique est z*_q=y_q³, avec Σ_i z*_q,ri=1. Un déplacement
x appartient à U exactement lorsque chaque somme de mode est nulle.
La positivité de z*_q+x/q² doit être déduite pour chaque x fixé et q assez
grand, avant toute invocation de Taylor ou de la norme.

Établir les dérivées de chaque monôme et sommer les 4096 cellules : gradient,
hessienne et borne de dérivée troisième sur un compact intérieur explicite.
Les amplitudes y et leurs cubes z sont deux objets distincts ; conserver les
facteurs1/3 et les contraintes par mode. Le certificat perturbatif de stabilité
ne remplace pas ce calcul hessien.

Pour une suite centrale équilibrée à profil fixé δ et split(A_q)/q→B,
déduire la faisabilité de B à partir des marges effectives et du support.
Les limites attendues du manuscrit sont qg_q→−(45/384)δ et
q⁻¹D²G_Aq(z*_q)→−16L_B/9. Prouver le reste uniformément pour x borné :
q³ multiplié par le reste tend vers zéro. Obtenir ainsi les vrais tests
normalisés de limite −(45/384)δᵀx−(8/9)xᵀL_Bx.

## Borne inférieure, singularités et égalité positive

Pour chaque potentiel centré, construire un test admissible et prouver sa
domination par la vraie norme. Les limites précédentes doivent décharger
les hypothèses analytiques encore explicites de `cluster_energy_bound`.
Le changement d’échelle `limiting_polynomial` est déjà compilé.
Le supremum variationnel couvre les énergies infinies et les couplages
singuliers, sans inversibilité importée.

Pour une limite B strictement positive sur toutes les cellules autorisées,
réutiliser la localisation de tous les maximiseurs en O(q⁻²) déjà compilée.
En déduire la borne supérieure uniforme et l’égalité locale de la limite.
Ne pas appliquer cette égalité à une face déconnectée ; le contre-exemple
historique demeure une contrainte scientifique explicite.

## Extraction et récupération effectives

La famille finie commune permet d’extraire un profil constant ; la masse
bornée de A_q/q permet une extraction compacte des cellules. Démontrer les
contraintes CP nécessaires pour le profil réellement extrait, plutôt que les
supposer pour tout élément de la famille finie qui le contient.

Pour la récupération, CP doit fournir la graine entière. À B rationnel
strictement positif fixé, construire les incréments DB et le raccord H0,
contrôler les restes modulo D et prouver la réalisation sur toute la classe
modulo2700. Le constructeur doit garder le profil exact et converger vers B.
La régularisation variationnelle par B0 est déjà compilée ; restent sa limite
d’énergie, la densité rationnelle dans le polytope et la continuité sur le
sous-espace positif. Aucun échange uniforme de limites ou continuité du
pseudoinverse singulier ne doit être importé.

Fermer les bornes globales sur toutes les sous-suites de minimiseurs, appliquer
PB global aux profils effectivement admissibles, puis la récupération et
l’union des classes. L’objectif reste la véritable limite q³(M_q−λ_q),
puis le raccord causal, les conséquences et le rattrapage historique complet.
