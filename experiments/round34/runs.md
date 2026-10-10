# Exécutions et erreurs conservées34

- Construction de witness_controls.json puis checker exact : premier
  passage arrêté car un Fraction interne était transmis à pair(), qui
  acceptait seulement les types JSON. Code, sortie et mesure conservés
  dans first_failed_witness_check.py, first_failed_witness.log et
  first_failed_witness_run.json. Correction limitée au type Fraction
  interne ; les flottants d'entrée restent rejetés. Passage suivant PASS,
  quatre faisceaux abstraits, dix mutations.
- Construction de boundary_certificate.json puis checker exact : PASS,
  sept cas, dix mutations. Deux avertissements de syntaxe signalant les
  espaces manquants entre un littéral numérique et for ont été corrigés ;
  ils n'étaient pas des erreurs de certificat. Nouveau passage sans
  avertissement, même résultat déterministe.
- Chaque script a une alarme470secondes. Aucun scan de classes ou calcul
  flottant. Les appels de revue ne sont pas des expériences locales.
- Claude34 : session35397, un appel Opus5.5High, délai1800secondes, tâches
  et deux fichiers explicitement autorisés, aucun outil ni relance sur
  expiration d'observation. Archives séparées dans round34_claude.
- NG : `python3 -B experiments/round34/check_geometric_control.py` PASS ;
  θ=18−8sqrt(5) est strictement entre111/1000et112/1000. La valeur0,075
  annoncée approximativement par Claude est erronée, tandis que ses
  formules exactes d'énergie et de rapport sont correctes. Cinq mutations
  rejetées ; résultat archivé dans geometric_verification.json.
