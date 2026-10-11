# Session74 — construction locale des cartes mixtes

Propriété exclusive : `experiments/round74_construct/`. Aucun historique ou suivi global modifié. Aucun appel externe, sous-agent, installation, publication ou push. Chaque expérience est bornée par une alarme de 540 s ; un calcul à la fois pour cette feuille.

Lectures : AGENTS.md, sections actives README.md/STATE.md/RESEARCH_QUESTION.md, interface et quantificateurs de RESEARCH_QUESTION.md, preuves CO72 et MX72, catalogue SC51, inventaire64, constructeurs72 et analytique72, primitives rationnelles Poly62 et domaines/Bernstein62–66. Le catalogue est lu comme données.

Première orientation : cartes à t>1, notamment144/145 et188–209. Le modèle propre74 utilise les masses dures fermées, une RREF douce locale et deux expansions de l’énergie (matrice et sommes scalaires). Il ne spécialise ni a=b ni H0/H1 et n’inverse aucune matrice énergétique. Les masses nulles restent admissibles.

Commandes initiales de lecture exploratoire : scripts Python read-only consultant `physical_catalogue`, les contraintes `projected_rows`, les huit premiers profils CP marginaux par cas à tailles<=30, et les diagnostics de masses72. Aucun nouveau résultat d’exclusion obtenu de ces lectures. Les neuf boîtes72 ne seront pas recalculées.

Le shell ordinaire échoue avant création du processus (`No such file or directory`). Les commandes locales passent avec `shell=/bin/bash, login=false, sandbox_permissions=require_escalated`. Il ne s’agit pas d’un refus d’autorisation.

## Jalon candidat144/145

Commandes scientifiques exécutées depuis la racine :

```sh
python3 -B -m experiments.round74_construct.mass_probe > experiments/round74_construct/mass_probe.log 2>&1
python3 -B -m experiments.round74_construct.separator_probe > experiments/round74_construct/separator_probe.log 2>&1
python3 -B -m experiments.round74_construct.curate > experiments/round74_construct/curate.log 2>&1
python3 -B -m experiments.round74_construct.check > experiments/round74_construct/check.log 2>&1
```

| Expérience | Durée | Résultat |
|---|---:|---|
|Masses directes144±/145±|25.0901s|−num(ligne00)>0 candidat uniforme144+/145+ ;144− échoue au signe direct|
|Séparateurs144−|32.6581s|27cellules passent −num(ligne00)+cGa+dGb, multipliers dans[−100,100]²|
|Curatage|23.2936s|27multiplicateurs entiers simplifiés ;90cellules totales|
|Vérificateur propre|24.2155s|PASS domaines,coefficients,inverse,strictesse ;329670slots310915positifs79faces exclues|

Les grands rationnels du polygone initial de faisabilité restent dans separator_probe.json. Les multiplicateurs finalement retenus dans certificate.json sont tous entiers. Les coefficients négatifs du premier essai direct sont archivés dans mass_probe.json ; ils sont des échecs de certificat et ne sont pas déclarés contre-exemples physiques. La branche145− apparaît comme domaine de dimension0 à p=q=0 dans le pilote ; son impossibilité de marges est traitée séparément par analytique74 et ne devient pas une revendication de cette feuille.

Le parent et le reviewer74 ont reçu les formats finaux après PASS. Le reviewer reconstruit depuis les huit catégories et les cellules SC51/64. Le lot est maintenu dégelé et aucune extension à d’autres cartes n’est lancée avant retour de revue. Les trois sessions terminales de calcul après mass_probe ont été closes après confirmation de fin ; aucun calcul74_construct encore actif.

## Première contrelecture documentaire

Analytique74 a rendu un avis favorable dans experiments/round74_analytic/mass_obstruction_review.md, sans défaut concret. Elle vérifie Dsoft>0, le sens deN00, la nécessité deGa=Gb=0, les sur-domaines issus des populations entières, les projections, le principe de couverture et la strictesse des faces. Elle reconstruit les slacks de lignes supplémentaires : line20=2a²,line11=2ab,line21=2a(a+2b), tous stricts dans le carré ouvert ; interaction cube2(1−a+ab)>0. La contrelecture arithmétique indépendante reste en cours. provenance.json photographie les empreintes scientifiques actuelles et distingue explicitement cette photographie d’un gel.

## Revue finale et gel explicite

Le reviewer74 a donné un avis favorable indépendant : experiments/round74_review/audit.md,verification.json,exposure_verification.json,mutation_verification.json. Il reconstruit depuis les huit catégories sans modèle74, puis depuis cinq barycentriques homogènes ; les90 cellules et toutes les listes concordent. Replay final de son lot22.449s,16 mutations PASS8.734s. Aucun défaut mathématique identifié, aucun ajout diagonal144/145.

Instruction explicite de la racine reçue après ces revues : «Finalise ton manifeste SHA et ton statut scientifique favorable, sans réécrire les archives candidates ni échecs. Vérifie les sorties déjà produites, sans relancer les calculs inchangés. Puis ne modifie plus ton sous-lot».

Conformément à cette instruction, seules README.md,mass_obstruction.md et cette note terminale enregistrent le statut final. Les JSON candidats, sorties de vérification, scripts, journaux et échecs restent octet inchangés. Le contrôle final lit les sorties produites, compare leurs totaux, les multipliers et les empreintes du snapshot scientifique ; aucun calcul de coefficients n’est relancé. Le manifeste couvre le sous-lot entier, les trois dépendances de code/données historiques, les deux preuves72 et les trois sorties arithmétiques de la revue. Le fichier manifest.json s’exclut lui-même ; son empreinte est transmise à la racine. Aucun calcul construct encore actif. Après ce gel, aucune modification supplémentaire de ce sous-lot.
