# Session — audit ciblé de openai/math

Demande : récupérer le dépôt public et déléguer la vérification de pistes utiles à des agents Luna Max.

Le dépôt a été cloné superficiellement dans `.research_sources/openai-math`, à la révision `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`. La copie est propre et exclue localement du suivi du laboratoire. Provenance et empreintes : `provenance.json`. La licence du laboratoire est inchangée.

Deux agents gpt-6-luna avec raisonnement max travaillent dans des dossiers distincts : pertinence mathématique et portée des formalismes. Aucun script externe exécuté, aucune installation, aucune compilation Lean. Le résultat de cette revue reste un audit documentaire ciblé, pas une validation intégrale de centaines de manuscrits.

Lecture root : README, catalogue, documentation Lean et Comparator ; conventions arithmétiques du manuscrit Hellinger ; introduction du manuscrit Incompressible Box Transport. Le dernier concerne des écoulements lisses, une force extérieure et des codes à queues infinies : ce contrat ne donne pas une borne de mémoire pour nos transducteurs finis.

Hellinger : la formule tensorielle Bernstein et son argument par partition de l’unité sont corrects à la lecture ; les opérations d’intervalles exigent notamment un dénominateur de signe contrôlé. Nous n’avons pas rejoué les certificats ni vérifié toute la chaîne jusqu’au théorème annoncé. La technique est classique et déjà utilisée dans le laboratoire.

Le travail64 préexistant est conservé. Le diagnostic exact négatif196− interdit de considérer une simple subdivision de son domaine élargi comme une solution. Les pistes par contraintes de masse ne sont pas des résultats importés du dépôt.

Les deux rapports Luna sont terminés. Contre-lecture root du patron LDL et de son instance et des conventions Bernstein ;15 empreintes du rapport formel et15 empreintes de sources/PDF de la sélection mathématique vérifiées. Une faute de recopie SHA-256 de scalar.tex a été détectée puis corrigée par recalcul. Les238 affirmations scientifiques historiques du registre sont conservées à l’identique comme objets JSON. Copie externe propre. Aucun théorème nouveau certifié par cette revue.
