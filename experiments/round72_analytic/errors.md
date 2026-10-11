# Échecs et limites72

- Premier appel de lecture : `python -B` absent (`python: command not found`).
  Corrigé en `python3 -B`, sans calcul scientifique exécuté par le premier appel.
- Les prix/expositions et les bornes conditionnelles ne constituent pas une
  preuve de stationnarité complète ni de réalisation CP. Aucun témoin optimal
  n'est déduit de leur seule satisfaction.
- Les bornes de compagnons utilisent un couplage dont les masses positives
  sont contenues dans les cellules considérées. Une équation de circuit peut
  rester vraie sur un sur-support plus grand ; elle ne suffit pas à transporter
  les bornes de compagnons à ce sur-support.
- Le premier contrôle pouvait être lancé par chemin direct mais son import
  `from model` ne convenait pas au rejeu par `python3 -B -m ...`. L'import
  relatif est maintenant utilisé en mode module ; le lancement direct
  demeure possible. Le vrai module a été rejoué avec `--output /tmp/...`.
- Le raccord « sept tendues ⇒ support contenu dans sept » serait faux sur
  a=b pour les cartes à paire10/01. Le calcul des slacks conserve cette
  huitième cellule de ligne ; les douze exclusions la traitent explicitement
  dans co_obstructions.md §2. Aucun ancien fichier n'a été corrigé.
- La borne générale S bas n'implique pas a≥1/2 : le triplet rationnel
  (a,b,f)=(1/4,3/4,1/2) donne un membre gauche9/4. Il ne constitue pas
  un contre-exemple à la stationnarité complète, qui n'a pas été supposée.
- Dernière mise à jour documentaire : un patch atomique a été rejeté parce
  qu'il visait une phrase absente de session.md. Aucun fichier n'avait été
  modifié par cet appel ; le patch corrigé utilise la phrase réellement lue.
  Aucun calcul ni résultat scientifique n'a changé.
