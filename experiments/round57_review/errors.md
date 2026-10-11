# Incidents et distinctions conservés — tour57

- Une recherche `rg` a cité trois noms de preuves inexistants
  (`integer_gap.md`, `canonical_profiles.md`, `circuit_support.md`) et
  s'est terminée avec code2. Aucun contenu n'a été supposé. Les fichiers
  réels IG/PB et CO ont ensuite été lus ; les commandes exactes utiles
  figurent dans `commands.json`.
- Le premier `apply_patch` groupé a été rejeté pour un préfixe `+` absent.
  Il n'a modifié aucun fichier. Les ajouts ont ensuite été séparés et
  appliqués normalement.
- Une coquille de rédaction initiale donnait huit coefficients à la
  direction d'un circuit de sept colonnes. Elle a été corrigée en
  d=(2,−1,1,−1,−1,−1,1) avant le contrôle exact et la revue root.
- Un message root donnait le potentiel scalaire avec un facteur2 de trop.
  Les fichiers du certificat et le contrôleur root étaient corrects :
  h=αδ=(−1325,795,−1484,636;idem)/7949. La contre-revue et les contrôles
  retiennent cette normalisation exacte.
- L'indicatrice haute commune n'est pas une jauge du Laplacien global.
  L'argument conserve les différences stationnaires au même type, ainsi
  que les slacks des coûts à couche fixée. La transformation de λ a été
  explicitée avec h_old après la remarque favorable de root.
- La seule identité−2w(x+w) exclut une exposition strictement limitée aux
  sept colonnes avec contrastes non négatifs. Elle ne suffirait pas à
  exclure une saturation faible. Cette dernière utilise les trois autres
  échanges, le circuit, CO.2 et la stationnarité conditionnelle.
- EE57 ne traite pas seule les supports à six colonnes aux extrémités.
  Leur exclusion pour le profil m9 provient du certificat scalaire global
  et de son écart positif sur le segment fermé, résultat distinct.

Aucun échec du calcul exact scientifique : les deux contrôles passent.
Aucun autre profil n'a été balayé par cette contre-revue, aucun solveur
flottant n'a été exécuté et aucune antériorité nouvelle n'est revendiquée.
