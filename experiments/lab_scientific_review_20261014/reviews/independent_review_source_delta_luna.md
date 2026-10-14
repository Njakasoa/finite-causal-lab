# Revue indépendante du delta source anglais — Luna Max

**Verdict : PASS_INDEPENDENT_REVIEW_SOURCE_DELTA_LUNA.** Je ne relève aucun blocage mathématique dans les corrections apportées après l’arbitrage Claude. Le texte final conserve les hypothèses, quantificateurs, domaines et niveaux de preuve des résultats audités. La réserve de provenance des figures est maintenant explicitement documentée.

## Périmètre et empreintes

J’ai comparé l’arbitrage Claude du 14 octobre 2026 et ses sources, puis vérifié les sources anglaises finales et les notes locales ciblées. La source principale examinée par Claude est restée identique : `main_v0_1.tex`, SHA-256 `fcd3c005a18193620832573316c824b321d0e5d54a11cf0a1a23738f16b12f35`. Le supplément examiné par Claude avait le SHA-256 `f6c3a423aa1ef4a0e5881d155228513b28726babc039c4c99dc007a7fecedd1a`; la cible finale `supplement_v0_1.tex` a le SHA-256 `a38254905aadedb619d431682da88479e91ea5f502f9ea30e0c8bc9bc3790ef3`.

La comparaison du supplément 006 à 008 montre quatre modifications éditoriales ciblées : la série historique D6 est distinguée de la présente revue; les 23 identifiants sont attribués aux jalons G042–G044 et distingués des sept nouveaux de G044; le titre d’index précise l’historicité du mappage; et `f_H∈[0,1)` est réécrit `0≤f_H<1`, sans changement de domaine. Le principal n’a pas changé depuis la revue Claude. Les 18 énoncés, 17 preuves, 219 identifiants Lean et 262 notices du catalogue sont maintenus, selon le reçu de validation anglais.

## Résultats de la vérification

Le raccord d’asymptotique générale est formulé sur la fibre IG fermée entière. L’atteinte du minimum ne suppose pas que le minimiseur singulier ou irrationnel soit directement réalisable par un rayon entier. Les hypothèses de graine, le rayon de profils D et le choix préalable de la période sont visibles; les produits période–pente doivent être entiers, pas les pentes elles-mêmes.

Les niveaux de preuve restent séparés. Le résultat de degré au plus 32 est analytique et limité au régime IG/CP indiqué; il n’est pas présenté comme un théorème Lean ni comme une borne universelle sur toute préparation. La borne de degré au plus 6 est propre à T=3 et aux profils admissibles spécifiés; elle n’est pas étendue à tous les T. Les appendices M et N donnent les preuves analytiques et leurs branches déclarées. Les notes primaires locales et le reçu d’intégrité du supplément les identifient comme exposition analytique, distincte de la couverture compilée.

Le raccord D6 respecte la forme exacte de G044 : après intersection compatible des classes, la suite q₀+45Pn tend vers l’infini et permet l’identification par unicité de la limite. Le texte n’exige pas 45|P, ne déclare pas P minimal et ne généralise pas l’égalité à des classes incompatibles. Le reçu G044 et les modules Lean indiqués attestent le raccord compiled; la formulation reste limitée à son obligation exacte.

Le texte distingue aussi les conventions d’interface et de mémoire, les contrats comparés et leurs hypothèses, les applications exactes et leurs statuts, ainsi que les résultats analytiques, les contrôles rationnels exacts et les formalismes compilés. Le catalogue garde séparées les 450 cartes rejetées de FCL-235 et les 450 obligations encore ouvertes de fermeture de support de FCL-261. Les 21 textes de l’audit de priorité sont comptés comme corpus ciblé avec lectures partielles et recouvrements; aucune priorité historique n’est revendiquée.

## Disposition des 16 constats Claude

1. **Fibre IG et atteinte.** Corrigé : le minimum porte sur la fibre fermée; aucun critère de recouvrement direct n’est imposé au minimiseur. La régularisation positive établit la borne supérieure, et le cas singulier n’est pas décrit comme rayon réalisant la valeur.
2. **Profils, graine et pentes.** Corrigé : D est explicite, la période est choisie avant la classe, la graine est une donnée réelle du résultat, et seule la période multipliée par la pente doit être entière.
3. **Degré 32.** Exposé dans l’annexe M avec son régime IG/CP et ses hypothèses. Le texte maintient le statut analytique; il ne le présente ni comme compilé ni comme universel sur d’autres classes.
4. **Degré 6 à trois tours.** Exposé dans l’annexe N pour T=3 et les paramètres/profils admis, avec les branches annoncées. L’énoncé ne prétend pas couvrir tout T et n’est pas attribué à Lean.
5. **Période 45.** Corrigé : 45 intervient dans la suite commune q₀+45Pn et dans le dossier historique; aucune condition 45|P, minimalité ou identité entre classes incompatibles n’est requise.
6. **Action neutre.** Présente dans le résumé et les résultats pertinents, avec la portée de l’interface correspondante.
7. **Comparaison des contrats.** Corrigée : les valeurs C1, robuste et à graine partagée ne sont pas confondues; les hypothèses propres aux régimes sont conservées.
8. **Antériorité et compte des lectures.** Clarifié : 21 textes ciblés, 15 antérieurs et 6 ajouts, avec recouvrements et lectures partielles explicités. La priorité reste non établie.
9. **Paramètre de bits.** Reformulé pour le seuil exact uniforme en T≥2, sans rabattre cette assertion sur une seule instance.
10. **Applications.** Le principal annonce quatre applications rationnelles exactes; chaque exemple garde sa portée et son niveau de validation.
11. **Forme quadratique.** La formulation est corrigée en semi-définie positive, ce qui couvre le cas dégénéré.
12. **Capacité C1 et preuves disponibles.** La définition et le régime de capacité sont explicités; la preuve analytique est renvoyée à ses notes locales et n’est pas présentée comme Lean. Le paquet de revue qui embarque les notes reste à vérifier avant livraison.
13. **Application 2.** Le texte précise que le critère seul ne donne pas la valeur; la classification FCL-059 est citée séparément.
14. **Historique et index Lean.** Corrigé dans le supplément final : version 0.2 est explicitement la série historique D6; les 23 identifiants couvrent G042–G044 et ne sont pas les sept nouveautés propres à G044; l’intitulé du mappage est historique.
15. **Comptabilité des ressources.** FCL-006 et FCL-052 gardent leurs conventions distinctes et sont signalés comme non invoqués dans l’application concernée.
16. **Bords de relaxation.** Les conventions b=0, k=0 et k=T−1 sont explicites et rattachées au résultat correspondant, plutôt que laissées implicites.

## Figures et limites restantes

La réserve de provenance initiale est traitée par `figures/english_layout_delta.json` (SHA-256 `bb17a795d1397f708d03dc86aff6df338778419ac43c8670d2f70ccae89a6a5d`). Le reçu sépare le fragment français généré et certifié du fragment anglais final; il n’affirme pas que le générateur français produit l’anglais. Il documente les quatre blocs anglais intégrés au principal, l’absence de changement numérique, les figures 2–3 inchangées, le remplissage corrigé de la figure 4, et le trajet/caption précisés pour la figure 1. La certification rationnelle d’origine reste liée au fragment français généré.

La validation des sources anglaises passe et confirme les comptes de structure, mais elle laisse explicitement le ZIP de revue en attente. Ce rapport ne certifie donc ni l’existence, ni l’intégrité physique, ni la complétude du paquet PDF/ZIP final. Je n’ai effectué aucune nouvelle compilation Lean, aucun calcul expérimental et aucun rendu. Le statut PASS porte sur la fidélité et la portée scientifique des sources du delta, pas sur une certification indépendante de toutes les preuves du laboratoire ni sur une revue visuelle ou éditoriale humaine complète.
