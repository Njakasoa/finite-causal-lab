# Contre-revue indépendante du finaliseur 0.8 / G032

13 octobre 2026. Revue statique, avant exécution, de `finalize.py`, SHA-256
`f7ac84d024b527f62045565f2638bc24862cf35b63f7a3e4a49baa6c28a5b149`.
Aucune source Lean, aucun script, document de référence, registre ou certificat
n'a été modifié pour cette revue ; seul le présent rapport a été créé. Le certificat G032 accepté est
`experiments/lean_global_20261012/validation_032/verification.json`, SHA-256
`8fdc96e4abe0cfba4f24ad331280fa93b836b7e2ca84d981e807cea3a1de1392` :
345 modules, 2 181 déclarations auditées, 19 nouvelles, cinq recompilations,
340 objets et 554 entrées G031 préservés, 39 contrôles de génération et
neuf dépendances épinglées. Son champ de portée maintient
`full_claim_closed: false` et `tensorial_criterion_closed: true`.

`finalize()` appelle d'abord le contrôle complet G032 et exige le registre
identique à l'instantané avant lot (262 affirmations et 33 jalons formels).
Il exige ensuite le certificat PDF 0.8 au statut exact
`PASS_WSL_MANUSCRIPT_V0_8_GENERAL_GH_INTEGER_SYNC`, lié au SHA G032,
et recalcule les empreintes de ses artefacts. Les quatre notes du lot
manuscrit et la contre-revue indépendante Lean doivent exister avant
toute mutation. Au moment de cette revue, le certificat PDF et la note
`verification_independent_review.md` manquent encore : c'est une
précondition attendue, et `finalize()` doit alors refuser de démarrer.
Le présent rapport satisfait l'une des notes requises ; il ne vaut pas
certification du PDF.

Le texte inséré dans sept documents et ajouté à trois notes énonce
l'équivalence exacte sur tous les tenseurs naturels de masse `mq+r`, pour
`m,T≥2`, `q≥1`, `0<r<m`, avec les deux divisibilités GH.5 et l'écart
strict lorsqu'elles échouent. Il mentionne les couches complémentaires
et le critère binaire `m=2`, ainsi que les cas `b=0`, `k=0` et `k=T−1`.
Il garde explicitement FCL-062 **partiellement** formalisé : le
transducteur causal général et le succès robuste `λ^(−T)` restent
ouverts. Il ne prétend pas clore FCL-071/072, les suites NP53 restantes
ni la classification causale générale. FCL-061 et PB/FCL-140 conservent
leurs portées précédentes.

Le registre est reconstruit depuis l'instantané G031 ; le script ne
modifie que le statut, les preuves et la correspondance formelle de
FCL-062, puis ajoute un jalon formel et les deux entrées de manuscrit.
`check()` impose 262 affirmations, 34 jalons formels, l'égalité de toutes
les autres affirmations et de tous les anciens jalons, brouillons et
sorties. Il vérifie que l'énoncé de FCL-062 demeure identique, que son
indicateur de clôture générale reste faux et que sa correspondance
coïncide avec le scope G032. Ce contrôle écarte notamment une promotion
accidentelle de FCL-062 au rang de théorème causal complet.

`final_integrity.json` porte le statut, le chemin et le SHA G032, les
marqueurs `goal_complete: false` et `no_commit: true`, et les SHA des
sept documents préfixés, trois notes ajoutées, registre, certificat PDF,
artefacts PDF, script, notes de revue et tous les fichiers des essais
PDF et `prepare_attemptNNN`. `check()` exige l'ensemble **exact** des
chemins attendus et recalcule chaque empreinte. Le PDF lui-même doit
être certifié par le vérificateur manuscrit, lequel contrôle la
reproduction `render(main_v0_7, G032)==main_v0_8` et la préservation
des 14 énoncés, 13 preuves et 15 références hérités ; la présente
contre-revue ne se substitue pas à ce certificat.

Verdict statique : aucun bloquant dans le finaliseur gelé. La conclusion
opérationnelle dépend encore du certificat PDF, des notes exigées et de
l'exécution réussie de `--finalize` suivie de `--check`. Cette revue n'a
ni lancé la finalisation, ni revendiqué la clôture de FCL-062 ou de
l'objectif intégral.
