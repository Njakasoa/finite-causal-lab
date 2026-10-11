# Revue contradictoire de Claude43

Un appel Opus5.5High, effort high, terminé en770.671492216s sur1800s,
code0, sans relance. La tâche était mathématique et autonome, sans document
joint. Aucun outil ni calcul n’a été exécuté par Claude. La réponse brute
et sa provenance sont conservées ; ses propositions n’entrent pas toutes
au registre.

## Apport retenu pour le raccord

La proposition7 confirme le raisonnement de continuité coordonné :
si C a sa racine uniqueλ*, C≤0 après elle, G(1)>0 etdsL>0 au lieuG=0,
alors G(λ*)>0. Il faut écrire le lieu dans[λ*,1), car D>0 n’est acquis
que sur cet intervalle ; G(1)>0 exclut déjà le bord supérieur du lieu.
La preuve LB43 utilise cette version sans division par S. Les certificats
root et Sol apportent les signes qui n’étaient pas disponibles à Claude :
H=L+G>0 et C(1)<0⇒G(1)>0. Claude n’a lui-même annoncé aucune fermeture.

L’identité d’enveloppe de sa proposition1 était déjà contrôlée dans le
modèle40. Les conventions physiques de Claude n’incluent pas les facteurs
de normalisation du modèle inverse ; toute comparaison doit les remettre.
Les deux identités énergétiques et ds sont reconstruites indépendamment
par le contrôleur root43, pas déduites d’un statut de réponse Claude.

## Corrections nécessaires avant réemploi

- Théorème3 : C(1)<0 garantit une racine projetée, mais pas un zéro dans
  la boîte0<ν<1,V>0. La conclusion correcte est « au plus un zéro dans
  cette boîte ». LB43 démontre précisément son absence sous le contrat.
- Les dénominateurs des formules de Cramer ne sont pas déclarés positifs
  sur toute la boîte par la seule preuveβν>0. Leur signe doit être établi
  au point stationnaire avecX>0, ou explicitement imposé.
- La correspondance des racines enθ etλ exige de restreindre les deux
  côtés aux mêmes non-annulations. Une racine C avecΨθ singulière ne
  peut être incluse gratuitement dans une bijection fondée surΨθ⁻¹.
- Le filtreΔθ Cθ′>0 et la simplicité de Cθ exigentΔθ≠0. Au point
  stationnaire singulier, adj(Ψθ)b′=0 ; l’identité quadratique proposée
  pour Cθ donne au contraire Cθ′=0. Aucun filtre strict ne peut être
  affirmé dans ce cas.
- Les six formes deθ décrivent J et l’existence d’unη compatible avec
  les marges. Les contraintes de la rangée w restent indispensables
  pour leη effectivement reconstruit.

## Propositions laissées hors du nouveau théorème

La forme planaire, les expressions bilinéaires de masses, le dual enθ
et les filtres de second ordre sont des pistes complémentaires. Leurs
identités génériques complètes n’ont pas été certifiées ici ; aucun
théorème supplémentaire ne leur est attribué. Un test aux coins ne
prouverait un signe que sur le rectangle et les paramètres effectivement
couverts. Les avertissements ci-dessus ne réfutent pas toutes ces pistes,
mais empêchent leur adoption sans audit.

LB43 est autonome par rapport à ces extensions : ses deux certificats,
les identités nécessaires, LD42/LP42 et le contrat des supports suffisent.
Aucune nouveauté historique ni formalisation compilée n’est revendiquée.
