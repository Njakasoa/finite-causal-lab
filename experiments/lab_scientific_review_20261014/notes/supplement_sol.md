# Supplément scientifique monolithique — rapport Sol

Le brouillon technique est généré dans experiments/lab_scientific_review_20261014/drafts/supplement001.tex par experiments/lab_scientific_review_20261014/create_supplement.py. Le générateur lit uniquement la version 0.19 et l'inventaire du registre ; il vérifie leurs empreintes avant toute sortie. Il n'écrit pas les cibles finales du responsable. Il refuse d'écraser un résultat différent déjà présent et peut produire une autre destination par --output. La bibliographie de revue experiments/lab_scientific_review_20261014/references_review.tex est utilisée si elle existe ; sinon les quinze entrées de l'archive sont reprises. La bibliographie de revue courante a 21 entrées, dont les quinze clés archivées.

## Structure et portée

Le titre et le résumé désignent expressément un supplément technique anonyme accompagnant le nouvel article. La table des matières limite son niveau aux sections. Le corps de manuscripts/degree_six/main_v0_19.tex commence à la section « Problème entier et résultat principal » et s'arrête immédiatement avant thebibliography ; cette chaîne est copiée littéralement, une seule fois, sans modification des énoncés, preuves, labels ou renvois. Elle compte 18 environnements d'énoncé, 17 environnements de preuve et 72 labels. Le jalon de la source conserve ses 219 identifiants Lean (196 plus 23), avec les signatures et restrictions exposées dans son index. Le journal de validation de 0.19 se trouve donc dans le supplément, pas dans le nouvel article principal.

Le catalogue JSON et l'annexe TeX couvrent exactement 262 ID FCL, groupés en dix familles : SEM 10, DIAG 20, ROB 30, MAT 5, GH 10, IG 38, PB 44, CART 96, D6 5 et DEG 4. Chaque entrée affiche l'énoncé, ses hypothèses, le statut historique complet du registre, un index prudent des niveaux et toutes les pièces de provenance. L'index ne crée aucun fait scientifique. FCL-003 et FCL-007 portent visiblement « CONJECTURE RÉFUTÉE » ; les autres contre-exemples ou résultats négatifs ne reçoivent pas cette étiquette. Le texte distingue la clôture G044 du contrat original FCL-073/075 de la clôture du laboratoire, la borne de degré au plus 32 analytique de FCL-223 d'une compilation Lean, et les bornes de degré au plus 6 conditionnelles des strates récentes d'une borne universelle.

L'échappement TeX couvre les caractères grecs, opérateurs, exposants, apostrophes typographiques, ligature œ et accents du registre. Les chemins de provenance restent en macro path et sont découpés sans ajout visible à intervalles contrôlés pour autoriser le retour à la ligne. Seuls les réglages de composition hors du corps archivé éliminent le débordement hérité de 3,97 points.

## Empreintes et contrôles

- Registre reports/claims.json : ef26b550e1212695c62cd77cb421354a50e2257c7fd98e146ec7d18399190320.
- Inventaire scope/inventory_sol.json : b6b90b69dd75d3e901268d8d7b211a649374240d0b5134c7b1fdbbaf0b477e32.
- Source 0.19 : b104d55daf68d7d729c37449596b29770259e8a3df32fe06c388de8da494d73f.
- Corps 0.19 extrait : aba26c71ce6fe3a720080630b98cd9ba295f30806d91925bbb5755632ac3e6a4.
- Bibliographie de revue 21 entrées : b48efbb4f54a89b8e48b629f9aa9e9b9e31e6d3a597fb148ebf919c4aef6badd.
- Générateur create_supplement.py : 17ed062c6e72093443603d5ead45579b6c50506aabf0dbf58f0a205227c5b31e.
- Catalogue JSON : bfdb995baeb61af2b0776a4368314e83af039c6516191378110fc9fdb5ef560c.
- Brouillon supplement001.tex : 16e025802d8259859dc96ad6c500a47faa474871af481648a4d4b1896e907790.

La génération a été rejouée sans changement : PASS_SUPPLEMENT_BUILD, sorties VERIFIED_EXISTING. Le rendu Tectonic épinglé 0.17.0, en mode --untrusted et --only-cached, a réussi en 2,77 secondes pour 126 pages. Le PDF de contrôle est uniquement sous /tmp/fcl-supplement-sol-check/supplement001.pdf, empreinte 8ecb6e7a6f2c1e6691bc93d1feaccc1d10deb33cdc27f966ce671142d20f2824. Le journal de ce rendu ne contient ni Missing character, ni Overfull, ni Undefined control sequence, ni police non chargeable. Il reste sept avertissements Underfull sans conséquence sur les énoncés. Aucun essai n'a expiré. Aucun PDF final n'a été installé.

Commandes de reproduction depuis la racine du dépôt :

    python3 -B experiments/lab_scientific_review_20261014/create_supplement.py

    XDG_CACHE_HOME=/tmp/finite-causal-tex-cache XDG_CONFIG_HOME=/tmp/finite-causal-tex-config TECTONIC_CACHE_DIR=/tmp/finite-causal-tex-cache/tectonic timeout 540 /tmp/finite-causal-tex-wsl/tectonic --untrusted --only-cached --keep-logs --outdir /tmp/fcl-supplement-sol-check experiments/lab_scientific_review_20261014/drafts/supplement001.tex

Cette compilation est une vérification de mise en page et de syntaxe. Elle ne remplace ni les preuves analytiques ni les compilations Lean des signatures citées. Aucun appel à Claude, réseau, commit, push, publication ou modification du goal partagé n'a été effectué pour ce supplément.
