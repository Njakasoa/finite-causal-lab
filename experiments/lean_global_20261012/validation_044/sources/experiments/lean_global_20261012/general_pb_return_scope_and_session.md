# PB général : retour canonique, CP et minimum — 13 octobre 2026

Ce lot répond à la priorité utilisateur : achever PB général par le retour au profil canonique et la réalisabilité CP, avec hypothèses explicites et Lean compilé. L'objectif intégral du labo reste actif : résultats généraux hors D6, conséquences arithmétiques/de rigidité, contre-exemples historiques et manuscrit synchronisé. Aucun commit, push, publication ou contact externe.

## Énoncé effectivement formalisé

Pour m,T≥2,0<r<m, une période P>0 et un résidu 0≤s<P tels que les deux pentes de la couche basse multipliées par P soient entières, chaque classe CP éventuelle non vide possède un profil canonique globalement minimal. Une réalisation CP entière est un couple de vrais tenseurs naturels des couches k et k+1, de marges prescrites. La non-vacuité permet de choisir une vraie graine à q0≥2mT et q0%P=s. Aucune comparaison avec une liste finie de profils n'est supposée.

Depuis tout concurrent éventuellement CP, une graine suffisamment grande est choisie dans la même classe. La population source est mélangée par des mouvements rationnels terminants ; ses sommes hautes entières sont équilibrées. Les dénominateurs sont effacés, une seule partition du clone est réalisée, puis les blocs par mode/côté sont équilibrés avec les mêmes témoins pour l'énergie et les invariants. Le quotient exact revient aux m labels et préserve les bornes CP. Les permutations de modes et bijections de labels identifient ce quotient au canonique, en transportant les charges et les vraies énergies EReal. L'annulation du facteur entier positif conserve les valeurs infinies.

Les fractions des vrais degrés relaxés et les entiers K/J sont constants sur la classe de période. Le même tableau canonique est donc comparé à tous les concurrents et reste CP éventuellement. Ses comptes hauts sont floor/ceil aussi égaux que possible. La somme quadratique historique est N0=T[(m−r)fL(1−fL)+r fH(1−fH)] ; N0 est une somme de carrés, sans racine ni nouveau carré.

Le support physique IG impose exactement k+layer.val labels hauts, avec k=floor(Tr/m). Son invariance sous permutations est démontrée. Un vrai couplage limite à marges IG est construit par réalisation de marges naturelles mises à l'échelle puis division par une période positive ; sa faisabilité n'est pas supposée. Les charges sont centrées, les marges totales unitaires et l'horizon T. Les vrais infima sur les potentiels centrés et libres coïncident. La compacité et la semi-continuité donnent un même couplage réel minimisant. Le résultat final `PBGeneral.ig_physical_canonical_minimum` réunit CP(q0), CP éventuelle, comptes, N0, couplage et IsLeast sur un même canonique ; `ig_physical_minimum_of_nonempty_class` retire le choix préalable d'une graine.

## Portée et obligations préservées

FCL-140 correspond à PB.1 de `proofs/population_balancing_global.md`, sur les profils éventuellement CP d'une classe, dans le régime asymptotique. Aucun classement des optima à petit q, unicité ou finitude générale du minimum n'est affirmé. Les énergies sont étendues et peuvent valoir +∞. Le cas h=0, k=0, k=T−1, les fractions nulles et les catégories absentes sont inclus ; une pente égale1 ne force pas une charge nulle.

Ce lot ne formalise pas à lui seul la correspondance IG spectrale/opérationnelle pour tous m,T,r ni les variantes pondérées. La dilation reste une comparaison mathématique sans mémoire opérationnelle supplémentaire. Les conséquences NP53 complètes (appartenance de l'énergie au corps des cellules optimales, hauteur uniforme, rigidité, Presburger), les correspondances historiques exhaustives et la nouveauté externe restent ouvertes. Aucun nouvel audit d'antériorité n'est revendiqué ; sources inaccessibles toujours non vérifiées.

## Revue, provenance et commandes

Les sous-agents de ce lot utilisent Sol, effort Max, sans Ultra. Après des erreurs de capacité/déconnexion, les reprises ont conservé les travaux et les sources gelées. La contre-revue finale indépendante est `general_pb_general_final_review_20261013.md` ; le rapport CP précédent est `general_pb_return_cp_review_20261013.md`. Les compilations ciblées et la contre-revue sont distinctes du rejeu frais de l'extension.

Les essais interactifs CP001–014 avaient leurs journaux mais pas de snapshots source ; ce manque figure explicitement dans leurs JSON. Aucune empreinte source n'a été reconstituée. La version finale015 a son snapshot exact et toutes les tentatives suivantes de faisabilité l'ont également. Les autres essais sont conservés avec leurs paramètres, commandes, sources, journaux et empreintes.

Commandes du lot :

```sh
python3 -B experiments/lean_global_20261012/generate_general_pb_return_audit.py
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_global_20261012/compile.py DegreeSix.GeneralPBReturnAudit
python3 -B experiments/lean_global_20261012/verify_general_pb_return.py
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_global_20261012/verify_general_pb_return.py --replay
python3 -B experiments/lean_global_20261012/verify_general_pb_return.py --check validation_028
```

Lean4.34.1, neuf dépendances épinglées dont mathlib d13f23b723b8a846827a245b89c10fc7d3f11612. Un seul processus Lean de ce lot à la fois, deux threads, timeout540s ; acquisition du verrou45s. Le rejeu conserve les289 modules/1688 déclarations et433 entrées de026, les4976 fichiers historiques protégés et les manuscrits0.2/0.3. Les20 nouveaux modules de preuve et l'audit contiennent176 nouveaux théorèmes. Le premier rejeu027 a passé en71,583s (SHA4f7c32667cd78488811c2363239e02dfb0f847ef00643d5a8728d0a786f0bcec). Le vérificateur a ensuite séparé explicitement la portée historique de026, qui disait encore PB ouvert, et précisé le statut asymptotique FCL-140 dans le finaliseur. Les preuves sont inchangées ; le second rejeu028 valide les scripts et métadonnées définitifs. Son rapport `validation_028/verification.json` consigne les commandes, durées, sources, journaux, objets et axiomes autorisés ; son empreinte est enregistrée au registre après validation. Les artefacts du premier rejeu sont conservés.

Le manuscrit0.4 est une nouvelle version locale. Sa carte est synchronisée avec028 ; les14 énoncés,13 preuves et15 références de0.3 sont conservés. Son PDF est compilé sous WSL avec le même Tectonic épinglé et uniquement son cache local. Compilation PDF, compilation Lean, preuve analytique, vérification exacte et antériorité restent distinctes.
